-- Run in your own Supabase project's SQL Editor. No service-role key in the site.
begin;
create table if not exists public.partlab_workspaces (
  user_id uuid primary key references auth.users(id) on delete cascade,
  payload jsonb not null check (jsonb_typeof(payload) = 'object' and octet_length(payload::text) <= 2000000),
  revision bigint not null default 1 check (revision > 0),
  updated_at timestamptz not null default now()
);
alter table public.partlab_workspaces enable row level security;
revoke all on public.partlab_workspaces from anon, authenticated;
grant select, insert, update on public.partlab_workspaces to authenticated;
drop policy if exists partlab_read_own on public.partlab_workspaces;
create policy partlab_read_own on public.partlab_workspaces for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists partlab_insert_own on public.partlab_workspaces;
create policy partlab_insert_own on public.partlab_workspaces for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists partlab_update_own on public.partlab_workspaces;
create policy partlab_update_own on public.partlab_workspaces for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
commit;
