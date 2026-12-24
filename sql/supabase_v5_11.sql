-- Cafe Strych Manager V5.10 (SQL 5.11) – „widok pracownika na tabletach firmowych” dla wybranych kont
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Można uruchomić ponownie.
-- Konto kierownika/admina z tą opcją na TABLECIE FIRMOWYM widzi aplikację jak pracownik
-- (bez utargu miesięcznego, ustawień itp.). Na własnym telefonie dalej ma pełny widok.
-- Włącza/wyłącza tylko administrator (Ustawienia → Konta w aplikacji).

alter table public.profiles add column if not exists tablet_worker_view boolean not null default false;

create or replace function public.set_tablet_worker_view(p_user uuid, p_on boolean)
returns void language plpgsql security definer set search_path = public as $$
declare v_name text; v_me text;
begin
  if not public.is_admin() then raise exception 'Tę opcję zmienia tylko administrator.'; end if;
  select coalesce(full_name, email) into v_name from public.profiles where id = p_user;
  if not found then raise exception 'Nie ma takiego konta.'; end if;
  perform set_config('cafe.admin_op', 'on', true);
  update public.profiles set tablet_worker_view = coalesce(p_on, false) where id = p_user;
  begin
    select email into v_me from public.profiles where id = auth.uid();
    insert into public.activity_logs (action, user_email)
    values (format('Widok pracownika na tabletach – %s: %s', case when p_on then 'włączony' else 'wyłączony' end, coalesce(v_name, '—')),
            v_me);
  exception when others then null;
  end;
end $$;

revoke all on function public.set_tablet_worker_view(uuid, boolean) from public, anon;
grant execute on function public.set_tablet_worker_view(uuid, boolean) to authenticated;

notify pgrst, 'reload schema';
