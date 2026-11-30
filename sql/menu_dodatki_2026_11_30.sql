-- Cafe Strych – grzańce Z ALKOHOLEM: wino i piwo (30.11.2026)
-- Dodaje tylko te dwie pozycje (VAT 23%). Wersje bezalkoholowe zostają bez zmian.
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Można uruchomić ponownie – niczego nie zdubluje.
insert into public.menu_items (name, category, price, tax_rate, active)
select v.name, v.category, v.price, v.tax_rate, true
from (values
  ('Wino czerwone z przyprawami 0,2 l (z alkoholem)', 'Grzańce', 20.00, 23),
  ('Piwo z przyprawami 0,5 l (z alkoholem)',          'Grzańce', 21.00, 23)
) as v(name, category, price, tax_rate)
where not exists (select 1 from public.menu_items m where lower(m.name) = lower(v.name));

select name, category, price, tax_rate, active from public.menu_items
where category = 'Grzańce' order by name;
