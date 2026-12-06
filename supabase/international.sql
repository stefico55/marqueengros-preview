-- Clients étrangers (déc. 2026) : pays réel dans le CRM et contrôle TVA dans l'alerte équipe.
-- À exécuter une fois dans Supabase (SQL Editor) au moment de la mise en production du formulaire international.
-- Compatible avec l'ancien formulaire : sans pays ni contrôle VIES, le message reste celui d'avant.

-- Pays déduit du préfixe du numéro de TVA (formulaire de contact : le pays n'y est pas demandé).
create or replace function public.country_from_vat(v text) returns text language sql immutable as $$
  select case upper(left(regexp_replace(coalesce(v,''), '[\s.\-]', '', 'g'), 2))
    when 'FR' then 'France' when 'BE' then 'Belgique' when 'LU' then 'Luxembourg' when 'NL' then 'Pays-Bas'
    when 'ES' then 'Espagne' when 'DE' then 'Allemagne' when 'IT' then 'Italie' when 'PT' then 'Portugal'
    when 'AT' then 'Autriche' when 'BG' then 'Bulgarie' when 'CY' then 'Chypre' when 'HR' then 'Croatie'
    when 'DK' then 'Danemark' when 'EE' then 'Estonie' when 'FI' then 'Finlande' when 'EL' then 'Grèce'
    when 'HU' then 'Hongrie' when 'IE' then 'Irlande' when 'LV' then 'Lettonie' when 'LT' then 'Lituanie'
    when 'MT' then 'Malte' when 'PL' then 'Pologne' when 'CZ' then 'République tchèque' when 'RO' then 'Roumanie'
    when 'SK' then 'Slovaquie' when 'SI' then 'Slovénie' when 'SE' then 'Suède'
    else null end
$$;

-- Formulaire de contact : le contact prend le pays de son numéro de TVA (au lieu de « France » par défaut).
create or replace function public.contacts_from_message() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.email is null or new.email = '' then return new; end if;
  insert into public.contacts (email, company, name, phone, siret, tva, country, source, newsletter, is_test, first_seen, last_seen, messages_count)
  values (lower(new.email), new.company, new.name, new.phone, new.siret, new.tva,
          coalesce(public.country_from_vat(new.tva), 'France'), new.kind,
          new.kind = 'newsletter', lower(new.email) like '%@marqueengros.test', new.created_at, new.created_at, 1)
  on conflict (email) do update set
    company = coalesce(excluded.company, contacts.company),
    name = coalesce(excluded.name, contacts.name),
    phone = coalesce(excluded.phone, contacts.phone),
    siret = coalesce(excluded.siret, contacts.siret),
    tva = coalesce(excluded.tva, contacts.tva),
    newsletter = contacts.newsletter or excluded.newsletter,
    last_seen = excluded.last_seen,
    messages_count = contacts.messages_count + 1;
  return new;
end $$;

-- Demande de compte pro : l'alerte indique le pays et le résultat du contrôle TVA (VIES).
-- Le contrôle est fait par le site au moment de l'inscription : avant de facturer hors taxe, le reconfirmer sur
-- https://ec.europa.eu/taxation_customs/vies/
create or replace function public.notify_new_pro(uid uuid, m jsonb, mail text)
returns void language plpgsql security definer set search_path to 'public' as $$
declare
  pays text := coalesce(nullif(m->>'country',''), 'France');
  vies text := coalesce(m->>'vies','');
  txt text;
begin
  if mail is null or coalesce(m->>'siret','') = '' then return; end if;
  insert into public.contacts (email, company, name, phone, siret, tva, delivery_address, delivery_zip, delivery_city,
                               billing_address, billing_zip, billing_city, country, source, first_seen, last_seen, messages_count)
  values (lower(mail), m->>'company', m->>'name', m->>'phone', m->>'siret', m->>'tva',
          m->>'delivery_address', m->>'delivery_zip', m->>'delivery_city',
          m->>'billing_address', m->>'billing_zip', m->>'billing_city', pays, 'compte-pro', now(), now(), 0)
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
    country = excluded.country;
  if pays = 'France' and vies = '' then
    txt := 'Nouvelle demande de compte pro à valider (SIRET à vérifier, puis approved = true dans Supabase).';
  else
    txt := 'Nouvelle demande de compte pro à valider. Pays : ' || pays || '. Identifiant d''entreprise : ' || (m->>'siret') || '. '
      || case vies
           when 'valide' then 'TVA ' || coalesce(m->>'tva','') || ' : VALIDE sur VIES' || coalesce(' (' || nullif(m->>'vies_name','') || ')', '') || '.'
           when 'invalide' then 'TVA ' || coalesce(m->>'tva','') || ' : NON VALIDE sur VIES, ne pas facturer hors taxe sans vérification.'
           when 'indisponible' then 'TVA ' || coalesce(m->>'tva','') || ' : contrôle VIES indisponible au moment de l''inscription, à vérifier à la main.'
           else 'Hors Union européenne ou sans numéro de TVA : pas de contrôle VIES.' end
      || ' Puis approved = true dans Supabase.';
  end if;
  insert into public.messages (kind, email, name, company, phone, siret, tva, activity, subject, message, lang, page)
  values ('contact', lower(mail), m->>'name', m->>'company', m->>'phone', m->>'siret', m->>'tva',
          m->'details'->'champs'->>'activity', 'Demande d''ouverture de compte pro', txt,
          coalesce(m->>'lang','fr'), 'Compte pro');
end $$;
