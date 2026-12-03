create table public.academy_activity (
  user_id uuid not null references auth.users(id) on delete cascade,
  item_key text not null check (char_length(item_key) between 3 and 120),
  kind text not null check (kind in ('lesson','question','bookmark','flashcard','settings')),
  value jsonb not null check (jsonb_typeof(value) = 'object' and octet_length(value::text) <= 8192),
  updated_at timestamptz not null default now(),
  primary key (user_id, item_key)
);
alter table public.academy_activity enable row level security;
revoke all on public.academy_activity from public, anon, authenticated;
grant select, insert, update, delete on public.academy_activity to authenticated;
create policy "read own activity" on public.academy_activity for select to authenticated using ((select auth.uid()) = user_id);
create policy "insert own activity" on public.academy_activity for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "update own activity" on public.academy_activity for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "delete own activity" on public.academy_activity for delete to authenticated using ((select auth.uid()) = user_id);

