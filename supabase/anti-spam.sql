-- Anti-spam des formulaires (Contact, newsletter) — préparé le 08/12/2026.
-- Principe : rien n'est supprimé ni refusé. Un message douteux est enregistré avec quarantined = true ;
-- il ne déclenche alors ni l'alerte Make (info@, Rudy), ni le mail de confirmation, ni la fiche contact du CRM.
-- Le filtre ne s'applique qu'aux envois directs du site (pg_trigger_depth() = 1) ; les messages créés par la base
-- elle-même (demande de compte pro) ne sont jamais filtrés.
-- À appliquer AVANT de mettre en ligne assets/meg-forms.js (qui envoie la colonne fill_ms).

alter table public.messages
  add column if not exists fill_ms     integer,
  add column if not exists spam_score  integer not null default 0,
  add column if not exists spam_reason text,
  add column if not exists quarantined boolean not null default false;

create or replace function public.messages_spam_guard()
returns trigger language plpgsql security definer set search_path to 'public' as $$
declare
  txt    text := lower(coalesce(new.subject, '') || E'\n' || coalesce(new.message, ''));
  no_id  boolean := coalesce(new.siret, '') = '' and coalesce(new.tva, '') = '';
  score  integer := 0;
  why    text[] := '{}';
  n      integer;
begin
  -- Ces trois colonnes ne se choisissent pas depuis le site.
  new.spam_score := 0; new.spam_reason := null; new.quarantined := false;
  if pg_trigger_depth() > 1 then return new; end if;

  -- 1. Démarchage (investisseurs, rachat, SEO, création de site, crypto…) sans SIRET ni TVA.
  if no_id and txt ~ '\m(family office|private equity|venture capital|investors?|investment (firm|group|fund)s?|backing|funding|business loans?|working capital|merchant cash|acquir(e|ing) (your|a) (business|company)|sell(ing)? your (business|company)|seo|backlinks?|link building|guest posts?|web ?design|website redesign|redesign your (site|website)|lead generation|google rank(ing)?s?|first page of google|virtual assistants?|outsourc(e|ing)|crypto(currency)?|bitcoin|forex|casino|explainer videos?|app development|référencement|refonte de (votre )?site|création de site|investisseurs?|levée de fonds|rachat de votre|posicionamiento web|inversores?)\M' then
    score := score + 3; why := array_append(why, 'demarchage');
  end if;

  -- 2. Tournure type des envois automatiques (« who's the right person to talk to »).
  if no_id and txt ~ 'right (person|contact) to (talk|speak|reach)' then
    score := score + 2; why := array_append(why, 'tournure');
  end if;

  -- 3. Plusieurs liens dans un message sans SIRET ni TVA.
  if no_id then
    select count(*) into n from regexp_matches(txt, 'https?://|www\.', 'g');
    if n >= 2 then score := score + 2; why := array_append(why, 'liens'); end if;
  end if;

  -- 4. Formulaire public rempli en moins de 3 secondes.
  if new.page like '/%' and new.kind = 'contact' and new.fill_ms is not null and new.fill_ms < 3000 then
    score := score + 3; why := array_append(why, 'trop_rapide');
  end if;

  -- 5. Même adresse : 5 messages ou plus dans l'heure depuis le formulaire public.
  if new.page like '/%' and coalesce(new.email, '') <> '' then
    select count(*) into n from public.messages
     where lower(email) = lower(new.email) and created_at > now() - interval '1 hour';
    if n >= 5 then score := score + 3; why := array_append(why, 'repetition'); end if;
  end if;

  -- 6. Rafale : 20 messages ou plus en 10 minutes, tous expéditeurs confondus.
  if no_id then
    select count(*) into n from public.messages where created_at > now() - interval '10 minutes';
    if n >= 20 then score := score + 3; why := array_append(why, 'rafale'); end if;
  end if;

  new.spam_score := score;
  if score >= 3 then
    new.quarantined := true;
    new.spam_reason := array_to_string(why, ', ');
  end if;
  return new;
exception when others then
  -- En cas d'erreur du filtre, le message passe normalement.
  new.spam_score := 0; new.spam_reason := null; new.quarantined := false;
  return new;
end $$;

drop trigger if exists trg_messages_spam_guard on public.messages;
create trigger trg_messages_spam_guard before insert on public.messages
  for each row execute function public.messages_spam_guard();

-- Les deux suites existantes (fiche contact, alerte Make) ne partent plus pour un message en quarantaine.
drop trigger if exists trg_contacts_from_message on public.messages;
create trigger trg_contacts_from_message after insert on public.messages
  for each row when (not new.quarantined) execute function public.contacts_from_message();

drop trigger if exists trg_notify_make_new_message on public.messages;
create trigger trg_notify_make_new_message after insert on public.messages
  for each row when (not new.quarantined) execute function public.notify_make_new_message();

-- Consulter la quarantaine :
--   select created_at, email, company, subject, spam_reason, left(message, 200) from public.messages
--    where quarantined order by created_at desc;
-- Libérer un message retenu à tort (l'alerte et le CRM ne repartent pas seuls : le traiter à la main) :
--   update public.messages set quarantined = false where id = '…';
