# Cafe Strych – repozytorium testowe

| Ścieżka | Co to jest |
|---|---|
| `index.html` + `img/` | Strona lokalu (v1.5) – aktualności, menu, galeria, rezerwacje |
| `.htaccess` + `WDROZENIE-OVH.md` | Ustawienia serwera OVH (przekierowania ze starego WordPressa, HTTPS, pamięć podręczna) i instrukcja wgrania na cafestrychgdynia.pl |
| `panel/` | Aplikacja **Cafe Strych Manager V3.9** (instalowana na telefonie, z powiadomieniami) (logowanie przez Supabase) |
| `sql/` | Skrypty do Supabase – uruchamiać po kolei: `supabase_v3_5_1.sql` (naprawa tabel), `supabase_v3_4.sql`, `supabase_v3_5.sql`, `supabase_v3_6.sql` (powiadomienia), `supabase_v3_7.sql` (bezpieczeństwo), `supabase_v3_8.sql` (powiadomienia + anulowanie rachunków; zawiera v3.6) |
| `supabase/functions/notify-booking/` | Funkcja wysyłająca powiadomienia push – konfiguracja w `POWIADOMIENIA.md` |
| `podglad/` | Wersje bez logowania na danych demo – do testów, nic nie zapisują w bazie |
| `zrodla/` | Karta menu (`menu_data.py`) i skrypty budujące stronę oraz podgląd |

Na serwerze klienta: zawartość głównego katalogu (bez `sql/`, `podglad/`, `zrodla/`) → katalog główny domeny, aplikacja dostępna pod `/panel/`.

## V5.10 – 24.12.2026
- Konta i role → przełącznik „Na tabletach firmowych: widok pracownika” (tylko admin, dla kont kierowników i adminów). Takie konto na tablecie firmowym widzi aplikację jak pracownik (bez utargu miesięcznego, ustawień, przełącznika widoku); na własnym telefonie ma pełny widok.
- SQL: `sql/supabase_v5_11.sql` (kolumna profiles.tablet_worker_view + funkcja set_tablet_worker_view, wpis w logach).

## V5.9.1 – 24.12.2026
- SMS potwierdzenia rezerwacji: „Stolik trzymamy 15 minut od godziny rezerwacji – po tym czasie rezerwacja zostaje anulowana.”

## V5.9 – 21.12.2026
- Powiadomienia → „Co ma przychodzić”: każdy wybiera rodzaje powiadomień (zgłoszenia błędów, wiadomości do mnie, wiadomości od kierownika, nowe rezerwacje, zamiany zmian, czat ogólny). Wybór obowiązuje na wszystkich urządzeniach tej osoby, a nowe urządzenie przejmuje wybór z poprzedniego.
- Ponowne włączenie powiadomień nie resetuje już wyboru.
- SQL: `sql/supabase_v5_10.sql` (kolumna notify_chat_general); Edge Function `notify-booking` – czat ogólny bez oznaczenia korzysta z notify_chat_general.

## V5.8.5 / Strona v1.9.4 – 12.12.2026
- Płatność: metoda odczytywana od razu; jeśli okno płatności zamknięto w trakcie synchronizacji, płatność jest przerywana z komunikatem (zamiast błędu `$('#payMethod')`).
- Po wylogowaniu aplikacja nie odświeża już widoków (błąd „reading 'email'” z null).
- Raport błędów ignoruje szum wstrzykiwany przez portfele kryptowalut w przeglądarce (`window.ethereum` itp.) – w aplikacji i na stronie.

## Strona v1.9.3 / SQL V5.9 – 04.12.2026
- Formularz pokazuje komunikat z bazy (limit 7 dni, za dużo próśb, limit na numer) zamiast ogólnego „Nie udało się wysłać”.
- Rezerwacja stolika ze strony maksymalnie 7 dni do przodu (`CONFIG.maxDaysAhead`); kalendarz nie pozwala wybrać dalszej daty, a baza odrzuca takie prośby (`sql/supabase_v5_9.sql`).
- Rezerwacje wpisywane przez obsługę w aplikacji – bez limitu.

## Strona – menu 30.11.2026
- Nowa sekcja „Gdyńska rodzina koktajli” (9 koktajli, Synek Mamusi przeniesiony z „Nasze pomysły”).
- „Grzańce z alkoholem”: wino, miód pitny, piwo, cydr (z pojemnościami); grzańce bezalkoholowe bez zmian.
- `sql/menu_zgodnosc_2026_11_30.sql` – raport (tylko odczyt) porównujący menu POS z kartą.

## V5.8.4 – 25.11.2026
- Ustawienia → Przegląd: kafelki „Historia rachunków” i „Tablety firmowe” mają podpisy (wcześniej pokazywały „undefined”).

## V5.8.3 – 20.11.2026
- Sprawdzanie nowej wersji lżejsze: co 5 minut tylko krótkie zapytanie HEAD (kilkaset bajtów), całą aplikację pobiera dopiero, gdy plik na serwerze się zmienił.
- Samo odświeża się wyłącznie po powrocie do aplikacji po co najmniej 10 minutach przerwy, poza POS, rezerwacjami i zakupami, bez otwartego okna i niewysłanych zmian; w pozostałych przypadkach tylko pasek „Odśwież”.

