-- Réponse au client depuis info@marqueengros.com (bouton « Répondre » de l'alerte, page /repondre).
-- Appliqué en base le 08/12/2026 (migration « reponse_client_depuis_info »). Ce fichier est la copie de référence.
-- messages.reply_token     : un jeton secret par message, transmis à l'alerte (paramètre Brevo « reply »).
-- message_replies          : trace de chaque réponse envoyée (aucune policy : illisible depuis le site).
-- reply_info(t)            : le message d'origine pour la page /repondre.
-- reply_send(t, ...)       : met en forme le mail (texte + signature complète) et l'envoie via Make
--                            (scénario 9030356, chemin « réponse »), expéditeur info@, copie cachée à info@.

alter table public.messages add column if not exists reply_token uuid not null default gen_random_uuid();
create unique index if not exists messages_reply_token_idx on public.messages (reply_token);

create table if not exists public.message_replies (
  id uuid primary key default gen_random_uuid(),
  message_id uuid not null references public.messages(id) on delete cascade,
  created_at timestamptz not null default now(),
  to_email text not null,
  subject text not null,
  body text not null,
  signer text,
  lang text
);
alter table public.message_replies enable row level security;

create or replace function public.meg_esc(s text) returns text
language sql immutable as $$
  select replace(replace(replace(replace(coalesce(s, ''), '&', '&amp;'), '<', '&lt;'), '>', '&gt;'), '"', '&quot;')
$$;

create or replace function public.reply_info(t uuid)
returns jsonb language plpgsql security definer set search_path = public as $$
declare m public.messages%rowtype; c public.contacts%rowtype; r jsonb;
begin
  select * into m from public.messages where reply_token = t;
  if not found then return null; end if;
  select * into c from public.contacts where email = lower(m.email);
  select coalesce(jsonb_agg(jsonb_build_object('at', created_at, 'signer', signer, 'subject', subject) order by created_at), '[]'::jsonb)
    into r from public.message_replies where message_id = m.id;
  return jsonb_build_object(
    'name', m.name, 'company', m.company, 'email', lower(m.email), 'phone', m.phone,
    'subject', m.subject, 'message', m.message, 'page', m.page, 'created_at', m.created_at,
    'lang', case when m.lang in ('en', 'es') then m.lang else 'fr' end,
    'country', c.country, 'replies', r);
end $$;

create or replace function public.reply_send(t uuid, p_subject text, p_body text, p_signer text)
returns jsonb language plpgsql security definer set search_path = public, extensions as $$
declare
  m public.messages%rowtype;
  v_lang text; v_subject text; v_body text; v_signer text;
  v_paras text; v_quote text := ''; v_quote_txt text := ''; v_head text; v_html text; v_text text; v_sig_name text := '';
  v_pro boolean;
begin
  select * into m from public.messages where reply_token = t;
  if not found then return jsonb_build_object('ok', false, 'error', 'lien inconnu'); end if;
  if coalesce(m.email, '') !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then return jsonb_build_object('ok', false, 'error', 'adresse du client invalide'); end if;

  v_subject := left(btrim(coalesce(p_subject, '')), 200);
  v_body := left(btrim(coalesce(p_body, '')), 8000);
  v_signer := '';  -- signature fixe « Service commercial » : le commercial signe lui-même dans le texte (p_signer ignoré)
  if length(v_subject) < 2 then return jsonb_build_object('ok', false, 'error', 'objet vide'); end if;
  if length(v_body) < 5 then return jsonb_build_object('ok', false, 'error', 'message vide'); end if;

  -- garde-fous contre un lien qui circulerait : 10 réponses par message par heure, 60 au total par heure
  if (select count(*) from public.message_replies where message_id = m.id and created_at > now() - interval '1 hour') >= 10
     or (select count(*) from public.message_replies where created_at > now() - interval '1 hour') >= 60 then
    return jsonb_build_object('ok', false, 'error', 'trop d''envois, réessayez dans une heure');
  end if;

  v_lang := case when m.lang in ('en', 'es') then m.lang else 'fr' end;
  v_pro := coalesce(m.page, '') = 'Compte pro';

  -- texte : paragraphes séparés par une ligne vide, retours à la ligne conservés
  select string_agg('<p style="margin:0 0 14px 0;">' || replace(public.meg_esc(btrim(p, E'\n\r ')), E'\n', '<br>') || '</p>', '' order by n)
    into v_paras
    from regexp_split_to_table(replace(v_body, E'\r', ''), E'\\n[ \\t]*\\n') with ordinality as x(p, n)
    where btrim(p, E'\n\r \t') <> '';

  -- message d'origine cité (sauf demandes de compte : leur texte est un résumé interne)
  if not v_pro and coalesce(btrim(m.message), '') <> '' then
    v_head := case v_lang
      when 'en' then 'On ' || to_char(m.created_at at time zone 'Europe/Paris', 'DD/MM/YYYY') || ', ' || coalesce(nullif(m.name, ''), m.email) || ' wrote:'
      when 'es' then 'El ' || to_char(m.created_at at time zone 'Europe/Paris', 'DD/MM/YYYY') || ', ' || coalesce(nullif(m.name, ''), m.email) || ' escribió:'
      else 'Le ' || to_char(m.created_at at time zone 'Europe/Paris', 'DD/MM/YYYY') || ', ' || coalesce(nullif(m.name, ''), m.email) || ' a écrit :' end;
    v_quote := '<div style="margin:26px 0 0 0;font-size:13px;line-height:19px;color:#777777;">' || public.meg_esc(v_head)
      || '<div style="margin:8px 0 0 0;padding:0 0 0 12px;border-left:3px solid #DDDDDD;color:#777777;">'
      || replace(public.meg_esc(left(m.message, 2000)), E'\n', '<br>') || '</div></div>';
    v_quote_txt := E'\n\n' || v_head || E'\n> ' || replace(left(m.message, 2000), E'\n', E'\n> ');
  end if;

  if v_signer <> '' then
    v_sig_name := '<tr><td style="border-top:2px solid #E1251B;padding:12px 0 0 0;font-size:17px;line-height:24px;font-weight:bold;color:#111111;">'
      || public.meg_esc(v_signer) || '</td></tr><tr><td style="font-size:15px;line-height:22px;font-weight:bold;color:#444444;">Service commercial</td></tr>';
  else
    v_sig_name := '<tr><td style="border-top:2px solid #E1251B;padding:12px 0 0 0;font-size:17px;line-height:24px;font-weight:bold;color:#111111;">Service commercial</td></tr>';
  end if;

  v_html := '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>'
    || '<body style="margin:0;padding:0;background:#FFFFFF;">'
    || '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#111111;max-width:600px;padding:8px 4px;">'
    || v_paras
    || '<br><table cellpadding="0" cellspacing="0" border="0" style="font-family:Arial,Helvetica,sans-serif;color:#111111;border-collapse:collapse;">'
    || '<tr><td style="padding:0 0 12px 0;"><a href="https://marqueengros.com/" style="text-decoration:none;"><img src="https://marqueengros.com/assets/email/logo-meg-noir.png" width="200" height="23" alt="MARQUE EN GROS" style="display:block;border:0;"></a></td></tr>'
    || v_sig_name
    || '<tr><td style="font-size:15px;line-height:23px;color:#444444;padding:2px 0 0 0;">'
    || '<span style="color:#111111;font-weight:bold;">Showroom Paris</span><br>13 rue Spontini, 75116 Paris, France<br>'
    || '<span style="color:#111111;font-weight:bold;">Showroom Lyon</span><br>250 rue Francis de Pressensé<br>69100 Villeurbanne, France<br>'
    || '<a href="tel:+33768582114" style="color:#111111;text-decoration:none;font-weight:bold;">+33 7 68 58 21 14</a><br>'
    || '<a href="mailto:info@marqueengros.com" style="color:#444444;text-decoration:none;">info@marqueengros.com</a><br>'
    || '<a href="https://marqueengros.com/" style="color:#E1251B;text-decoration:none;font-weight:bold;">marqueengros.com</a></td></tr>'
    || '<tr><td style="padding:14px 0 0 0;"><a href="https://marqueengros.com/" style="text-decoration:none;"><img src="https://marqueengros.com/assets/email/banniere-signature-marqueengros-v2.png" width="320" height="127" alt="MARQUE EN GROS — marqueengros.com" style="display:block;border:0;"></a></td></tr>'
    || '</table>' || v_quote || '</div></body></html>';

  v_text := v_body || E'\n\n--\n' || case when v_signer <> '' then v_signer || E'\n' else '' end
    || E'Service commercial\nMARQUE EN GROS\nShowroom Paris : 13 rue Spontini, 75116 Paris, France\nShowroom Lyon : 250 rue Francis de Pressensé, 69100 Villeurbanne, France\n+33 7 68 58 21 14\ninfo@marqueengros.com\nhttps://marqueengros.com/'
    || v_quote_txt;

  perform net.http_post(
    url := 'https://hook.eu1.make.com/53y56bgel7tby8scszs7islpv144hjdc',
    headers := '{"Content-Type":"application/json"}'::jsonb,
    body := jsonb_build_object('kind', 'reply', 'to_email', lower(m.email), 'to_name', coalesce(nullif(m.name, ''), m.email),
      'subject', v_subject, 'html', v_html, 'text', v_text,
      'sender_name', case when v_signer <> '' then v_signer || ' · marqueengros.com' else 'marqueengros.com' end),
    timeout_milliseconds := 20000);

  insert into public.message_replies (message_id, to_email, subject, body, signer, lang)
    values (m.id, lower(m.email), v_subject, v_body, nullif(v_signer, ''), v_lang);
  update public.messages set handled = true where id = m.id;

  return jsonb_build_object('ok', true, 'email', lower(m.email));
end $$;

revoke all on function public.reply_info(uuid) from public;
revoke all on function public.reply_send(uuid, text, text, text) from public;
grant execute on function public.reply_info(uuid) to anon, authenticated;
grant execute on function public.reply_send(uuid, text, text, text) to anon, authenticated;

-- L'alerte transmet le jeton : notify_make_new_message() ajoute 'reply', new.reply_token au corps envoyé à Make,
-- et le scénario 8895498 passe { reply } au modèle Brevo 8 (bouton « Répondre » → https://marqueengros.com/repondre?t=...).
