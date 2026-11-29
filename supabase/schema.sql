-- Marque en Gros : connexion pro (Supabase Auth + RLS)
-- Principe : tout le monde peut voir le catalogue, seuls les comptes validés lisent les prix.

-- 1. Profil pro lié au compte (créé automatiquement à l'inscription, non validé par défaut)
create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  company text,
  siret text,
  phone text,
  approved boolean not null default false,
  created_at timestamptz not null default now()
);
alter table public.profiles enable row level security;

-- Le client lit son propre profil, jamais celui des autres
create policy "profil: lecture de son propre profil"
  on public.profiles for select to authenticated
  using (id = auth.uid());

-- Aucune policy d'écriture : le client ne peut pas se valider lui-même.
-- La validation se fait dans le tableau de bord Supabase (colonne approved).

create function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (id, company, siret, phone)
  values (new.id,
          new.raw_user_meta_data->>'company',
          new.raw_user_meta_data->>'siret',
          new.raw_user_meta_data->>'phone');
  return new;
end $$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- 2. Prix : lisibles uniquement par un compte pro validé
create table public.prices (
  model text primary key,          -- nom du modèle en majuscules (MALED, TAMAR...)
  wholesale numeric(8,2) not null, -- prix grossiste / pièce
  retail numeric(8,2) not null     -- prix public conseillé
);
alter table public.prices enable row level security;

create policy "prix: comptes pros validés"
  on public.prices for select to authenticated
  using (exists (select 1 from public.profiles p where p.id = auth.uid() and p.approved));

insert into public.prices (model, wholesale, retail) values
  ('ALESSIO TEAM',15.9,74.9),('ROMEO TEAM',14.9,69.9),
  ('TAYRON TEAM',5.9,29.9),('TIAGO TEAM',5.9,29.9),('TOLGA TEAM',5.9,29.9),('TIMEO TEAM',5.9,29.9),
  ('PAWEL TEAM',9.9,39.9),('PRESTON TEAM',9.9,39.9),
  ('MALED',6.9,19.99),('MERLED',7.9,24.99),('MILBED',4.9,29.9),('MILED',6.9,19.99),('MEJED',7.9,24.99),
  ('AIPTER HOOD',25,109),('AVALANCHE HOOD',23,99),('BRIWOOD',42,209),
  ('COPAIN HOOD',25,109),('UMMOS',26,119),('VAIPTER HOOD',20,89),
  ('TAMAR',21.9,119.9);