## V5.8.2 – 20.11.2026
- Nowa wersja aplikacji bez wyłączania: co 5 minut i po powrocie do aplikacji sprawdza, czy na serwerze jest nowsza wersja; pokazuje pasek „Jest nowa wersja – Odśwież”, a po powrocie do aplikacji (bez otwartego okna i niewysłanych zmian z POS) odświeża się sama.
- Liczba nieprzeczytanych wiadomości z czatu także na ikonie aplikacji (tam, gdzie system to obsługuje).

## V5.8.1 – 20.11.2026
- Nowy produkt: kategoria wybierana z listy istniejących (albo „＋ Nowa kategoria…”), VAT podpowiada się z wybranej kategorii.

## Strona v1.9 – 20.11.2026
- Przygotowane Google Analytics 4 z banerem zgody na cookies: statystyki ładują się dopiero po „Akceptuję”, w stopce link „Ustawienia cookies”.
- Zdarzenia: wysłana rezerwacja, kliknięcie telefonu, kliknięcie e-maila.
- Polityka prywatności (`polityka-prywatnosci.html`, administrator: AB Inwestor sp. z o.o.) – link w stopce, w banerze cookies i przy zgodzie w formularzu rezerwacji; workflow „Wgraj na OVH” wysyła też ten plik.
- Tag Google `GTM-KWMKN7D9` wpisany w `CONFIG.gaId` (`zrodla/strona-szablon.html`).

## V5.8 – 20.11.2026
- Dzielenie rachunku: przycisk „✂ Podziel” przenosi wybrane pozycje (także część sztuk) na nowy rachunek przy tym samym stoliku.
- Dzielić może pracownik i kierownik, na tablecie firmowym i z internetem; podział zapisuje się w historii obu rachunków.
- SQL: `sql/supabase_v5_8.sql`.

## V5.7.1 – 20.11.2026
- Pracownik (na tablecie firmowym) może dać rabat i anulować rachunek – otwarty i opłacony.
- Usuwanie rachunków na zawsze – tylko kierownik i administrator.
- SQL: `sql/supabase_v5_7_1.sql`.

## Aplikacja V5.7 – 20.11.2026
- Pracownik (na tablecie firmowym) przyjmuje płatność i zamyka rachunek. Rabat i anulowanie – kierownik.
- Kierownik aktywuje i blokuje konta pracowników: Pracownicy → Konta w aplikacji (konta czekające na aktywację są na górze). Role zmienia tylko administrator.
- SQL: sql/supabase_v5_7.sql.

## Aplikacja V5.6.2 – 11.11.2026
- Start → Dzisiejsze rezerwacje: odrzucona rezerwacja ma znacznik „✕ Rezerwacja odrzucona” i jest przekreślona; nie wlicza się do licznika rezerwacji i gości.

## Aplikacja V5.6.1 – 11.11.2026
- Po odrzuceniu rezerwacji: okno z gotowym SMS-em o braku wolnych miejsc i przyciskiem „📱 Wyślij SMS o odmowie”. W edycji rezerwacji przycisk SMS wysyła odmowę, gdy status to „Odrzucona”.
- Poprawiona odmiana dnia tygodnia w SMS-ach („na środę”, „na sobotę”).

## Aplikacja V5.6 – 06.11.2026 (poprawki po audycie)
- Wylogowanie czyści z urządzenia zapisane dane aplikacji (ważne na wspólnych tabletach).
- Serwer (.htaccess): dodatkowe nagłówki bezpieczeństwa (HTTPS na stałe, ochrona przed osadzaniem w obcych stronach, blokada plików technicznych).
- SQL: sql/supabase_v5_6_bezpieczenstwo.sql (ochrona ról i kont, usunięcie starych zasad, zamiany zmian tylko przez aplikację, limit próśb o rezerwację ze strony) oraz sql/audyt_bezpieczenstwa.sql (tylko odczyt – raport zasad w bazie).

## Aplikacja V5.5.5 – 06.11.2026
- Czat: „Administrator aplikacji” na samym dole, pod wiadomościami prywatnymi.

## Aplikacja V5.5.4 – 06.11.2026
- Nowe rezerwacje i inne zmiany pojawiają się bez restartu: odświeżenie po powrocie do aplikacji, co minutę, po powiadomieniu push i po odzyskaniu internetu; ponowne łączenie kanału na żywo po uśpieniu telefonu.
- Wgrać także panel/sw.js.

## Aplikacja V5.5.3 – 06.11.2026
- Stopka: „Created and designed by DWSystem” z linkiem do dwsystem.eu.

## Aplikacja V5.5.2 – 06.11.2026
- Czat: konto daniosagand@gmail.com przypięte na górze jako „Administrator aplikacji” – każdy może napisać z pytaniem.

