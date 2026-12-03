-- Alerte équipe + ligne CRM à chaque nouvelle demande de compte pro.
-- Chaîne : profil créé/complété -> contacts (adresses) -> messages (kind 'signup') -> webhook Make (alerte info@ + tableur CRM).
create or replace function public.notify_new_pro(uid uuid, m jsonb, mail text)
returns void language plpgsql security definer set search_path to 'public' as $$
begin
  if mail is null or coalesce(m->>'siret','') = '' then return; end if;
  insert into public.contacts (email, company, name, phone, siret, tva, delivery_address, delivery_zip, delivery_city,
                               billing_address, billing_zip, billing_city, country, source, first_seen, last_seen, messages_count)
  values (lower(mail), m->>'company', m->>'name', m->>'phone', m->>'siret', m->>'tva',
          m->>'delivery_address', m->>'delivery_zip', m->>'delivery_city',
          m->>'billing_address', m->>'billing_zip', m->>'billing_city', m->>'country', 'compte-pro', now(), now(), 0)
  on conflict (email) do update set
    company = coalesce(excluded.company, contacts.company), name = coalesce(excluded.name, contacts.name),
    phone = coalesce(excluded.phone, contacts.phone), siret = coalesce(excluded.siret, contacts.siret),
    tva = coalesce(excluded.tva, contacts.tva),
    delivery_address = coalesce(excluded.delivery_address, contacts.delivery_address),
    delivery_zip = coalesce(excluded.delivery_zip, contacts.delivery_zip),
    delivery_city = coalesce(excluded.delivery_city, contacts.delivery_city),
    billing_address = coalesce(excluded.billing_address, contacts.billing_address),
    billing_zip = coalesce(excluded.billing_zip, contacts.billing_zip),
    billing_city = coalesce(excluded.billing_city, contacts.billing_city),
    country = coalesce(excluded.country, contacts.country);
  insert into public.messages (kind, email, name, company, phone, siret, tva, activity, subject, message, lang, page)
  values ('contact', lower(mail), m->>'name', m->>'company', m->>'phone', m->>'siret', m->>'tva',
          m->'details'->'champs'->>'activity', 'Demande d''ouverture de compte pro',
          'Nouvelle demande de compte pro à valider (SIRET à vérifier, puis approved = true dans Supabase).',
          coalesce(m->>'lang','fr'), 'Compte pro');
end $$;

create or replace function public.handle_new_user() returns trigger language plpgsql security definer set search_path to '' as $$
begin
  insert into public.profiles (id, full_name, company, siret, phone, details)
  values (new.id, new.raw_user_meta_data->>'name', new.raw_user_meta_data->>'company', new.raw_user_meta_data->>'siret',
          new.raw_user_meta_data->>'phone', new.raw_user_meta_data->'details');
  begin perform public.notify_new_pro(new.id, new.raw_user_meta_data, new.email); exception when others then null; end;
  return new;
end $$;

create or replace function public.sync_profile_from_meta() returns trigger language plpgsql security definer set search_path to '' as $$
begin
  update public.profiles
     set company = coalesce(new.raw_user_meta_data->>'company', company),
         siret   = coalesce(new.raw_user_meta_data->>'siret', siret),
         phone   = coalesce(new.raw_user_meta_data->>'phone', phone)
   where id = new.id;
  if coalesce(old.raw_user_meta_data->>'siret','') = '' then
    begin perform public.notify_new_pro(new.id, new.raw_user_meta_data, new.email); exception when others then null; end;
  end if;
  return new;
end $$;
