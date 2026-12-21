-- Cafe Strych Manager V5.9 (SQL 5.10) – osobny wybór „Czat ogólny – wszystkie wiadomości”
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Można uruchomić ponownie.
-- Pozostałe rodzaje powiadomień (rezerwacje, błędy, wiadomości od kierownika, czat prywatny, zamiany)
-- mają już swoje kolumny – ten skrypt dodaje tylko jedną nową.
alter table public.push_subscriptions add column if not exists notify_chat_general boolean not null default true;
notify pgrst, 'reload schema';