## Aplikacja V5.5.1 – 06.11.2026
- Edycja rezerwacji: przyciski obok siebie – Zapisz, 📱 Wyślij SMS (z danych w formularzu), Usuń.

## Aplikacja V5.5 – 06.11.2026
- Rezerwacje: pole „Telefon gościa”; po zatwierdzeniu rezerwacji okno z gotową treścią i przyciskiem „📱 Wyślij SMS” – otwiera SMS-y z wpisanym numerem i treścią potwierdzenia.
- „System i logi”: kto dodał, zatwierdził, odrzucił, zmienił lub usunął rezerwację (SQL: sql/supabase_v5_5.sql).
- Menu pod imieniem u administratora bez pozycji, które są w Ustawieniach (zostały: Moje konto, Ustawienia, Powiadomienia, Zgłoś błąd, Wyloguj).

## Aplikacja V5.4.2 + Strona v1.8.6 – 06.11.2026
- Zgłaszanie błędów pomija „błędy” wstrzykiwane przez wbudowane przeglądarki Facebooka/Instagrama (np. _AutofillCallbackHandler) – to nie są błędy strony.

## Aplikacja V5.4.1 – 04.11.2026
- Dolny pasek liczony na żywo z widocznej wysokości ekranu (iPhone składany, obrót, powrót do aplikacji); przy otwartej klawiaturze pasek się chowa.

## Aplikacja V5.4 – 03.11.2026
- Tablety firmowe: pracownik na swoim telefonie ma tylko Start (wiadomości), Grafik, Czat i Moje konto (dokumenty). POS, Rezerwacje i Zakupy ma dopiero po zalogowaniu na tablecie zarejestrowanym jako firmowy (Menu konta / Ustawienia → 📱 Tablety firmowe). Kierownik i administrator – bez ograniczeń.
- Blokada działa też w bazie (zapis do rachunków, rezerwacji i zakupów tylko z tabletu firmowego lub przez kierownika).
- Na tablecie u góry: nazwa tabletu i osoby – kliknięcie wylogowuje (zmiana osoby).
- SQL: sql/supabase_v5_4.sql.

## Aplikacja V5.3.2 – 03.11.2026
- Rezerwacja: „Liczba osób” obok „Nazwa / nazwisko” – krótszy formularz.

## Aplikacja V5.3.1 – 03.11.2026
- Czat: „Wyświetlono” – w prywatnej rozmowie ✓ Wysłano / ✓✓ Wyświetlono z godziną; w czacie ogólnym kto wyświetlił (kliknięcie pokazuje pełną listę: kto i kiedy, kto jeszcze nie).
- Usuwanie kont: administrator usuwa konta pracowników i kierowników (Ustawienia → Konta i role), kierownik – konta pracowników (Pracownicy → Konta w aplikacji). Konta administratora nie da się usunąć.
- SQL: sql/supabase_v5_3_1.sql.

## Aplikacja V5.3 – 03.11.2026
- 💬 Czat (nowa zakładka): czat ogólny z oznaczaniem osób (@imię) i wiadomości prywatne; licznik nieprzeczytanych, powiadomienia push (oznaczenie ma osobne powiadomienie).
- 🔁 Zamiany zmian: pracownik oddaje lub zamienia swoją zmianę (konkretnej osobie albo „ktokolwiek chętny”), druga osoba przyjmuje, kierownik zatwierdza – grafik zmienia się sam. Zatwierdzanie można wyłączyć w Ustawieniach → Grafik. Powiadomienia push na każdym etapie.
- ✨ Propozycja grafiku (kierownik): układa zmiany na tydzień lub miesiąc z dyspozycyjności, równo rozkładając godziny; godziny zmian w poszczególne dni do ustawienia; przed dodaniem można wszystko poprawić.
- Usunięte informacje o etacie pracownika.
- SQL: sql/supabase_v5_3.sql. Funkcja notify-booking: wklej nowy supabase/functions/notify-booking/index.ts → Deploy.

## Aplikacja V5.2 + Strona v1.8.5 – 03.11.2026
- POS: „＋ Inny produkt” – produkt spoza menu (nazwa, cena, ilość, VAT) tylko na ten rachunek; działa też offline.
- Grafik: pracownik widzi grafik całego zespołu, swoje zmiany wyróżnione.
- Rezerwacje: bez pola „Czas trwania”; stolik maksymalnie 10 osób (więcej – sala u właścicielki).
- Strona: e-mail strychgdynia@op.pl w Kontakcie i stopce; stolik do 10 osób.
- SQL: sql/supabase_v5_1_3.sql (usunięcie starej zasady bookings_room_valid).

## Aplikacja V5.1.2 – 03.11.2026
- Kierownik ma te same prawa do rachunków co administrator: anuluje opłacony rachunek i usuwa z historii każdy rachunek (z tym samym ostrzeżeniem).
- SQL: sql/supabase_v5_1_2.sql.

