-- Cafe Strych – kto ma jaką rolę (TYLKO ODCZYT, niczego nie zmienia)
-- Uruchom w Supabase: SQL Editor → wklej całość → Run i wyślij zrzut wyniku.
-- Utarg miesięczny i roczny widzą w aplikacji tylko konta z rolą „kierownik” lub „admin”.
select coalesce(full_name, '(bez nazwy)') as osoba,
       email,
       case role when 'admin' then 'ADMIN' when 'manager' then 'KIEROWNIK' else 'pracownik' end as rola,
       case when active is false then 'zablokowane / czeka' else 'aktywne' end as konto
from public.profiles
order by case role when 'admin' then 0 when 'manager' then 1 else 2 end, full_name;
