-- Cafe Strych Manager V5.9 – rezerwacja stolika ze strony maksymalnie 7 dni do przodu
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. (Można uruchomić ponownie – podmienia tylko funkcję.)
-- Dotyczy tylko rezerwacji wysłanych ze strony (source = 'www').
-- Rezerwacje wpisywane przez obsługę w aplikacji (np. telefoniczne) – bez limitu.
-- Pozostałe zabezpieczenia bez zmian: 40 próśb na godzinę, 3 z jednego numeru na dobę.

create or replace function public.www_booking_limit() returns trigger
language plpgsql security definer set search_path = public as $$
declare tel text; n int;
begin
  if coalesce(new.source, '') <> 'www' or auth.uid() is not null then return new; end if;
  -- V5.9: stolik online najdalej 7 dni do przodu (dzień liczony wg czasu polskiego)
  if (new.start_at at time zone 'Europe/Warsaw')::date > (now() at time zone 'Europe/Warsaw')::date + 7 then
    raise exception 'Rezerwację stolika przyjmujemy maksymalnie 7 dni do przodu – wybierz wcześniejszą datę.';
  end if;
  select count(*) into n from public.bookings where source = 'www' and created_at > now() - interval '1 hour';
  if n >= 40 then
    raise exception 'Za dużo próśb o rezerwację w krótkim czasie. Zadzwoń do nas: 58 620 30 38.';
  end if;
  tel := regexp_replace(coalesce(substring(new.notes from 'tel\.?\s*:?\s*(\+?[0-9][0-9 -]{6,}[0-9])'), ''), '[^0-9]', '', 'g');
  if length(tel) >= 9 then
    select count(*) into n from public.bookings
     where source = 'www' and created_at > now() - interval '24 hours'
       and right(regexp_replace(coalesce(substring(notes from 'tel\.?\s*:?\s*(\+?[0-9][0-9 -]{6,}[0-9])'), ''), '[^0-9]', '', 'g'), 9) = right(tel, 9);
    if n >= 3 then
      raise exception 'Z tego numeru wysłano już kilka próśb dzisiaj. Zadzwoń do nas: 58 620 30 38.';
    end if;
  end if;
  return new;
end $$;
revoke all on function public.www_booking_limit() from public, anon, authenticated;
drop trigger if exists bookings_www_limit on public.bookings;
create trigger bookings_www_limit before insert on public.bookings
  for each row execute function public.www_booking_limit();

notify pgrst, 'reload schema';