## Aplikacja V5.1.1 – 03.11.2026
- Powiadomienia push o wiadomościach od kierownika dla pracowników. „🔔 Powiadomienia” w menu konta jest teraz dostępne dla każdego.
- SQL: sql/supabase_v5_1_1.sql. Funkcja notify-booking: wklej nowy supabase/functions/notify-booking/index.ts w Supabase → Edge Functions → notify-booking → Code → Deploy.

## Aplikacja V5.1 – 03.11.2026
- Historia rachunków dla kierownika i administratora: kto i o której otworzył rachunek, dodał lub usunął pozycję, dał rabat, przyjął płatność, anulował. Wpisy poza godzinami pracy lokalu są oznaczone. Menu konta → „Historia rachunków”, Ustawienia → „Historia rachunków” oraz przycisk 🕓 na każdym rachunku.
- SQL: sql/supabase_v4_9.sql (historię zapisuje baza – nie da się jej ominąć ani edytować z aplikacji).

## Aplikacja V5.0.6 – 29.10.2026
- Dolny pasek nie przesuwa się przy przewijaniu w Safari na iPhonie (aplikacja przewija się we własnym kontenerze).

## Aplikacja V5.0.5 – 29.10.2026
- Lokal: „Edytuj” w prawym górnym rogu kafelka sali, „+ Dodaj stolik” w edycji sali; „Wróć” w Lokal i Menu POS po prawej, równo z tytułem.
- Kafelki na Start (Sprzedaż, Otwarte rachunki, Rezerwacje) i w Lokal (Sale, Stoliki, Miejsca siedzące) w jednej linii.

## Aplikacja V5.0.4 + Strona v1.8.4 – 29.10.2026
- Lokal: tylko sale i przypisane do nich stoliki (bez „miejsc” i bez górnego „+ Stolik”); w edycji sali i stolika „Usuń” obok „Zapisz”; usunięcie sali pyta o potwierdzenie i wymienia jej stoliki.
- Strona: przy sali/lokalu przycisk „Wróć” do formularza rezerwacji – wpisane dane zostają.

## Strona v1.8.3 – 29.10.2026
- Ceny rezerwacji sali (1200 zł) i całego lokalu (5000 zł) na kartach w sekcji Imprezy.
- sql/grafik_listopad_2026.sql – grafik na listopad z kartki.

## Strona v1.8.2 – 29.10.2026
- Rezerwacja sali (do 20 osób) i całego lokalu (do 40 osób) tylko telefonicznie u właścicielki: +48 693 971 009. Przyciski na stronie i wybór w formularzu pokazują ten numer zamiast formularza.

## Aplikacja V5.0.3 + Strona v1.8.1 – 29.10.2026
- Plakaty w aktualnościach: pionowe zdjęcie (np. grafik muzyków) na karcie pokazuje się w całości na rozmytym tle, a po kliknięciu (także w zdjęcie) w oknie – w pełnym rozmiarze, bez przycinania. W aplikacji podgląd rozpoznaje plakat („na stronie pokaże się w całości”). Zdjęcia aktualności zapisywane w 2000 px (czytelny drobny tekst).
- Szablon strony zawiera skrypt zgłaszania błędów do Jarvisa (dodany w commitach #1–#4), więc przebudowa strony go nie usuwa.

## Aplikacja V5.0 + Strona v1.8 – 26.10.2026 (wymaga sql/supabase_v4_8.sql)
- 13 nowych zdjęć od klientki (img/foto-*.webp, zmniejszone do 1600 px, baner 2400 px): pierwszy slajd banera (bar z pianinem), zdjęcie przy każdej zakładce menu (zmienia się z zakładką, z podpisem), tło sekcji „Muzyka” (pianino), zdjęcie w „Imprezy” (planszówki), wszystkie w galerii.
- Galeria do samodzielnej obsługi: Ustawienia → „Galeria strony” (oraz menu konta kierownika „Galeria (strona)”): dodawanie kilku zdjęć naraz (automatycznie zmniejszane), opis każdego zdjęcia, kolejność ↑↓, ukrywanie i usuwanie. Strona pobiera galerię z bazy (tabela site_gallery) i odświeża się na żywo; gdy baza nie odpowiada – pokazuje zapasową listę. Na start w bazie są wszystkie zdjęcia strony z opisami.

## Aplikacja V4.9.1 – 26.10.2026
- Stopka: tylko nazwa, wersja i autor (bez opisu zmian). Menu konta bez „Zgłoszenia błędów” i przełącznika prywatności – są w Ustawieniach administratora; czerwony znaczek liczby zgłoszeń na „D” zostaje. Okno aktualności bez podpowiedzi pod polami „od/do”.

## Aplikacja V4.9 + Strona v1.7.2 – 26.10.2026 (wymaga sql/supabase_v4_7.sql)
- Aktualności: „Pokaż na stronie od / do” (data i godzina) – wpis pojawia się i znika sam; w aplikacji status „⏰ Pojawi się …” / „Widoczne do …” / „Zniknęło …”. Baza pilnuje tego także po stronie serwera.
- Pulpit: bez kafelka „Pracownicy” i bez „Następna zmiana”.
- POS: czytelna lista otwartych rachunków (nazwa, numer, godzina otwarcia, liczba sztuk, kwota – nic się nie nakłada).
- Zgłoszenia błędów: czerwony znaczek z liczbą otwartych zgłoszeń na przycisku konta („D”) i pozycja w menu konta; powiadomienie push do administratorów o nowym zgłoszeniu (funkcja notify-booking wdrożona, wersja 8).
- Pracownik: „Utarg” w POS – utarg dnia (dziś / wczoraj) z podziałem na karta/gotówka/BLIK/przelew, lista płatności, „📋 Kopiuj raport” i „🖨 Drukuj”.

## Aplikacja V4.8 – 23.10.2026
- Ustawienia administratora: opcje prywatności konta.

## Aplikacja V4.7 – 23.10.2026
- Ustawienia → Przegląd → „Podgląd na urządzeniach” (tylko na komputerze): Komputer / iPhone / iPad. Aplikacja otwiera się w ramce urządzenia (iPhone 393×852 z wyspą i paskiem, iPad 820×1180 pionowo lub poziomo), w środku działa prawdziwa aplikacja na Twoim koncie – można klikać i przełączać Admin/Kierownik/Pracownik. Ramka sama dopasowuje się do ekranu (np. udostępnianie ekranu w wideorozmowie). Esc lub „Zamknij” wraca do komputera.

## Aplikacja V4.6.1 – 23.10.2026
- Rabat działa też bez internetu (zapis w pamięci urządzenia, wysyłany przed płatnością). Offline nie działają tylko: anulowanie, edycja i usuwanie rachunków.

## Aplikacja V4.6 – 23.10.2026 (pełna ochrona: sql/supabase_v4_6.sql)
- POS odporny na brak internetu i zanik prądu: dodawanie/±/usuwanie pozycji, nowy rachunek i płatność zapisują się najpierw w pamięci urządzenia (skrzynka zmian w localStorage), potem wysyłają się po kolei. Bez internetu: czerwony pasek „📴 Brak internetu – zapisane w pamięci tego urządzenia (N czeka)”; po powrocie sieci wszystko wysyła się samo i pojawia się „✓ Wysłano zmiany zapisane offline (N)”.
- Zamknięcie aplikacji / zanik prądu / restart telefonu: niewysłane zmiany zostają w pamięci i wysyłają się przy następnym uruchomieniu. Aplikacja otwiera się także bez internetu (service worker + kopia ostatnich danych), na ostatnio zapisanych danych.
- Brak sieci nie czyści już danych na ekranie (wcześniej nieudane pobranie dawało puste listy).
- SQL v4.6: każde kliknięcie ma własny numer – jeśli zostanie wysłane dwa razy (zerwanie w trakcie wysyłania), baza go nie doliczy drugi raz. Płatność i nowy rachunek też mają własne numery (bez dublowania).
- Bez internetu nie działają: rabat, anulowanie, edycja i usuwanie rachunków (komunikat).

## Aplikacja V4.5 – 23.10.2026 (wymaga sql/supabase_v4_5.sql)
- Historia rachunków: administrator ma przy każdym rachunku „Usuń” (obok „Anuluj”). Przed usunięciem okno z ostrzeżeniem: kwota zniknie z utargu dnia/miesiąca/roku, wcześniejsze podsumowania (np. raport z kasy fiskalnej) mogą się nie zgadzać, nie da się cofnąć; trzeba zaznaczyć „Rozumiem” i kliknąć „Usuń na zawsze”. Usunięcie zapisuje się w „System i logi” (kto, rachunek, kwota). Baza pozwala na to tylko administratorowi (funkcja pos_delete_order).

## Aplikacja V4.4.1 – 23.10.2026 (wymaga sql/supabase_v4_4.sql)
- Rachunek: bez „Przygotowanie”/„Gotowe”; „Płatność” na całą szerokość, pod nią „％ Rabat” obok „Anuluj rachunek”.
- Okno rabatu: samo pole „Rabat w %” i podgląd „Do zapłaty”; 0 lub puste = bez rabatu.
- Poprawka: usuwanie produktu z Menu POS, który był na zamkniętym rachunku (baza blokowała odpięcie produktu od starej pozycji). Stare rachunki zachowują nazwę, ilość i cenę.

## Aplikacja V4.4 – 23.10.2026 (wymaga sql/supabase_v4_3.sql)
- Rabat procentowy na rachunku: przycisk „％ Dodaj rabat” (kierownik/admin) – szybkie 5–100% lub dowolna wartość, podgląd kwoty. Rachunek pokazuje sumę, rabat i „Razem po rabacie”; płatność i utarg są po rabacie; na liście rachunków znaczek „−15%”, w utargu dnia dopisek „rabat 15%”. Baza pilnuje: rabat tylko kierownik/admin i tylko na otwartym rachunku.
- Sprawdzenie menu: baza ma 182 produkty, strona 180 – nadmiarowe testowe „Piwo corona” i „Vódka 40 ml”; reszta (nazwy, ceny, VAT, kategorie) zgodna 1:1.

## Aplikacja V4.3.1 – 23.10.2026
- Start pracownika bez przycisku „Dyspozycyjność” (zgłasza się ją w Grafiku → Dyspozycyjność).

## Aplikacja V4.3 – 23.10.2026 (szybki POS: sql/supabase_v4_2.sql)
- Dyspozycyjność: „Dostępny w godzinach”, „Niedostępny w godzinach” (np. bez 12:00–16:00), „Niedostępny cały dzień”. Kierownik widzi „✗ niedostępny 12:00–16:00” na pomarańczowo; przy wyborze do zmiany nie podpowiadają się te godziny.
- Grafik i Rezerwacje: nawigacja „‹ 19–25 paź 2026 ›” z opisem (ten / następny tydzień) i przyciskiem „↺ Dziś”, gdy oglądasz inny okres; Tydzień/Miesiąc pod spodem.
- Utarg: jasne opisy („Sprzedaż w poszczególnych dniach – kliknij dzień…”), dzień z dowolnej daty (starsze płatności dociągane z bazy), podsumowanie nie przelicza się przy każdym kliknięciu.
- POS: dodawanie, +/−, usuwanie pozycji widać od razu, zapis w tle w kolejce (SQL v4.2: jedno atomowe zapytanie; bez SQL działa po staremu). Zmiany POS z innych urządzeń odświeżają tylko POS zamiast całej aplikacji i nie przerywają klikania. Płatność czeka na zapis wszystkich kliknięć. Nowy rachunek otwiera się natychmiast. Otwarty rachunek podświetla POS w menu.

## Aplikacja V4.2 – 23.10.2026
- Start pracownika: powitanie i „Dyspozycyjność” w jednej linii, „Najbliższa zmiana” i „Godziny w miesiącu” jako dwa małe kafelki obok siebie, odstępy między komunikatami.
- Rezerwacje i Grafik: tytuł z przyciskiem w jednej linii, ‹ Dziś › i Tydzień/Miesiąc w jednym pasku, odstępy między kartami rezerwacji.
- Daty zmian w formacie „Pt 23.10 • 12:00–20:00”.
- Utarg: podsumowanie za miesiąc, rok lub wybrany okres (suma, płatności, średnio dziennie, karta/gotówka/BLIK/przelew, wykres dni lub miesięcy – kliknięcie dnia otwiera jego szczegóły), bez anulowanych rachunków.

## Aplikacja V4.1.1 – 23.10.2026
- Logowanie: przycisk „Zaloguj” / „Utwórz konto” / „Wyślij link” na całą szerokość z odstępem od pola hasła (nie nachodzi na nie na komputerze).

## Aplikacja V4.1 + Strona v1.7.1 – 23.10.2026 (kadrowanie wymaga sql/supabase_v4_1.sql)
- Logowanie: „Nie pamiętasz hasła?” – link do ustawienia nowego hasła na e-mail; komunikaty błędów logowania po polsku.
- Menu POS: przycisk „Usuń” przy produkcie (stare rachunki zachowują nazwę i cenę).
- Aktualności: kadrowanie zdjęcia – przeciągnij zdjęcie w podglądzie, strona pokazuje wybrany fragment.

## Aplikacja V4.0 + Strona v1.7 – 23.10.2026 (wymaga sql/supabase_v4_0.sql)
- Ustawienia → Przegląd → „Moduły aplikacji”: admin włącza/wyłącza POS, Grafik, Rezerwacje, Listę zakupów. Wyłączony moduł znika z menu i pulpitu kierowników i pracowników (admin widzi go z oznaczeniem „wył.”), dane zostają w bazie. Zmiana działa od razu u wszystkich zalogowanych.
- „Strona www → Rezerwacje ze strony”: po wyłączeniu przycisk „Rezerwacja” na stronie pokazuje „rezerwacje tylko telefonicznie” z numerem. Baza dodatkowo odrzuca prośby wysłane ze strony otwartej przed wyłączeniem. Wyłączenie modułu Rezerwacje też przełącza stronę na telefon.

## Strona v1.6 + Aplikacja V3.9.1 – 22.10.2026
- Na życzenie klientki: sekcja „Na bieżąco” pokazuje tylko ikonki i nazwy Instagram / TikTok / Facebook z przyciskiem „Obserwuj” – bez podglądu postów.
- Aplikacja: usunięta sekcja „Posty z social mediów” w Aktualnościach (tabela site_social_posts zostaje w bazie, nieużywana).

## Strona v1.5.3 – 22.10.2026
- Kolumny Instagram / TikTok / Facebook mają równą wysokość, stopki „Odśwież podgląd / Otwórz profil” w jednej linii.
- Facebook: nagłówek strony (zdjęcie, obserwujący) + karta „Zobacz posty na Facebooku” zamiast osi czasu, której Facebook nie wyświetla poza facebook.com dla tej strony.

## Strona v1.5.2 – 22.10.2026
- Pasek „Jak to działa?” w sekcji imprez przebudowany: numerowane kroki w równych kolumnach, telefon jako przycisk „Zadzwoń” (komputer, tablet i telefon).

## Strona v1.5.1 – 22.10.2026
- Pola podglądu Instagrama, TikToka i Facebooka dopasowują się do wysokości postów (bez pustego białego miejsca i podwójnej ramki).

## Strona v1.5 – 22.10.2026
- „Na bieżąco”: przywrócony **automatyczny** podgląd profili Instagram, TikTok i Facebook (oficjalne osadzenia, wczytywane przy przewinięciu do sekcji). Pod każdym przycisk „↻ Odśwież podgląd” (gdy serwis chwilowo nie odda postów) i „Otwórz profil”.
- Ręcznie dodawane posty z aplikacji zostają jako karuzela „Wybrane posty” (pokazuje się tylko, gdy są jakieś posty).

## Strona v1.4.1 – 22.10.2026
- Rezerwacja **stolika** tylko w godzinach otwarcia (ostatnia 1 h przed zamknięciem, z uwzględnieniem nocy po północy w pt–sb); sala i cały lokal – bez ograniczeń.
- Po wysłaniu rezerwacji nagłówek okna „Prośba o rezerwację wysłana” jest wyśrodkowany.

## Strona v1.4 + aplikacja V3.9 – 22.10.2026 (+ `sql/supabase_v3_9.sql`)
- „Na bieżąco”: karty profili Instagram / TikTok / Facebook + karuzela **Najnowsze posty**. Posty dodaje kierownik w aplikacji: Aktualności (strona) → **Posty z social mediów** → wklej link do posta/filmiku. Strona pokazuje 9 najnowszych przez oficjalne osadzenie pojedynczych postów (bez limitów, w przeciwieństwie do automatycznego podglądu profilu).
- Usunięty podgląd osi czasu Facebooka (pokazywał tylko nagłówek strony bez postów).
- Menu strony: zakładka **Rezerwacja** otwiera okno rezerwacji (na komputerze jest przycisk w nagłówku).
- Po wysłaniu rezerwacji okno zamienia się w potwierdzenie z podsumowaniem (wcześniej formularz zostawał widoczny).

## Strona v1.3 – 22.10.2026
- Sekcja „Na bieżąco”: najnowsze posty z **Facebooka** (oficjalna wtyczka strony, ładowana przy przewinięciu).
- Instagram i TikTok jako karty z przyciskiem „Obserwuj”; filmiki z TikToka wczytują się dopiero po kliknięciu „Pokaż filmiki tutaj” (TikTok blokował automatyczne wczytywanie – „ratelimit triggered”, a podgląd profilu Instagrama był pusty).

## Aplikacja V3.8 – 21.10.2026 (+ `sql/supabase_v3_8.sql`)
- Rachunków opłaconych nie da się już usunąć: zamiast „Usuń” jest „Anuluj” z obowiązkowym powodem – opłacony rachunek anuluje tylko administrator, otwarty – kierownik. Anulowany rachunek zostaje w historii (filtr Wszystkie / Opłacone / Anulowane) i nie liczy się do utargu.
- Baza pilnuje tego sama: płatności są nieusuwalne, pozycji zamkniętego rachunku nie da się zmienić, płatność zatwierdza tylko kierownik/admin, anulowanego rachunku nie da się przywrócić.
- Funkcja powiadomień `notify-booking` jest wdrożona w Supabase (21.10); do działania brakuje sekretów VAPID – patrz `POWIADOMIENIA.md`.

## Aplikacja V3.7 – 21.10.2026 (+ `sql/supabase_v3_7.sql`)
- Rezerwacje: nakładanie blokuje już tylko rezerwację **całej sali** (nowa opcja w formularzu dla kierownika). Wcześniej dwa stoliki w tej samej sali o tej samej porze kończyły się błędem.
- Nowe konta czekają na zatwierdzenie przez admina (Ustawienia → Konta i role → „✓ Zatwierdź”); do tego czasu nie widzą żadnych danych. Rejestracja łączy się z istniejącym pracownikiem o tym samym e-mailu lub imieniu i nazwisku.
- Zabezpieczenia bazy: dane (pracownicy, rezerwacje, POS, grafik, zakupy, menu) tylko dla zatwierdzonego zespołu; dyspozycyjność – własna lub kierownik; pracownik nie zatwierdzi sam swojej rezerwacji; zablokowana stara funkcja płatności i wywoływanie funkcji bez logowania.
- Odświeżanie na żywo dla wszystkich tabel aplikacji (wcześniej nie działało m.in. dla rezerwacji i POS).
- Rezerwacje ze strony do 120 osób.

## Aplikacja V3.6.1 – 19.10.2026
- Okno zmiany w grafiku: „Usuń zmianę” i „Zapisz” w jednej linii (także na telefonie).

## Aplikacja V3.6 – 19.10.2026
- Powiadomienia push o nowych rezerwacjach (także gdy aplikacja jest zamknięta) dla kierowników i administratorów: menu konta → 🔔 Powiadomienia. Stuknięcie powiadomienia otwiera ten dzień w Rezerwacjach. Konfiguracja: `POWIADOMIENIA.md`.
- Aplikację można zainstalować na telefonie (ikona Cafe Strych na ekranie głównym, pełny ekran) – manifest, service worker, ikony z logo.
- Wyłączone powiększanie (szczypanie, podwójne stuknięcie, powiększanie przy wpisywaniu).
- Pola daty i godziny nie wychodzą poza okna; „Od”/„Do” i „Data”/„Godzina” w jednej linii, niższe pola.

## Strona v1.2.1 – 19.10.2026
- Formularz rezerwacji: liczbę osób wpisuje się ręcznie (1–120, powyżej – prośba o telefon); pola daty i godziny nie wychodzą już poza okno na iPhonie.
- Nowa stopka: równe kolumny (logo i social media, nawigacja, kontakt, godziny otwarcia), na telefonie wyśrodkowana; „Projekt i wykonanie DWSystem” z linkiem do dwsystem.eu.

## Strona v1.2 – 19.10.2026
- Nowa sekcja „Na bieżąco”: najnowsze posty z Instagrama i TikToka (@cafe_strych) przez oficjalne osadzenia obu serwisów – aktualizują się same. Gdy przeglądarka blokuje treści zewnętrzne, pokazuje się karta z linkiem do profilu.
- Usunięte zdjęcia sprzed remontu 2024 (kominek z zieloną kanapą, bar z gitarami, widok z antresoli, sufit z wentylatorem, kącik przy piecu) – z pokazu na górze, sekcji muzyki i galerii. Galeria sama dopasowuje układ do liczby zdjęć.

## Strona v1.1 – 19.10.2026 (poprawki od klientki)
- Godziny otwarcia od 12:00.
- Nowa sekcja „Imprezy i spotkania”: rezerwacja stolika, sali lub całego lokalu; formularz ma rodzaj rezerwacji, a zapytania trafiają do aplikacji jako rezerwacje oczekujące z dopiskiem REZERWACJA SALI / CAŁEGO LOKALU.
- Historia: 2024 – remont generalny.
- Pasek z napisami pod zdjęciem jest prosty (bez przechylenia).
- Instagram (@cafe_strych) i TikTok (@cafe_strych) obok Facebooka – w kontakcie i w stopce.
- `sql/supabase_v3_4.sql`: rezerwacja ze strony do 120 osób (wcześniej 40).

## V3.5.2 – 16.10.2026
- Naprawa: wysyłanie zgłoszenia błędu kończyło się „null value in column "details" of relation "bug_reports" violates not-null constraint” – starsza tabela miała wymaganą kolumnę `details`. Aplikacja wypełnia ją teraz automatycznie, a `sql/supabase_v3_5_1.sql` zdejmuje wymóg NOT NULL i stare ograniczenie statusu z `bug_reports`.
- Stare statusy zgłoszeń („closed”, „fixed”) są traktowane jak naprawione.

## V3.5.1 – 16.10.2026
- Naprawa: potwierdzanie przeczytania wiadomości kończyło się błędem „Could not find the table 'public.message_reads'” – w bazie brakowało tabeli. Nowy skrypt `sql/supabase_v3_5_1.sql` tworzy wszystkie brakujące tabele i kolumny, których używa aplikacja.
- Ustawienia → System i logi: „Stan bazy danych” sprawdza wszystkie 21 tabel; w Przeglądzie pojawia się ostrzeżenie, gdy czegoś brakuje.
- Zamiast technicznego błędu aplikacja mówi, której tabeli brakuje i jaki skrypt uruchomić.

## V3.5 – 16.10.2026
- Rezerwacje: naprawione dodawanie (brakujące kolumny w bazie + odporny zapis), klik w dzień otwiera okno z listą rezerwacji, z niego edycja i „+ Rezerwacja na ten dzień”, podpowiedzi stolików dla wybranej sali, status i czas trwania.
- Grafik: klik w dzień → okno dnia z listą zmian, szybkim dodawaniem pracownika i godzin oraz dyspozycyjnością zespołu na ten dzień.
- Dyspozycyjność przeniesiona do Grafiku (zakładka „Dyspozycyjność”); na Starcie pracownika został skrót.
- POS: −/+ przy każdej pozycji (usuwanie po jednej sztuce), 🗑 usuwa całą pozycję (kierownik), na telefonie produkty na górze, rachunek jako pasek na dole, skróty kategorii, szybsze dodawanie.
- Ustawienia admina przebudowane: stałe menu z zakładkami, wszystkie sekcje otwierają się w środku, przycisk „Zamknij”.
- Lokal: sale, stoliki i miejsca rezerwacji w jednym widoku, usuwanie, sala może automatycznie przyjmować rezerwacje.
- Zgłoszenia błędów: „🐞 Zgłoś błąd” w menu konta dla każdego (opis + zdjęcie); admin widzi kto, kiedy, z jakiego ekranu i urządzenia, oznacza jako naprawione, pobiera TXT.
