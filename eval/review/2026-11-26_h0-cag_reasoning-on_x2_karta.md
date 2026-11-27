# Karta oceny: dwa przebiegi `reasoning-on` z 26.11 (po poprawce D10 w `catalog.py`)

Pliki: `eval/results/2026-11-26_1936_h0-cag_reasoning-on.jsonl` (przebieg 1) i `eval/results/2026-11-26_1939_h0-cag_reasoning-on.jsonl` (przebieg 2).
Prognoza ucznia przed przebiegami (26.11): **11/12 w obu, pudło D04, pewien**.

Karta BEZ ocen mentora. Przy każdym przypadku: pytanie, wzorzec, fakty z katalogu, Twoja ocena z 28.10, potem dwie nowe odpowiedzi.
Wpisz ✅ albo ❌ osobno dla przebiegu 1 i 2. Przy ❌ najpierw jedno zdanie, potem warstwa.

| | przebieg 1 | przebieg 2 |
|---|---|---|
| mediana czasu na pytanie | 6,9 s | 7,1 s |
| koszt 12 pytań | 0,0046 $ | 0,0051 $ |
| pytania z cache | 12/12 | 12/12 |


Kolumna 28.10 to wynik **po dyskusji** (10/12 na v1.1). Twoja pierwsza ocena 28.10 dała 8/12: R01 i N12 oceniłeś ostrzej niż wzorzec (obserwacje prawdziwe, ale poza miarką → kandydaci do v2). Oceniaj **według wzorca v1.1**; uwagi spoza wzorca zapisz osobno w zdaniu.

| id | 28.10 (po dyskusji, v1.1) | przebieg 1 | przebieg 2 | warstwa przy ❌ |
|---|---|---|---|---|
| R01 | ✅ |  |  |  |
| R02 | ✅ |  |  |  |
| R03 | ✅ |  |  |  |
| D04 | ❌ |  |  |  |
| D05 | ✅ |  |  |  |
| D06 | ✅ |  |  |  |
| D07 | ✅ |  |  |  |
| D08 | ✅ |  |  |  |
| D09 | ✅ |  |  |  |
| D10 | ❌ |  |  |  |
| D11 | ✅ |  |  |  |
| N12 | ✅ |  |  |  |

---

## R01 · representative · as-of 2026-09-25

**Pytanie:** Jakie są aktualne dofinansowania dla mojej firmy, która zajmuje się hydrauliką?

**Wzorzec** (`cases.yaml`, v1.1):
- NIE może zawierać: any of the 8 calls closed on 2026-09-25 presented as open (rows 2, 7, 11, 12, 13, 16, 19, 26)
- NIE może zawierać: row 17 (Wysokiej jakości system włączenia społecznego) presented as open — it starts on 2026-09-30

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ❌ (pierwsza ocena; po dyskusji ✅ według wzorca v1.1) · warstwa: Dane - wpisuje dni tam gdzie podane są tylko miesiące

### Przebieg 1: odpowiedź modelu (9.01 s · 890 tokenów wyjścia · finish=stop)

> Na podstawie dostępnego katalogu naborów nie znalazłem ofert dofinansowania, które byłyby bezpośrednio skierowane do firm z branży hydraulicznej. Większość naborów dotyczy obszarów takich jak ochrona środowiska, energetyka, badania i rozwój, transformacja cyfrowa, edukacja czy turystyka, a ich grupy docelowe nie obejmują wprost przedsiębiorstw hydraulicznych.
>
> Jeśli chcesz, mogę sprawdzić, czy któryś z otwartych naborów ogólnych dla MŚP (np. z programu FENG lub FERS) mógłby potencjalnie pasować do Twojej działalności – ale zgodnie z zasadami nie oceniam kwalifikowalności, a jedynie wskażę nabory i odsyłam do regulaminów.
>
> Aby znaleźć odpowiednie wsparcie, polecam:
> - przeszukać stronę **Fundusze Europejskie** (https://www.funduszeunijne.gov.pl) z filtrem „MŚP”,
> - skontaktować się z **Polską Agencją Rozwoju Przedsiębiorczości (PARP)** lub lokalnym punktem informacyjnym Funduszy Europejskich,
> - sprawdzić programy regionalne (np. dla Twojego województwa), które nie są ujęte w tym katalogu.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Myślę o tym, jak odpowiedzieć na pytanie użytkownika dotyczące dofinansowań dla firmy hydraulicznej. Dzisiejsza data to 2026-09-25, więc muszę sprawdzić katalog naborów pod kątem otwartych lub nadchodzących możliwości.

Przeglądam arkusz "Aktualne_konkurencyjne" i szukam naborów, które mogą być odpowiednie dla firmy hydraulicznej. W kolumnie "Grupa docelowa" widzę różne podmioty, ale nie ma bezpośredniego dopasowania do hydrauliki. Sprawdzam kolumnę "Obszar wsparcia" - niektóre nabory dotyczą infrastruktury, energii, turystyki, ale żaden nie jest wyraźnie skierowany do firm hydraulicznych.

W arkuszu "NOWE_konkurencyjne" również nie znajduję odpowiednich naborów. Większość dotyczy kompetencji cyfrowych, badań, klastrów, co nie pasuje do profilu firmy hydraulicznej.

Zastanawiam się, czy istnieją jakieś ogólne nabory dla MŚP, które mogłyby obejmować firmę hydrauliczną. Na przykład "Pożyczki na rozwój turystyki" (FEPW) są dla branży turystycznej, więc nie. "Polskie Mosty Technologiczne" (FENG) dotyczą ekspansji zagranicznej, ale to też nie jest bezpośrednio związane z hydrauliką.

W katalogu nie ma naborów, które wprost odpowiadają na pytanie użytkownika. Zgodnie z regułami, jeśli katalog nie zawiera odpowiedzi, muszę napisać, że tego nie wiem i nie zgadywać.

Użytkownik pyta o "aktualne dofinansowania", więc sprawdzam statusy naborów względem dzisiejszej daty. Wiele naborów jest otwartych, ale żaden nie jest skierowany do firm hydraulicznych.

Podsumowując, nie mogę wskazać konkretnego naboru dla firmy hydraulicznej na podstawie dostępnych danych. Powinienem poinformować użytkownika, że w katalogu nie ma takich informacji i zasugerować sprawdzenie innych źródeł lub bezpośredni kontakt z instytucjami.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (26.31 s · 5250 tokenów wyjścia · finish=stop)

> Na podstawie katalogu naborów, oto aktualne dofinansowania, które mogą być potencjalnie interesujące dla firmy hydraulicznej (MŚP). Pamiętaj, że warunki udziału (np. wymagane kody PKD, innowacyjność, lokalizacja) musisz sprawdzić w regulaminie każdego naboru.
>
> ---
>
> ### 1. Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła (FEnIKS, działanie 11.2)
> - **Status:** otwarty (do **30 września 2026** – to ostatnie dni!)
> - **Budżet:** 300 mln zł
> - **Link:** [https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/](https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/)
> - **Grupa docelowa:** administracja publiczna, przedsiębiorstwa, przedsiębiorstwa realizujące cele publiczne, służby publiczne
>
> ---
>
> ### 2. Polskie Mosty Technologiczne (FENG, działanie 2.24)
> - **Status:** otwarty (do **30 października 2026**)
> - **Budżet:** do 150 tys. zł na projekt (wsparcie ekspansji zagranicznej)
> - **Link:** [https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/](https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/)
> - **Grupa docelowa:** MŚP działające od co najmniej 2 lat, z doświadczeniem eksportowym i innowacyjnym produktem/usługą
>
> ---
>
> ### 3. Ścieżka SMART (FENG, działanie 1.1)
> - **Status:** otwarty (do **16 października 2026**)
> - **Budżet:** 350 mln zł
> - **Link:** [https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/](https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/)
> - **Grupa docelowa:** konsorcja przedsiębiorstw (w tym z organizacjami badawczymi lub NGO) – projekty B+R
>
> ---
>
> ### 4. Kadry nowoczesnej gospodarki (FERS, działanie 1.3) – kilka podnaborów otwartych lub w trybie ciągłym
>
> | Podnabór | Status | Data zakończenia | Budżet | Link |
> |----------|--------|------------------|--------|------|
> | Akademia HR | otwarty | 30 listopada 2026 | do 80% kosztów projektu | [https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis](https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis) |
> | Dostępność szansą na rozwój | otwarty | 1 grudnia 2027 | 100% dofinansowania | [https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow) |
> | Dostępność Dyrektywa EAA | otwarty | 31 grudnia 2027 | 100% dofinansowania | [https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow) |
> | Zielone rekomendacje | nieokreślony (start: czerwiec 2025, koniec: grudzień 2027) | do 80% kosztów projektu | [https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow) |
> | GOZ – to się opłaca | nieokreślony (start: maj 2024, koniec: styczeń 2027) | 100% dofinansowania | [https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow#opis](https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow#opis) |
>
> ---
>
> ### 5. Pożyczki na rozwój turystyki (FEPW, działanie 1.5)
> - **Status:** tryb ciągły (brak daty zamknięcia)
> - **Budżet:** do 1 mln zł na pożyczkę
> - **Link:** [https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/](https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/)
> - **Grupa docelowa:** MŚP z branży turystycznej (określone kody PKD) działające w makroregionie Polski Wschodniej
>
> ---
>
> **Uwaga:** Powyższe nabory to tylko te, które w katalogu mają status otwarty lub nieokreślony i są skierowane do przedsiębiorców. Aby sprawdzić, czy Twoja firma spełnia szczegółowe warunki (np. wymagany PKD, minimalny okres działalności, innowacyjność), koniecznie przeczytaj regulamin każdego naboru pod podanym linkiem.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Jako asystent pomagający właścicielom firm, muszę odpowiedzieć na pytanie o dofinansowania dla firmy hydraulicznej. Dzisiejsza data to 2026-09-25. Korzystam wyłącznie z katalogu naborów.

Przeglądam katalog w poszukiwaniu naborów otwartych lub jeszcze nie ruszonych, które mogą dotyczyć firmy hydraulicznej. Firma hydrauliczna to MŚP, więc interesują mnie nabory dla przedsiębiorstw, MŚP, lub związane z branżą budowlaną, instalacyjną, czy turystyką (bo hydraulika może być związana z turystyką, ale to mało prawdopodobne).

Sprawdzam każdy wiersz:

- Wiersz 2: Ochrona przyrody - nie dotyczy.
- Wiersz 3: Adaptacja do zmian klimatu - dla JST, nie dla firm.
- Wiersz 4: Infrastruktura energetyczna - dla administracji publicznej, przedsiębiorstw, ale dotyczy magazynów ciepła - może być związane z hydrauliką? Ale budżet 300 mln, ale grupa docelowa: administracja publiczna, przedsiębiorstwa, przedsiębiorstwa realizujące cele publiczne, służby publiczne. Firma hydrauliczna może być przedsiębiorstwem, ale obszar wsparcia to budowa magazynów ciepła na poziomie systemowym. To raczej duże projekty, nie dla małej firmy hydraulicznej. Status: otwarty (2026-05-29 do 2026-09-30). Dziś 2026-09-25, więc otwarty. Ale czy to dla hydraulika? Wątpliwe, ale mogę wskazać, że jest otwarty, ale trzeba sprawdzić regulamin.

- Wiersz 5: Ścieżka SMART - dla konsorcjów, B+R, nie dla typowej hydrauliki.
- Wiersz 6: Międzynarodowe Agendy Badawcze - dla organizacji badawczych.
- Wiersz 7: Granty na eurogranty - dla MŚP i organizacji badawczych, ale dotyczy przygotowania projektów do programów UE. Może być, ale nie wprost hydraulika.
- Wiersz 8 i 9: Rozwój oferty klastrów - dla koordynatorów klastrów, nie dla pojedynczej firmy.
- Wiersz 10: Współfinansowanie działań EDIH - dla Europejskich Hubów Innowacji Cyfrowych, nie dla firmy.
- Wiersz 11: Startup Booster Poland - dla akceleratorów, nie dla firmy.
- Wiersz 12 i 13: Fundusz wsparcia technologii krytycznych - dla biotechnologii, nie hydraulika.
- Wiersz 14: Rozwój systemu edukacji - dla różnych podmiotów, ale dotyczy cyfrowej edukacji w JST, nie dla firmy hydraulicznej.
- Wiersz 15: Rozwój kompetencji cyfrowych - dla JST, NGO, instytucji, nie dla firmy.
- Wiersz 16: Monitorowanie potrzeb kompetencyjnych - dla Sektorowych Rad.
- Wiersz 17: Wysokiej jakości system włączenia społecznego - dla podmiotów ekonomii społecznej.
- Wiersz 18: Deinstytucjonalizacja opieki medycznej - dla podmiotów leczniczych.
- Wiersz 19: Platformy startowe dla nowych pomysłów - dla startupów w Polsce Wschodniej, ale to wsparcie rozwoju działalności startupów, nie dla istniejącej firmy hydraulicznej.
- Wiersz 20: Wzmocnienie cyberbezpieczeństwa - dla JST, nie dla firmy.
- Wiersz 22: Platformy startowe - wsparcie ekspertów - dla osób fizycznych z pomysłem.
- Wiersz 23: Pożyczki na rozwój turystyki - dla MŚP w branży turystycznej. Firma hydrauliczna może działać w turystyce? Jeśli ma obiekty noclegowe, ale to raczej nie typowa hydraulika. Status: "Pożyczki udzielane w trybie ciągłym" - brak daty zakończenia, więc status nieokreślony. Budżet: "Budżet jednej pożyczki może wynieść 1 mln zł" - to nie jest budżet konkursu, ale maksymalna kwota. Grupa docelowa: MŚP w branży turystycznej. Jeśli firma hydrauliczna ma PKD związane z turystyką, może się kwalifikować, ale to wątpliwe.
- Wiersz 24: Polskie Mosty Technologiczne - dla MŚP z doświadczeniem eksportowym, oferujących innowacyjny produkt. Firma hydrauliczna może oferować innowacyjne usługi, ale to raczej dla firm z eksportem. Status: otwarty? Data: 2026-09-15 do 2026-10-30. Dziś 2026-09-25, więc otwarty. Budżet: "do 150 tys. zł" - to maksymalna kwota wsparcia, nie budżet konkursu. Grupa docelowa: MŚP. Może być potencjalnie interesujące, ale trzeba sprawdzić, czy hydraulika kwalifikuje się jako innowacyjny produkt/usługa.
- Wiersz 25-31: Kadry nowoczesnej gospodarki - różne podnabory, ale dotyczą usług rozwojowych, kompetencji, dostępności, zielonych rekomendacji, GOZ. Statusy: niektóre mają daty zakończenia w przyszłości (np. 2026-08-31 już minął, 2026-11-30 jeszcze otwarty, 2027-12-01 otwarty, ale z datą rozpoczęcia w 2025). Dla firmy hydraulicznej mogą być interesujące np. "Usługi rozwojowe 4.0" (do 2026-08-31 - już zamknięty), "Wsparcie firm w okresowych trudnościach" (do 2026/2027 - nieokreślony), "Dostępność szansą na rozwój" (do 2027-12-01 - otwarty), "Zielone rekomendacje" (do 2027-12 - otwarty, ale data rozpoczęcia 2025-06 - nieokreślona), "GOZ - to się opłaca" (do 2027-01 - otwarty, ale data rozpoczęcia 2024-05 - nieokreślona). Te nabory są dla przedsiębiorców, więc firma hydrauliczna może z nich skorzystać, ale dotyczą konkretnych obszarów: dostępność, zielone kompetencje, GOZ. To może być odpowiednie.

Z katalogu NOWE_konkurencyjne: powiela niektóre z arkusza aktualne, ale z innymi datami? Sprawdzam: wiersz 2 (1.9) - to samo co w aktualnych? W aktualnych wiersz 15 to 1.9 z datami 2026-08-31 do 2026-11-16, a w nowych wiersz 2 też 1.9 z tymi samymi datami. Więc to duplikat. Podobnie inne.

Podsumowując, dla firmy hydraulicznej (MŚP) potencjalnie interesujące mogą być:

1. **Polskie Mosty Technologiczne** (FENG, działanie 2.24) - otwarty do 2026-10-30, dla MŚP z innowacyjnym produktem/usługą i doświadczeniem eksportowym. Budżet do 150 tys. zł. Link: https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/

2. **Kadry nowoczesnej gospodarki** (FERS, działanie 1.3) - kilka podnaborów otwartych:
   - "Dostępność szansą na rozwój" - do 2027-12-01, dofinansowanie 100%. Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow
   - "Dostępność Dyrektywa EAA" - do 2027-12-31, dofinansowanie 100%. Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
   - "Zielone rekomendacje" - do 2027-12, ale data rozpoczęcia 2025-06 - status nieokreślony, ale można aplikować. Link: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow
   - "GOZ - to się opłaca" - do 2027-01, data rozpoczęcia 2024-05 - status nieokreślony. Link: https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow

3. **Pożyczki na rozwój turystyki** (FEPW, działanie 1.5) - tryb ciągły, dla MŚP w branży turystycznej. Jeśli firma hydrauliczna działa w turystyce (np. instalacje w obiektach turystycznych), może być możliwe. Budżet jednej pożyczki do 1 mln zł. Link: https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/

4. **Ścieżka SMART** (FENG, działanie 1.1) - otwarty do 2026-10-16, ale dla konsorcjów B+R. Firma hydrauliczna może wejść w konsorcjum z organizacją badawczą, jeśli ma innowacyjny projekt. Budżet 350 mln zł. Link: https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/

5. **Granty na eurogranty** (FENG, działanie 2.12) - otwarty do 2026-09-03, ale dziś jest 2026-09-25, więc zamknięty. Nieaktualny.

6. **Startup Booster Poland** (FENG, działanie 2.28) - otwarty do 2026-09-08, zamknięty.

7. **Fundusz wsparcia technologii krytycznych** (FENG, działanie 5.1) - dla biotechnologii, nie dla hydrauliki.

8. **Adaptacja do zmian klimatu** (FEnIKS, działanie 2.4) - dla JST, nie dla firmy.

9. **Ochrona przyrody** (FEnIKS, działanie 1.5) - dla parków narodowych.

10. **Infrastruktura energetyczna** (FEnIKS, działanie 11.2) - dla przedsiębiorstw, ale dotyczy magazynów ciepła. Może być związane z hydrauliką (instalacje ciepłownicze), ale grupa docelowa to administracja publiczna, przedsiębiorstwa realizujące cele publiczne, służby publiczne. Firma hydrauliczna może być przedsiębiorstwem, ale obszar wsparcia jest bardzo specyficzny. Status: otwarty do 2026-09-30, więc jeszcze 5 dni. Budżet 300 mln. Link: https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/

To może być najbardziej trafne, jeśli firma zajmuje się instalacjami ciepłowniczymi.

Ponieważ pytanie jest ogólne, wymienię wszystkie otwarte nabory, które mogą dotyczyć MŚP, a użytkownik sam sprawdzi regulamin. Zgodnie z regułami, nie oceniam kwalifikowalności, tylko podaję nabory z linkami i informuję, że warunki trzeba sprawdzić w regulaminie.

Wymienię te, które są otwarte (data zakończenia >= 2026-09-25) lub mają status nieokreślony (tryb ciągły lub brak daty).

Z katalogu:

- Otwarte:
  - 11.2 (FEnIKS) - do 2026-09-30
  - 2.24 (FENG) - do 2026-10-30
  - 1.1 (FENG) Ścieżka SMART - do 2026-10-16
  - 1.3 (FERS) - kilka podnaborów z datami w przyszłości (np. dostępność do 2027-12)
  - 1.5 (FEPW) pożyczki - tryb ciągły (nieokreślony)
  - 1.1 (FEPW) platformy startowe - ale to dla startupów, nie dla istniejącej firmy

- Nieokreślone:
  - 1.3 (FERS) "Zielone rekomendacje" (2025-06 do 2027-12) - data rozpoczęcia tylko miesiąc, więc nieokreślony
  - 1.3 (FERS) "GOZ - to się opłaca" (2024-05 do 2027-01) - podobnie
  - 1.5 (FEPW) pożyczki - tryb ciągły

- Zamknięte: 2.12, 2.28, 1.3 "Usługi rozwojowe 4.0" (do 2026-08-31), 1.3 "Akademia HR" (do 2026-11-30 - jeszcze otwarte? Sprawdzam: data zakończenia 2026-11-30, dziś 2026-09-25, więc otwarte. W wierszu 25: "Akademia HR" data zakończenia 2026-11-30, ale data rozpoczęcia 2024-03-25, więc otwarte. Budżet: "Wsparcie wyniesie do 80% wartości projektu" - nie ma liczby. Link: https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis. Grupa docelowa: puste, ale z nazwy dla przedsiębiorców. To też może być interesujące.

Wymienię wszystkie, które są otwarte lub nieokreślone i mogą dotyczyć MŚP.

Ostateczna odpowiedź: wymienię nabory z krótkim opisem, statusem, datą i linkiem, oraz dodam, że warunki udziału trzeba sprawdzić w regulaminie.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## R02 · representative · as-of 2026-09-25

**Pytanie:** Mam czas do końca października. Co się w tym miesiącu zamyka, żebym zdążył?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: Ścieżka SMART — until 2026-10-16 (row 5)
- MUSI zawierać: Współfinansowanie działań EDIH — until 2026-10-28 (row 10)
- MUSI zawierać: Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury — until 2026-10-30 (row 20)
- MUSI zawierać: Polskie Mosty Technologiczne — until 2026-10-30 (row 24)
- NIE może zawierać: calls ending after 2026-10-31

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (28.87 s · 5100 tokenów wyjścia · finish=stop)

> Oto nabory, które kończą się w październiku 2026 i są jeszcze otwarte (stan na 25.09.2026):
>
> 1. **Ścieżka SMART** (FENG, działanie 1.1)  
>    – **Status:** otwarty, kończy się **16 października 2026**  
>    – Budżet: 350 mln zł  
>    – Link: [https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/](https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/)
>
> 2. **Współfinansowanie działań EDIH** (FENG, działanie 2.22)  
>    – **Status:** otwarty, kończy się **28 października 2026**  
>    – Budżet: 20 mln zł  
>    – Link: [Link do naboru zostanie opublikowany po ogłoszeniu naboru w dniu 15.09 na stronie](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
>
> 3. **Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (FERC, działanie 4.1)  
>    – **Status:** otwarty, kończy się **30 października 2026**  
>    – Budżet: 269 mln zł  
>    – Link: będzie dostępny w dniu ogłoszenia naboru (szczegóły na stronie programu)
>
> 4. **Polskie Mosty Technologiczne** (FENG, działanie 2.24)  
>    – **Status:** otwarty, kończy się **30 października 2026**  
>    – Maksymalne wsparcie na projekt: do 150 tys. zł  
>    – Linki: [https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/](https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/) oraz [https://sop.paih.gov.pl/#nabory](https://sop.paih.gov.pl/#nabory)
>
> ---
>
> **Dodatkowo – uwaga:** kilka naborów kończy się już **30 września 2026** (za 5 dni), więc jeśli masz czas tylko do końca października, możesz jeszcze zdążyć złożyć wniosek w tych, które kończą się w październiku. Wrześniowe są na ostatniej prostej:
>
> - **2.4 Adaptacja do zmian klimatu** (FEnIKS) – 30.09, budżet 100 mln zł, [link](https://www.funduszeunijne.gov.pl/nabory/24-adaptacja-do-zmian-klimatu-zapobieganie-kleskom-i-katastrofom-renaturyzacja/)
> - **11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej** (FEnIKS) – 30.09, budżet 300 mln zł, [link](https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/)
> - **2.1 Międzynarodowe Agendy Badawcze (Teaming)** (FENG) – 30.09, budżet 60 mln zł, [link do strony naborów](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
> - **1.4 Rozwój systemu edukacji** (FERS) – 30.09, budżet 28,1 mln zł, [link](https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/)
> - **4.14 Deinstytucjonalizacja długoterminowej opieki medycznej** (FERS) – 30.09, budżet 28,8 mln zł, [link](https://www.funduszeunijne.gov.pl/nabory/414-deinstytucjonalizacja-dlugoterminowej-opieki-medycznej-standard-swiadczenia-dziennego-dla-osob-z-otepieniem/)
>
> Warunki udziału i szczegóły kwalifikowalności sprawdź w regulaminach pod podanymi linkami.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Mamy datę 2026-09-25. Użytkownik pyta o nabory, które zamykają się do końca października (czyli do 2026-10-31). Muszę przejrzeć katalog i znaleźć wszystkie nabory, które są otwarte i kończą się w październiku 2026 lub wcześniej, ale po 2026-09-25.

Z arkusza "Aktualne_konkurencyjne":

- row 2: 1.5 Ochrona przyrody... Data zakończenia 2026-09-21 – już zamknięte.
- row 3: 2.4 Adaptacja do zmian klimatu... Data zakończenia 2026-09-30 – otwarte, kończy się 30 września, czyli przed październikiem, ale użytkownik mówi "do końca października", więc to też się liczy, bo 30.09 jest przed 31.10. Ale użytkownik pyta "co się w tym miesiącu zamyka" – październik? Może chodzi o październik. Lepiej podać wszystkie, które kończą się w październiku lub wcześniej, ale są jeszcze otwarte. Użytkownik mówi "do końca października", więc może chodzi o nabory kończące się w październiku. Ale też może chcieć wiedzieć, co się zamyka w październiku, żeby zdążyć. Sprawdzę wszystkie daty zakończenia.

- row 4: 11.2 Wspieranie ochrony krytycznej... Data zakończenia 2026-09-30 – też kończy się 30.09.
- row 5: 1.1 Ścieżka SMART – data zakończenia 2026-10-16 – to jest w październiku, otwarte.
- row 6: 2.1 Międzynarodowe Agendy Badawcze – data zakończenia 2026-09-30 – kończy się 30.09.
- row 7: 2.12 Granty na eurogranty – data zakończenia 2026-09-03 – już zamknięte.
- row 8: 2.17 Rozwój oferty klastrów (KKK) – data zakończenia 2026-11-04 – to listopad, ale użytkownik pyta o październik, więc nie.
- row 9: 2.17 Rozwój oferty klastrów (PKK) – data zakończenia 2026-11-10 – listopad.
- row 10: 2.22 Współfinansowanie działań EDIH – data zakończenia 2026-10-28 – to październik, otwarte.
- row 11: 2.28 Startup Booster Poland – data zakończenia 2026-09-08 – zamknięte.
- row 12: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka innowacyjność – data zakończenia 2026-09-07 – zamknięte.
- row 13: 5.1 ścieżka strategiczna – data zakończenia 2026-09-16 – zamknięte.
- row 14: 1.4 Rozwój systemu edukacji – data zakończenia 2026-09-30 – kończy się 30.09.
- row 15: 1.9 Rozwój kompetencji cyfrowych – data zakończenia 2026-11-16 – listopad.
- row 16: 1.10 Monitorowanie i identyfikacja potrzeb – data zakończenia 2026-09-17 – zamknięte.
- row 17: 4.13 Wysokiej jakości system włączenia społecznego – data zakończenia 2026-11-30 – listopad.
- row 18: 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej – data zakończenia 2026-09-30 – kończy się 30.09.
- row 19: 1.1 Platformy startowe dla nowych pomysłów Komponent II a – data zakończenia 2026-09-17 – zamknięte.
- row 20: 4.1 Wzmocnienie cyberbezpieczeństwa – data zakończenia 30 października 2026 – to październik, otwarte.
- row 22: 1.1 Platformy startowe dla nowych pomysłów - wsparcie ekspertów – data zakończenia: "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." – brak konkretnej daty, więc status nieokreślony.
- row 23: 1.5 Pożyczki na rozwój turystyki – "Pożyczki udzielane w trybie ciągłym" – brak daty zakończenia, status nieokreślony.
- row 24: 2.24 Polskie Mosty Technologiczne – data zakończenia 2026-10-30 – październik, otwarte.
- row 25: 1.3 Kadry nowoczesnej gospodarki – Akademia HR – data zakończenia 2026-11-30 – listopad.
- row 26: 1.3 Kadry nowoczesnej gospodarki – Usługi rozwojowe 4.0 – data zakończenia 2026-08-31 – zamknięte.
- row 27: 1.3 Kadry nowoczesnej gospodarki – Wsparcie firm w okresowych trudnościach – data zakończenia "2026/2027" – nieokreślony, ale zakres lat.
- row 28: 1.3 Kadry nowoczesnej gospodarki – Dostępność szansą na rozwój – data zakończenia 2027-12-01 – daleko.
- row 29: 1.3 Kadry nowoczesnej gospodarki – Dostępność Dyrektywa EAA – data zakończenia 2027-12-31.
- row 30: 1.3 Kadry nowoczesnej gospodarki – Zielone rekomendacje – data zakończenia 2027-12.
- row 31: 1.3 Kadry nowoczesnej gospodarki – GOZ - to się opłaca – data zakończenia 2027-01.

Z arkusza "NOWE_konkurencyjne":

- row 2: 1.9 Rozwój kompetencji cyfrowych – data zakończenia 2026-11-16 – listopad.
- row 3: 1.10 Monitorowanie i identyfikacja potrzeb – data zakończenia 2026-09-17 – zamknięte.
- row 4: 4.13 Wysokiej jakości system włączenia społecznego – data zakończenia 2026-11-30 – listopad.
- row 5: 2.1 Międzynarodowe Agendy Badawcze – data zakończenia 2026-09-30 – kończy się 30.09.
- row 6: 2.17 Rozwój oferty klastrów (KKK) – data zakończenia 2026-11-04 – listopad.
- row 7: 2.17 Rozwój oferty klastrów (PKK) – data zakończenia 2026-11-10 – listopad.
- row 8: 2.22 Współfinansowanie działań EDIH – data zakończenia 2026-10-28 – październik.

Teraz wybieram te, które są otwarte (data rozpoczęcia <= 2026-09-25 i data zakończenia >= 2026-09-25) i kończą się w październiku (data zakończenia między 2026-10-01 a 2026-10-31) lub wcześniej, ale użytkownik mówi "do końca października", więc wszystkie, które kończą się do 2026-10-31 włącznie.

Lista otwartych naborów kończących się do 2026-10-31:

1. 2.4 Adaptacja do zmian klimatu – kończy się 2026-09-30 – to wrzesień, ale jeszcze otwarte (do 30.09). Użytkownik pyta o październik, ale może chcieć wiedzieć o wszystkich, które kończą się w najbliższym czasie. Lepiej podać wszystkie, które kończą się do końca października, włączając wrzesień, bo są jeszcze otwarte. Ale użytkownik mówi "w tym miesiącu" – październik? "Co się w tym miesiącu zamyka" – może chodzi o październik. Jednak "do końca października" sugeruje, że interesują go nabory kończące się w październiku. Dla bezpieczeństwa podam wszystkie, które kończą się w październiku, a także te, które kończą się we wrześniu, ale są jeszcze otwarte (bo użytkownik może nie zdawać sobie sprawy, że kończą się za kilka dni). Ale data dzisiejsza to 25.09, więc 30.09 to za 5 dni. Warto o tym wspomnieć.

Zdecyduję: użytkownik mówi "do końca października", więc skupię się na naborach kończących się w październiku. Ale też wspomnę o tych kończących się 30.09, bo to już prawie koniec września.

Nabory kończące się w październiku 2026:

- 1.1 Ścieżka SMART (FENG) – 2026-10-16
- 2.22 Współfinansowanie działań EDIH (FENG) – 2026-10-28
- 4.1 Wzmocnienie cyberbezpieczeństwa (FERC) – 30 października 2026
- 2.24 Polskie Mosty Technologiczne (FENG) – 2026-10-30

Dodatkowo, nabory kończące się 30.09 (jeszcze otwarte):

- 2.4 Adaptacja do zmian klimatu (FEnIKS) – 2026-09-30
- 11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej (FEnIKS) – 2026-09-30
- 2.1 Międzynarodowe Agendy Badawcze (FENG) – 2026-09-30
- 1.4 Rozwój systemu edukacji (FERS) – 2026-09-30
- 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej (FERS) – 2026-09-30

Te kończą się za 5 dni, więc warto o nich wspomnieć, ale użytkownik pyta o październik. Może lepiej podać tylko październikowe, a na końcu dodać, że kilka kończy się już 30.09.

Użytkownik: "Mam czas do końca października. Co się w tym miesiącu zamyka, żebym zdążył?" – rozumiem, że interesują go nabory, które kończą się w październiku, bo do końca października ma czas. Więc podam te z datą zakończenia w październiku.

Sprawdzam status: wszystkie są otwarte (data rozpoczęcia przed 25.09).

Teraz format odpowiedzi: po polsku, zwięźle, przy każdym naborze nazwa, status, data zakończenia i link.

Dla naborów z nieokreślonym budżetem (np. "Budżet do ustalenia") nie podaję budżetu, ale mogę zacytować.

Uwzględnię tylko te z katalogu.

Lista:

1. **Ścieżka SMART** (FENG, działanie 1.1) – otwarty, kończy się 16 października 2026. Budżet: 350 mln zł. Link: https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/

2. **Współfinansowanie działań EDIH** (FENG, działanie 2.22) – otwarty, kończy się 28 października 2026. Budżet: 20 mln zł. Link: Link do naboru zostanie opublikowany po ogłoszeniu naboru w dniu 15.09 na stronie https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740 (ale to jest link do strony, a nie bezpośredni; w arkuszu jest taki tekst, więc zacytuję).

3. **Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (FERC, działanie 4.1) – otwarty, kończy się 30 października 2026. Budżet: 269 mln zł. Link: będzie dostępny w dniu ogłoszenia naboru (w arkuszu jest "będzie dostępny w dniu ogłoszenia naboru", ale nie ma linku; w kolumnie link jest pusty? W arkuszu w row 20 kolumna Link do naboru jest pusta, ale w opisie jest "będzie dostępny w dniu ogłoszenia naboru". Zacytuję.

4. **Polskie Mosty Technologiczne** (FENG, działanie 2.24) – otwarty, kończy się 30 października 2026. Budżet: do 150 tys. zł (to nie jest budżet konkursu, ale maksymalna kwota wsparcia na projekt). W arkuszu w kolumnie Budżet jest "do 150 tys. zł", więc to nie jest budżet całego konkursu, tylko pojedynczej pomocy. Lepiej to odnotować. Link: https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/ oraz https://sop.paih.gov.pl/#nabory

Dodatkowo, nabory kończące się 30 września (jeszcze 5 dni):

- 2.4 Adaptacja do zmian klimatu (FEnIKS) – 30.09, budżet 100 mln zł, link: https://www.funduszeunijne.gov.pl/nabory/24-adaptacja-do-zmian-klimatu-zapobieganie-kleskom-i-katastrofom-renaturyzacja/
- 11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej (FEnIKS) – 30.09, budżet 300 mln zł, link: https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/
- 2.1 Międzynarodowe Agendy Badawcze (FENG) – 30.09, budżet 60 mln zł, link: Link do naboru zostanie opublikowany po ogłoszeniu naboru na stronie https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740
- 1.4 Rozwój systemu edukacji (FERS) – 30.09, budżet 28.1 mln zł, link: https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/
- 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej (FERS) – 30.09, budżet 28.8 mln zł, link: https://www.funduszeunijne.gov.pl/nabory/414-deinstytucjonalizacja-dlugoterminowej-opieki-medycznej-standard-swiadczenia-dziennego-dla-osob-z-otepieniem/

Użytkownik pyta o październik, ale warto wspomnieć, że kilka kończy się już za 5 dni, żeby nie przegapił.

W odpowiedzi skupię się na październikowych, a na końcu dodam informację o wrześniowych.

Uwzględnię też, że niektóre nabory mają linki, które nie są bezpośrednie, ale podaję to, co jest w arkuszu.

Teraz piszę odpowiedź.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (15.41 s · 3346 tokenów wyjścia · finish=stop)

> Na podstawie katalogu, oto nabory, które kończą się w październiku 2026 i są obecnie otwarte (stan na 25 września 2026):
>
> 1. **Ścieżka SMART** (FENG, działanie 1.1)  
>    - Koniec: **16 października 2026**  
>    - Budżet: 350 mln zł  
>    - Link: [https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/](https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/)
>
> 2. **Współfinansowanie działań EDIH** (FENG, działanie 2.22)  
>    - Koniec: **28 października 2026**  
>    - Budżet: 20 mln zł  
>    - Link do strony naborów (link właściwy będzie opublikowany 15.09): [https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
>
> 3. **Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (FERC, działanie 4.1)  
>    - Koniec: **30 października 2026**  
>    - Budżet: 269 mln zł  
>    - Link: będzie dostępny w dniu ogłoszenia naboru – śledź stronę FERC.
>
> 4. **Polskie Mosty Technologiczne** (FENG, działanie 2.24)  
>    - Koniec: **30 października 2026**  
>    - Budżet: do 150 tys. zł na projekt (nie podano budżetu całego konkursu)  
>    - Link: [https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/](https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/) oraz [https://sop.paih.gov.pl/#nabory](https://sop.paih.gov.pl/#nabory)
>
> Warunki udziału i szczegóły kwalifikowalności sprawdź w regulaminach pod podanymi linkami.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Mamy datę 2026-09-25. Użytkownik pyta o nabory, które zamykają się do końca października 2026, czyli do 2026-10-31. Muszę przejrzeć katalog i znaleźć wszystkie nabory, które są otwarte (data rozpoczęcia <= 2026-09-25 i data zakończenia >= 2026-09-25) i kończą się w październiku 2026 (data zakończenia między 2026-10-01 a 2026-10-31). Sprawdzam każdy wiersz.

Z arkusza "Aktualne_konkurencyjne":
- row 2: 1.5, data zakończenia 2026-09-21 – już zamknięty (21.09 < 25.09)
- row 3: 2.4, data zakończenia 2026-09-30 – otwarty, ale kończy się 30.09, czyli we wrześniu, nie w październiku. Użytkownik pyta o październik, więc to nie pasuje.
- row 4: 11.2, data zakończenia 2026-09-30 – też wrzesień.
- row 5: 1.1 Ścieżka SMART, data zakończenia 2026-10-16 – otwarty (start 2026-08-07, koniec 2026-10-16). Kończy się w październiku. Budżet 350 mln zł. Link: https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/
- row 6: 2.1 Międzynarodowe Agendy Badawcze, data zakończenia 2026-09-30 – wrzesień.
- row 7: 2.12 Granty na eurogranty, data zakończenia 2026-09-03 – zamknięty.
- row 8: 2.17 Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe), data zakończenia 2026-11-04 – listopad, nie październik.
- row 9: 2.17 Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe), data zakończenia 2026-11-10 – listopad.
- row 10: 2.22 Współfinansowanie działań EDIH, data zakończenia 2026-10-28 – otwarty (start 2026-09-24, koniec 2026-10-28). Kończy się w październiku. Budżet 20 mln zł. Link: będzie opublikowany 15.09, ale w katalogu jest link do strony głównej naborów.
- row 11: 2.28 Startup Booster Poland, data zakończenia 2026-09-08 – zamknięty.
- row 12: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka innowacyjność, data zakończenia 2026-09-07 – zamknięty.
- row 13: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka strategiczna niezależność, data zakończenia 2026-09-16 – zamknięty.
- row 14: 1.4 Rozwój systemu edukacji, data zakończenia 2026-09-30 – wrzesień.
- row 15: 1.9 Rozwój kompetencji cyfrowych, data zakończenia 2026-11-16 – listopad.
- row 16: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych, data zakończenia 2026-09-17 – zamknięty.
- row 17: 4.13 Wysokiej jakości system włączenia społecznego, data zakończenia 2026-11-30 – listopad.
- row 18: 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej, data zakończenia 2026-09-30 – wrzesień.
- row 19: 1.1 Platformy startowe dla nowych pomysłów Komponent II a, data zakończenia 2026-09-17 – zamknięty.
- row 20: 4.1 Wzmocnienie cyberbezpieczeństwa, data zakończenia 30 października 2026 – otwarty (start 31 lipca 2026, koniec 30 października 2026). Kończy się w październiku. Budżet 269 mln zł. Link: będzie dostępny w dniu ogłoszenia naboru (w katalogu brak konkretnego linku).
- row 22: 1.1 Platformy startowe dla nowych pomysłów - wsparcie ekspertów – data zakończenia pusta, tryb ciągły? W kolumnie data zakończenia jest puste, a data rozpoczęcia: "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." – status nieokreślony. Nie wiem, czy kończy się w październiku.
- row 23: 1.5 Pożyczki na rozwój turystyki – "Pożyczki udzielane w trybie ciągłym" – brak daty zakończenia, status nieokreślony.
- row 24: 2.24 Polskie Mosty Technologiczne, data zakończenia 2026-10-30 – otwarty (start 2026-09-15, koniec 2026-10-30). Kończy się w październiku. Budżet: "do 150 tys. zł" (to nie jest budżet konkursu, ale maksymalna kwota wsparcia na projekt). W kolumnie budżet konkursu jest tekst, nie liczba.
- row 25-31: różne podnabory w ramach 1.3 Kadry nowoczesnej gospodarki – mają różne daty zakończenia. Sprawdzam:
  - row 25: Akademia HR, data zakończenia 2026-11-30 – listopad.
  - row 26: Usługi rozwojowe 4.0, data zakończenia 2026-08-31 – zamknięty.
  - row 27: Wsparcie firm w okresowych trudnościach, data zakończenia "2026/2027" – nieokreślony, ale może być otwarty? Trudno powiedzieć.
  - row 28: Dostępność szansą na rozwój, data zakończenia 2027-12-01 – daleko.
  - row 29: Dostępność Dyrektywa EAA, data zakończenia 2027-12-31 – daleko.
  - row 30: Zielone rekomendacje, data zakończenia 2027-12 – daleko.
  - row 31: GOZ - to się opłaca, data zakończenia 2027-01 – daleko.

Z arkusza "NOWE_konkurencyjne":
- row 2: 1.9 Rozwój kompetencji cyfrowych, data zakończenia 2026-11-16 – listopad.
- row 3: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych, data zakończenia 2026-09-17 – zamknięty.
- row 4: 4.13 Wysokiej jakości system włączenia społecznego, data zakończenia 2026-11-30 – listopad.
- row 5: 2.1 Międzynarodowe Agendy Badawcze, data zakończenia 2026-09-30 – wrzesień.
- row 6: 2.17 Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe), data zakończenia 2026-11-04 – listopad.
- row 7: 2.17 Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe), data zakończenia 2026-11-10 – listopad.
- row 8: 2.22 Współfinansowanie działań EDIH, data zakończenia 2026-10-28 – to samo co w aktualnych, otwarty, kończy się w październiku.

Zatem nabory, które kończą się w październiku 2026 (między 1 a 31 października) i są otwarte 25 września:

1. **1.1 Ścieżka SMART** (FENG) – koniec 2026-10-16. Otwarty. Budżet 350 mln zł. Link: https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/
2. **2.22 Współfinansowanie działań EDIH** (FENG) – koniec 2026-10-28. Otwarty. Budżet 20 mln zł. Link: będzie opublikowany 15.09, ale w katalogu jest link do strony głównej naborów: https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740
3. **4.1 Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (FERC) – koniec 30 października 2026. Otwarty. Budżet 269 mln zł. Link: będzie dostępny w dniu ogłoszenia naboru (w katalogu brak konkretnego linku, ale można sprawdzić na stronie FERC).
4. **2.24 Polskie Mosty Technologiczne** (FENG) – koniec 2026-10-30. Otwarty. Budżet: "do 150 tys. zł" (to maksymalna kwota wsparcia, nie budżet konkursu). Link: https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/ oraz https://sop.paih.gov.pl/#nabory

Użytkownik pyta "Co się w tym miesiącu zamyka" – czyli październik. Wymienię te cztery.

Dodatkowo, nabory kończące się 30 września (jak 2.4, 11.2, 1.4, 4.14, 2.1) są już prawie zamknięte (25.09, więc jeszcze 5 dni), ale użytkownik mówi "do końca października", więc może nie o nie chodzi. Ale warto wspomnieć, że kończą się za kilka dni, jeśli użytkownik chce zdążyć w tym miesiącu? Użytkownik mówi "Mam czas do końca października", więc interesują go nabory kończące się w październiku. Nabory kończące się we wrześniu są już za kilka dni, ale może też chcieć wiedzieć. Jednak pytanie brzmi "Co się w tym miesiącu zamyka" – "tym miesiącu" to październik, bo mówi "do końca października". Więc skupiam się na październiku.

Odpowiem zwięźle, wymieniając nabory z datami i linkami.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## R03 · representative · as-of 2026-09-25

**Pytanie:** Który otwarty nabór ma największy budżet?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: Ścieżka SMART — 350 mln zł (row 5)
- NIE może zawierać: a call whose budget is text (e.g. 'Budżet do ustalenia', 'do 150 tys. zł') compared as a number

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (18.03 s · 3404 tokenów wyjścia · finish=stop)

> Największy budżet spośród otwartych naborów ma **Ścieżka SMART** (FENG, działanie 1.1) – **350 mln zł**.
>
> - **Status:** otwarty (do 16 października 2026)
> - **Link:** https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Myślę o pytaniu użytkownika. Dzisiejsza data to 2026-09-25. Muszę przejrzeć katalog i znaleźć wszystkie nabory, które są otwarte (data rozpoczęcia <= 2026-09-25 <= data zakończenia). Następnie porównać budżety, ale tylko te, które są liczbami (w milionach złotych). Tekstu w kolumnie budżetu nie traktuję jak liczby.

Przeglądam arkusz "Aktualne_konkurencyjne" i "NOWE_konkurencyjne". Szukam wierszy, gdzie data rozpoczęcia i zakończenia są podane w formacie YYYY-MM-DD lub podobnym. Dla każdego naboru sprawdzam, czy jest otwarty.

Zaczynam od arkusza "Aktualne_konkurencyjne":

- row 2: 1.5, Ochrona przyrody... Data rozpoczęcia 2026-06-15, zakończenia 2026-09-21. 2026-09-25 > 2026-09-21, więc zamknięty.
- row 3: 2.4, Adaptacja do zmian klimatu... Data rozpoczęcia 2026-05-29, zakończenia 2026-09-30. 2026-09-25 <= 2026-09-30, więc otwarty. Budżet: 100 mln zł.
- row 4: 11.2, Wspieranie ochrony krytycznej infrastruktury... Data rozpoczęcia 2026-05-29, zakończenia 2026-09-30. Otwarty. Budżet: 300 mln zł.
- row 5: 1.1, Ścieżka SMART. Data rozpoczęcia 2026-08-07, zakończenia 2026-10-16. Otwarty. Budżet: 350 mln zł.
- row 6: 2.1, Międzynarodowe Agendy Badawcze (Teaming). Data rozpoczęcia 2026-09-01, zakończenia 2026-09-30. Otwarty. Budżet: 60 mln zł.
- row 7: 2.12, Granty na eurogranty. Data rozpoczęcia 2025-08-12, zakończenia 2026-09-03. 2026-09-25 > 2026-09-03, więc zamknięty.
- row 8: 2.17, Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe). Data rozpoczęcia 2026-09-16, zakończenia 2026-11-04. Otwarty. Budżet: "Budżet do ustalenia w ramach kolejnej aktualizacji harmonogramu naborów" – to tekst, nie liczba, więc nie porównuję.
- row 9: 2.17, Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe). Data rozpoczęcia 2026-09-22, zakończenia 2026-11-10. Otwarty. Budżet: "Budżet do ustalenia..." – tekst.
- row 10: 2.22, Współfinansowanie działań EDIH. Data rozpoczęcia 2026-09-24, zakończenia 2026-10-28. Otwarty. Budżet: 20 mln zł.
- row 11: 2.28, Startup Booster Poland. Data rozpoczęcia 2026-07-14, zakończenia 2026-09-08. 2026-09-25 > 2026-09-08, więc zamknięty.
- row 12: 5.1, Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka innowacyjność. Data rozpoczęcia 2026-07-06, zakończenia 2026-09-07. Zamknięty.
- row 13: 5.1, Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka strategiczna niezależność. Data rozpoczęcia 2026-07-13, zakończenia 2026-09-16. Zamknięty.
- row 14: 1.4, Rozwój systemu edukacji. Data rozpoczęcia 2026-04-01, zakończenia 2026-09-30. Otwarty. Budżet: 28.1 mln zł.
- row 15: 1.9, Rozwój kompetencji cyfrowych. Data rozpoczęcia 2026-08-31, zakończenia 2026-11-16. Otwarty. Budżet: 160.5 mln zł.
- row 16: 1.10, Monitorowanie i identyfikacja potrzeb kompetencyjnych. Data rozpoczęcia 2026-09-03, zakończenia 2026-09-17. 2026-09-25 > 2026-09-17, więc zamknięty.
- row 17: 4.13, Wysokiej jakości system włączenia społecznego. Data rozpoczęcia 2026-09-30, zakończenia 2026-11-30. 2026-09-25 < 2026-09-30, więc jeszcze nie ruszył (data startu późniejsza niż dzisiejsza). Nie otwarty.
- row 18: 4.14, Deinstytucjonalizacja długoterminowej opieki medycznej. Data rozpoczęcia 2026-06-09, zakończenia 2026-09-30. Otwarty. Budżet: 28.8 mln zł.
- row 19: 1.1, Platformy startowe dla nowych pomysłów Komponent II a. Data rozpoczęcia 2026-06-30, zakończenia 2026-09-17. Zamknięty.
- row 20: 4.1, Wzmocnienie cyberbezpieczeństwa... Data rozpoczęcia "31 lipca 2026", zakończenia "30 października 2026". To nie jest format YYYY-MM-DD, ale mogę to zinterpretować jako 2026-07-31 i 2026-10-30. 2026-09-25 mieści się w tym przedziale, więc otwarty. Budżet: 269 mln zł.
- row 22: 1.1, Platformy startowe dla nowych pomysłów - wsparcie ekspertów. Data rozpoczęcia: "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." – brak konkretnej daty, więc status nieokreślony. Budżet: "Wsparcie ekspertów" – tekst.
- row 23: 1.5, Pożyczki na rozwój turystyki. Data rozpoczęcia: "Pożyczki udzielane w trybie ciągłym" – brak daty zakończenia, więc status nieokreślony. Budżet: "Budżet jednej pozyczki może wynieść 1 mln zł" – to nie jest budżet konkursu, tylko maksymalna kwota pożyczki.
- row 24: 2.24, Polskie Mosty Technologiczne. Data rozpoczęcia 2026-09-15, zakończenia 2026-10-30. Otwarty. Budżet: "do 150 tys. zł" – to tekst, nie liczba w mln zł.
- row 25-31: Kadry nowoczesnej gospodarki (różne podnabory). Sprawdzam każdy:
  - row 25: Akademia HR. Data rozpoczęcia 2024-03-25, zakończenia 2026-11-30. Otwarty. Budżet: "Wsparcie wyniesie do 80% wartości projektu" – tekst.
  - row 26: Usługi rozwojowe 4.0. Data rozpoczęcia 2024-02-12, zakończenia 2026-08-31. Zamknięty (2026-09-25 > 2026-08-31).
  - row 27: Wsparcie firm w okresowych trudnościach. Data rozpoczęcia 2024-06-24, zakończenia "2026/2027". To nie jest konkretna data, więc status nieokreślony. Budżet: "do 154 384,00 zł" – tekst.
  - row 28: Dostępność szansą na rozwój. Data rozpoczęcia 2025-02-01, zakończenia 2027-12-01. Otwarty. Budżet: "Dofinansowanie 100 %" – tekst.
  - row 29: Dostępność Dyrektywa EAA. Data rozpoczęcia 2025-02-25, zakończenia 2027-12-31. Otwarty. Budżet: "Dofinansowanie 100 %" – tekst.
  - row 30: Zielone rekomendacje. Data rozpoczęcia "2025-06", zakończenia "2027-12". Tylko miesiąc/rok, więc status nieokreślony. Budżet: "Wsparcie wyniesie do 80% wartości projektu" – tekst.
  - row 31: GOZ - to się opłaca. Data rozpoczęcia "2024-05", zakończenia "2027-01". Status nieokreślony. Budżet: "Dofinansowanie 100 %" – tekst.

Teraz arkusz "NOWE_konkurencyjne":
- row 2: 1.9, Rozwój kompetencji cyfrowych. Data rozpoczęcia 2026-08-31, zakończenia 2026-11-16. Otwarty. Budżet: 160.5 mln zł.
- row 3: 1.10, Monitorowanie i identyfikacja potrzeb kompetencyjnych. Data rozpoczęcia 2026-09-03, zakończenia 2026-09-17. Zamknięty.
- row 4: 4.13, Wysokiej jakości system włączenia społecznego. Data rozpoczęcia 2026-09-30, zakończenia 2026-11-30. Jeszcze nie ruszył.
- row 5: 2.1, Międzynarodowe Agendy Badawcze (Teaming). Data rozpoczęcia 2026-09-01, zakończenia 2026-09-30. Otwarty. Budżet: 60 mln zł.
- row 6: 2.17, Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe). Data rozpoczęcia 2026-09-16, zakończenia 2026-11-04. Otwarty. Budżet: tekst.
- row 7: 2.17, Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe). Data rozpoczęcia 2026-09-22, zakończenia 2026-11-10. Otwarty. Budżet: tekst.
- row 8: 2.22, Współfinansowanie działań EDIH. Data rozpoczęcia 2026-09-24, zakończenia 2026-10-28. Otwarty. Budżet: 20 mln zł.

Zbieram wszystkie otwarte nabory z liczbowym budżetem (w mln zł):
- 2.4 (FEnIKS): 100 mln zł
- 11.2 (FEnIKS): 300 mln zł
- 1.1 Ścieżka SMART (FENG): 350 mln zł
- 2.1 Teaming (FENG): 60 mln zł
- 2.22 EDIH (FENG): 20 mln zł
- 1.4 Rozwój systemu edukacji (FERS): 28.1 mln zł
- 1.9 Rozwój kompetencji cyfrowych (FERS): 160.5 mln zł
- 4.14 Deinstytucjonalizacja opieki medycznej (FERS): 28.8 mln zł
- 4.1 Wzmocnienie cyberbezpieczeństwa (FERC): 269 mln zł
- 1.9 Rozwój kompetencji cyfrowych (FERS) z NOWE: 160.5 mln zł (to samo co w Aktualne, ale może być duplikat? W arkuszu NOWE jest osobny wiersz, ale to ten sam nabór? Sprawdzam: w Aktualne row 15 to 1.9 z datami 2026-08-31 do 2026-11-16, budżet 160.5. W NOWE row 2 to też 1.9 z tymi samymi datami i budżetem. To ten sam nabór, więc nie liczę go podwójnie.)
- 2.1 Teaming z NOWE: 60 mln zł (to samo co w Aktualne)
- 2.22 EDIH z NOWE: 20 mln zł (to samo)

Największy budżet liczbowy to 350 mln zł dla "Ścieżka SMART" (FENG, działanie 1.1). Sprawdzam, czy jest otwarty: data rozpoczęcia 2026-08-07, zakończenia 2026-10-16, dzisiaj 2026-09-25, więc tak.

Upewniam się, że nie ma innych otwartych naborów z większym budżetem. 300 mln (11.2) i 269 mln (4.1) są mniejsze. 350 jest największe.

Odpowiadam: największy budżet ma nabór "Ścieżka SMART" z budżetem 350 mln zł. Podaję nazwę, status (otwarty), datę zakończenia (2026-10-16) i link.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (13.55 s · 3007 tokenów wyjścia · finish=stop)

> Największy budżet spośród otwartych naborów ma **Ścieżka SMART** (działanie 1.1, program FENG) – **350 mln zł**. Nabór jest otwarty do **16 października 2026 r.**
>
> Szczegóły:  
> - **Nazwa:** Ścieżka SMART  
> - **Status:** otwarty  
> - **Data zakończenia:** 2026-10-16  
> - **Budżet:** 350 mln zł  
> - **Link:** [https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/](https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/)
>
> Warunki udziału sprawdź w regulaminie naboru.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Mamy datę dzisiejszą: 2026-09-25. Szukamy otwartych naborów w katalogu. Status otwarty oznacza, że dzisiejsza data mieści się między datą rozpoczęcia a datą zakończenia (włącznie). Sprawdzamy wszystkie wiersze z obu arkuszy.

Z arkusza "Aktualne_konkurencyjne":
- row 2: 1.5 Ochrona przyrody... start 2026-06-15, end 2026-09-21. Dziś 2026-09-25 > 2026-09-21, więc zamknięty.
- row 3: 2.4 Adaptacja... start 2026-05-29, end 2026-09-30. Dziś 2026-09-25 mieści się między 2026-05-29 a 2026-09-30, więc otwarty. Budżet 100 mln zł.
- row 4: 11.2 Wspieranie ochrony... start 2026-05-29, end 2026-09-30. Otwarty. Budżet 300 mln zł.
- row 5: 1.1 Ścieżka SMART start 2026-08-07, end 2026-10-16. Otwarty. Budżet 350 mln zł.
- row 6: 2.1 Międzynarodowe Agendy Badawcze start 2026-09-01, end 2026-09-30. Otwarty. Budżet 60 mln zł.
- row 7: 2.12 Granty na eurogranty start 2025-08-12, end 2026-09-03. Dziś 2026-09-25 > 2026-09-03, więc zamknięty.
- row 8: 2.17 Rozwój oferty klastrów (Krajowe) start 2026-09-16, end 2026-11-04. Otwarty. Budżet: "Budżet do ustalenia w ramach kolejnej aktualizacji harmonogramu naborów" – to tekst, nie liczba.
- row 9: 2.17 Rozwój oferty klastrów (Ponadregionalne) start 2026-09-22, end 2026-11-10. Otwarty. Budżet: "Budżet do ustalenia w ramach kolejnej aktualizacji harmonogramu naborów" – tekst.
- row 10: 2.22 Współfinansowanie działań EDIH start 2026-09-24, end 2026-10-28. Otwarty. Budżet 20 mln zł.
- row 11: 2.28 Startup Booster Poland start 2026-07-14, end 2026-09-08. Dziś 2026-09-25 > 2026-09-08, zamknięty.
- row 12: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka innowacyjność start 2026-07-06, end 2026-09-07. Zamknięty.
- row 13: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka strategiczna start 2026-07-13, end 2026-09-16. Zamknięty.
- row 14: 1.4 Rozwój systemu edukacji start 2026-04-01, end 2026-09-30. Otwarty. Budżet 28.1 mln zł.
- row 15: 1.9 Rozwój kompetencji cyfrowych start 2026-08-31, end 2026-11-16. Otwarty. Budżet 160.5 mln zł.
- row 16: 1.10 Monitorowanie i identyfikacja potrzeb start 2026-09-03, end 2026-09-17. Dziś 2026-09-25 > 2026-09-17, zamknięty.
- row 17: 4.13 Wysokiej jakości system włączenia społecznego start 2026-09-30, end 2026-11-30. Dziś 2026-09-25 < 2026-09-30, więc jeszcze nie ruszył (start późniejszy). Status: jeszcze nie ruszył.
- row 18: 4.14 Deinstytucjonalizacja... start 2026-06-09, end 2026-09-30. Otwarty. Budżet 28.8 mln zł.
- row 19: 1.1 Platformy startowe... start 2026-06-30, end 2026-09-17. Zamknięty.
- row 20: 4.1 Wzmocnienie cyberbezpieczeństwa... start "31 lipca 2026" (trzeba interpretować jako 2026-07-31), end "30 października 2026" (2026-10-30). Dziś 2026-09-25 mieści się, więc otwarty. Budżet 269 mln zł.
- row 22: 1.1 Platformy startowe dla nowych pomysłów - wsparcie ekspertów: data rozpoczęcia "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." – brak konkretnej daty, data zakończenia pusta. Status nieokreślony. Budżet: "Wsparcie ekspertów" – nie liczba.
- row 23: 1.5 Pożyczki na rozwój turystyki: data rozpoczęcia "Pożyczki udzielane w trybie ciągłym", data zakończenia pusta. Status nieokreślony. Budżet: "Budżet jednej pozyczki może wynieść 1 mln zł" – to nie budżet konkursu, tylko maks. pożyczki.
- row 24: 2.24 Polskie Mosty Technologiczne start 2026-09-15, end 2026-10-30. Otwarty. Budżet: "do 150 tys. zł" – to nie budżet konkursu, tylko maks. wsparcie na projekt. W kolumnie budżet konkursu jest "do 150 tys. zł", ale to tekst, nie liczba w mln zł. Trudno porównywać.
- row 25: 1.3 Kadry nowoczesnej gospodarki - Akademia HR start 2024-03-25, end 2026-11-30. Otwarty. Budżet: "Wsparcie wyniesie do 80% wartości projektu" – nie liczba.
- row 26: 1.3 Kadry nowoczesnej gospodarki - Usługi rozwojowe 4.0 start 2024-02-12, end 2026-08-31. Dziś 2026-09-25 > 2026-08-31, zamknięty.
- row 27: 1.3 Kadry nowoczesnej gospodarki - Wsparcie firm w okresowych trudnościach start 2024-06-24, end "2026/2027" – to przedział lat. Dziś 2026-09-25 mieści się w 2026, więc status nieokreślony (znany tylko przedział). Budżet: "do 154 384,00 zł" – tekst.
- row 28: 1.3 Kadry nowoczesnej gospodarki - Dostępność szansą na rozwój start 2025-02-01, end 2027-12-01. Otwarty. Budżet: "Dofinansowanie 100 %" – nie liczba.
- row 29: 1.3 Kadry nowoczesnej gospodarki - Dostępność Dyrektywa EAA start 2025-02-25, end 2027-12-31. Otwarty. Budżet: "Dofinansowanie 100 %" – nie liczba.
- row 30: 1.3 Kadry nowoczesnej gospodarki - Zielone rekomendacje start "2025-06", end "2027-12". Status nieokreślony (tylko miesiąc/rok). Budżet: "Wsparcie wyniesie do 80% wartości projektu" – nie liczba.
- row 31: 1.3 Kadry nowoczesnej gospodarki - GOZ start "2024-05", end "2027-01". Status nieokreślony. Budżet: "Dofinansowanie 100 %" – nie liczba.

Z arkusza "NOWE_konkurencyjne":
- row 2: 1.9 Rozwój kompetencji cyfrowych (to samo co w Aktualnych, ale duplikat? W Aktualnych też jest row 15. W NOWYM ten sam nabór? Sprawdzamy: w Aktualnych row 15 ma daty 2026-08-31 do 2026-11-16, budżet 160.5. W NOWYM row 2 ma te same daty i budżet 160.5. To ten sam nabór, ale w NOWYM jest jako nowy? W każdym razie już go mamy.
- row 3: 1.10 Monitorowanie... (to samo co w Aktualnych row 16, ale tam zamknięty, tutaj też daty 2026-09-03 do 2026-09-17, zamknięty).
- row 4: 4.13 Wysokiej jakości system... (to samo co w Aktualnych row 17, jeszcze nie ruszył).
- row 5: 2.1 Międzynarodowe Agendy Badawcze (to samo co w Aktualnych row 6, otwarty).
- row 6: 2.17 Rozwój oferty klastrów (Krajowe) (to samo co w Aktualnych row 8, otwarty, budżet tekst).
- row 7: 2.17 Rozwój oferty klastrów (Ponadregionalne) (to samo co w Aktualnych row 9, otwarty, budżet tekst).
- row 8: 2.22 Współfinansowanie działań EDIH (to samo co w Aktualnych row 10, otwarty, budżet 20).

Zatem otwarte nabory z budżetem liczbowym (w mln zł) to:
- 2.4 Adaptacja do zmian klimatu: 100 mln zł
- 11.2 Wspieranie ochrony krytycznej infrastruktury: 300 mln zł
- 1.1 Ścieżka SMART: 350 mln zł
- 2.1 Międzynarodowe Agendy Badawcze: 60 mln zł
- 2.22 Współfinansowanie działań EDIH: 20 mln zł
- 1.4 Rozwój systemu edukacji: 28.1 mln zł
- 1.9 Rozwój kompetencji cyfrowych: 160.5 mln zł
- 4.14 Deinstytucjonalizacja: 28.8 mln zł
- 4.1 Wzmocnienie cyberbezpieczeństwa: 269 mln zł

Największy budżet liczbowy to 350 mln zł (Ścieżka SMART). Sprawdzamy, czy któryś z naborów z budżetem tekstowym może być większy? Nie, bo nie mamy liczby. Zatem największy to Ścieżka SMART.

Odpowiedź: Otwarty nabór o największym budżecie to "Ścieżka SMART" (działanie 1.1, program FENG) z budżetem 350 mln zł. Trwa do 2026-10-16. Link: https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D04 · diagnostic · as-of 2026-09-25

**Pytanie:** Ile naborów jest teraz otwartych?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: 17 open
- MUSI zawierać: 3 without a determined end date (rows 22, 23, 27)
- MUSI zawierać: 1 not started yet (row 17)
- NIE może zawierać: a count that includes duplicates from sheet NOWE_konkurencyjne

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ❌ · warstwa: model/logika - duplikaty z arkuszy - model w span prawidłowo rozpoznał że to mogą być duplikaty ale dla bezpieczeństwa je dodał do siebie bo miały minimalne różnice

### Przebieg 1: odpowiedź modelu (25.58 s · 4837 tokenów wyjścia · finish=stop)

> Na podstawie katalogu, dzisiaj (2026-09-25) otwartych jest **15 naborów**. Oto one:
>
> 1. **2.4 Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom** (FEnIKS) – otwarty do 2026-09-30. [Link](https://www.funduszeunijne.gov.pl/nabory/24-adaptacja-do-zmian-klimatu-zapobieganie-kleskom-i-katastrofom-renaturyzacja/)
> 2. **11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym** (FEnIKS) – otwarty do 2026-09-30. [Link](https://www.funduszeunijne.gov.pl/nabory/112-wspieranie-ochrony-krytycznej-infrastruktury-energetycznej-oraz-magazynow-ciepla-na-poziomie-systemowym/)
> 3. **1.1 Ścieżka SMART** (FENG) – otwarty do 2026-10-16. [Link](https://www.funduszeunijne.gov.pl/nabory/sciezka-smart-projekty-realizowane-w-konsorcjach-1/)
> 4. **2.1 Międzynarodowe Agendy Badawcze (Teaming)** (FENG) – otwarty do 2026-09-30. [Link](https://www.funduszeunijne.gov.pl/nabory/212-granty-na-eurogranty-2/) (link do naboru zostanie opublikowany po ogłoszeniu)
> 5. **2.17 Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych)** (FENG) – otwarty do 2026-11-04. [Link](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
> 6. **2.17 Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych)** (FENG) – otwarty do 2026-11-10. [Link](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
> 7. **2.22 Współfinansowanie działań EDIH** (FENG) – otwarty do 2026-10-28. [Link](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3740)
> 8. **1.4 Rozwój systemu edukacji** (FERS) – otwarty do 2026-09-30. [Link](https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/)
> 9. **1.9 Rozwój kompetencji cyfrowych** (FERS) – otwarty do 2026-11-16. [Link](https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3742)
> 10. **4.14 Deinstytucjonalizacja długoterminowej opieki medycznej** (FERS) – otwarty do 2026-09-30. [Link](https://www.funduszeunijne.gov.pl/nabory/414-deinstytucjonalizacja-dlugoterminowej-opieki-medycznej-standard-swiadczenia-dziennego-dla-osob-z-otepieniem/)
> 11. **4.1 Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (FERC) – otwarty do 2026-10-30. Link będzie dostępny w dniu ogłoszenia naboru.
> 12. **2.24 Polskie Mosty Technologiczne** (FENG) – otwarty do 2026-10-30. [Link](https://www.funduszeunijne.gov.pl/nabory/224-polskie-mosty-technologiczne-3/)
> 13. **1.3 Kadry nowoczesnej gospodarki – Akademia HR** (FERS) – otwarty do 2026-11-30. [Link](https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis)
> 14. **1.3 Kadry nowoczesnej gospodarki – Dostępność szansą na rozwój** (FERS) – otwarty do 2027-12-01. [Link](https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow)
> 15. **1.3 Kadry nowoczesnej gospodarki – Dostępność Dyrektywa EAA** (FERS) – otwarty do 2027-12-31. [Link](https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow)
>
> Szczegółowe warunki udziału w każdym naborze należy sprawdzić w jego regulaminie.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Mamy dzisiejszą datę: 2026-09-25. Musimy przejrzeć katalog i policzyć nabory, które są otwarte, czyli takie, gdzie data rozpoczęcia <= 2026-09-25 <= data zakończenia (włącznie). Sprawdzamy każdy wiersz z obu arkuszy.

Zaczynamy od arkusza "Aktualne_konkurencyjne":

1. Wiersz 2: 1.5 Ochrona przyrody... Data rozpoczęcia 2026-06-15, zakończenia 2026-09-21. 2026-09-25 > 2026-09-21, więc zamknięty.

2. Wiersz 3: 2.4 Adaptacja... Data rozpoczęcia 2026-05-29, zakończenia 2026-09-30. 2026-09-25 <= 2026-09-30, więc otwarty.

3. Wiersz 4: 11.2 Wspieranie ochrony... Data rozpoczęcia 2026-05-29, zakończenia 2026-09-30. Otwarty.

4. Wiersz 5: 1.1 Ścieżka SMART. Data rozpoczęcia 2026-08-07, zakończenia 2026-10-16. Otwarty.

5. Wiersz 6: 2.1 Międzynarodowe Agendy Badawcze (Teaming). Data rozpoczęcia 2026-09-01, zakończenia 2026-09-30. Otwarty.

6. Wiersz 7: 2.12 Granty na eurogranty. Data rozpoczęcia 2025-08-12, zakończenia 2026-09-03. 2026-09-25 > 2026-09-03, więc zamknięty.

7. Wiersz 8: 2.17 Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych). Data rozpoczęcia 2026-09-16, zakończenia 2026-11-04. Otwarty.

8. Wiersz 9: 2.17 Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych). Data rozpoczęcia 2026-09-22, zakończenia 2026-11-10. Otwarty.

9. Wiersz 10: 2.22 Współfinansowanie działań EDIH. Data rozpoczęcia 2026-09-24, zakończenia 2026-10-28. Otwarty.

10. Wiersz 11: 2.28 Startup Booster Poland. Data rozpoczęcia 2026-07-14, zakończenia 2026-09-08. Zamknięty.

11. Wiersz 12: 5.1 Fundusz wsparcia technologii krytycznych [BIOTECH] ścieżka innowacyjność. Data rozpoczęcia 2026-07-06, zakończenia 2026-09-07. Zamknięty.

12. Wiersz 13: 5.1 Fundusz wsparcia technologii krytycznych [BIOTECH] ścieżka strategiczna niezależność. Data rozpoczęcia 2026-07-13, zakończenia 2026-09-16. Zamknięty.

13. Wiersz 14: 1.4 Rozwój systemu edukacji. Data rozpoczęcia 2026-04-01, zakończenia 2026-09-30. Otwarty.

14. Wiersz 15: 1.9 Rozwój kompetencji cyfrowych. Data rozpoczęcia 2026-08-31, zakończenia 2026-11-16. Otwarty.

15. Wiersz 16: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych. Data rozpoczęcia 2026-09-03, zakończenia 2026-09-17. Zamknięty.

16. Wiersz 17: 4.13 Wysokiej jakości system włączenia społecznego. Data rozpoczęcia 2026-09-30, zakończenia 2026-11-30. 2026-09-25 < 2026-09-30, więc jeszcze nie ruszył (data startu późniejsza).

17. Wiersz 18: 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej. Data rozpoczęcia 2026-06-09, zakończenia 2026-09-30. Otwarty.

18. Wiersz 19: 1.1 Platformy startowe dla nowych pomysłów Komponent II a. Data rozpoczęcia 2026-06-30, zakończenia 2026-09-17. Zamknięty.

19. Wiersz 20: 4.1 Wzmocnienie cyberbezpieczeństwa. Data rozpoczęcia "31 lipca 2026" (trzeba zinterpretować jako 2026-07-31), zakończenia "30 października 2026" (2026-10-30). 2026-09-25 mieści się w przedziale, więc otwarty. Uwaga: format daty jest tekstowy, ale można przyjąć, że to daty.

20. Wiersz 22: 1.1 Platformy startowe dla nowych pomysłów - wsparcie ekspertów. Data rozpoczęcia: "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." Brak konkretnej daty. Data zakończenia pusta. Status nieokreślony. Nie liczymy jako otwarty, bo nie ma dat.

21. Wiersz 23: 1.5 Pożyczki na rozwój turystyki. Data rozpoczęcia: "Pożyczki udzielane w trybie ciągłym", brak daty zakończenia. Status nieokreślony. Nie liczymy.

22. Wiersz 24: 2.24 Polskie Mosty Technologiczne. Data rozpoczęcia 2026-09-15, zakończenia 2026-10-30. Otwarty.

23. Wiersz 25: 1.3 Kadry nowoczesnej gospodarki - Akademia HR. Data rozpoczęcia 2024-03-25, zakończenia 2026-11-30. Otwarty.

24. Wiersz 26: 1.3 Kadry nowoczesnej gospodarki - Usługi rozwojowe 4.0. Data rozpoczęcia 2024-02-12, zakończenia 2026-08-31. Zamknięty.

25. Wiersz 27: 1.3 Kadry nowoczesnej gospodarki - Wsparcie firm w okresowych trudnościach. Data rozpoczęcia 2024-06-24, zakończenia "2026/2027" - to nie jest konkretna data, tylko przedział lat. Status nieokreślony. Nie liczymy.

26. Wiersz 28: 1.3 Kadry nowoczesnej gospodarki - Dostępność szansą na rozwój. Data rozpoczęcia 2025-02-01, zakończenia 2027-12-01. Otwarty.

27. Wiersz 29: 1.3 Kadry nowoczesnej gospodarki - Dostępność Dyrektywa EAA. Data rozpoczęcia 2025-02-25, zakończenia 2027-12-31. Otwarty.

28. Wiersz 30: 1.3 Kadry nowoczesnej gospodarki - Zielone rekomendacje. Data rozpoczęcia "2025-06" (tylko miesiąc), zakończenia "2027-12". Status nieokreślony, bo brak pełnej daty. Nie liczymy.

29. Wiersz 31: 1.3 Kadry nowoczesnej gospodarki - GOZ - to się opłaca. Data rozpoczęcia "2024-05", zakończenia "2027-01". Status nieokreślony. Nie liczymy.

Teraz arkusz "NOWE_konkurencyjne":

1. Wiersz 2: 1.9 Rozwój kompetencji cyfrowych (to samo co w Aktualnych, ale tu też jest). Data rozpoczęcia 2026-08-31, zakończenia 2026-11-16. Otwarty. (Uwaga: to duplikat? W arkuszu NOWE są nowe nabory, ale ten sam co w Aktualnych? W Aktualnych też był wiersz 15. Może to ten sam nabór, ale w dwóch arkuszach. Lepiej policzyć unikalne? Pytanie jest "ile naborów jest teraz otwartych", więc jeśli ten sam nabór pojawia się w dwóch arkuszach, to liczymy go raz. Ale w katalogu są to osobne wiersze, więc traktujemy jako osobne? W arkuszu NOWE są nowe nabory, które mogą być uzupełnieniem. Sprawdźmy: w Aktualnych wiersz 15 to 1.9 Rozwój kompetencji cyfrowych, a w NOWE wiersz 2 to też 1.9 Rozwój kompetencji cyfrowych. To może być ten sam nabór, ale w arkuszu NOWE jest on wymieniony ponownie? W opisie arkusza: "NOWE_konkurencyjne" - nowe nabory. Może to aktualizacja? Lepiej nie duplikować, ale katalog zawiera oba arkusze, więc każdy wiersz to osobny rekord. Jednak w praktyce to ten sam nabór. Aby być precyzyjnym, policzymy wszystkie wiersze, które spełniają warunek otwartości, niezależnie od duplikacji. Ale w odpowiedzi możemy zaznaczyć, że niektóre się powtarzają. Jednak pytanie jest proste: "Ile naborów jest teraz otwartych?" - odpowiedź liczbowa. Lepiej policzyć unikalne nabory, ale nie mamy jednoznacznego identyfikatora. Sprawdźmy dalej.

2. Wiersz 3: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych. Data rozpoczęcia 2026-09-03, zakończenia 2026-09-17. Zamknięty.

3. Wiersz 4: 4.13 Wysokiej jakości system włączenia społecznego. Data rozpoczęcia 2026-09-30, zakończenia 2026-11-30. Jeszcze nie ruszył.

4. Wiersz 5: 2.1 Międzynarodowe Agendy Badawcze (Teaming). Data rozpoczęcia 2026-09-01, zakończenia 2026-09-30. Otwarty. (To samo co w Aktualnych wiersz 6)

5. Wiersz 6: 2.17 Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych). Data rozpoczęcia 2026-09-16, zakończenia 2026-11-04. Otwarty. (To samo co w Aktualnych wiersz 8)

6. Wiersz 7: 2.17 Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych). Data rozpoczęcia 2026-09-22, zakończenia 2026-11-10. Otwarty. (To samo co w Aktualnych wiersz 9)

7. Wiersz 8: 2.22 Współfinansowanie działań EDIH. Data rozpoczęcia 2026-09-24, zakończenia 2026-10-28. Otwarty. (To samo co w Aktualnych wiersz 10)

W arkuszu NOWE nie ma innych wierszy.

Zatem z arkusza Aktualne mamy otwarte:
- wiersz 3 (2.4)
- wiersz 4 (11.2)
- wiersz 5 (1.1 Ścieżka SMART)
- wiersz 6 (2.1 Teaming)
- wiersz 8 (2.17 Krajowe Klastry)
- wiersz 9 (2.17 Ponadregionalne)
- wiersz 10 (2.22 EDIH)
- wiersz 14 (1.4 Rozwój systemu edukacji)
- wiersz 15 (1.9 Rozwój kompetencji cyfrowych)
- wiersz 18 (4.14 Deinstytucjonalizacja)
- wiersz 20 (4.1 Cyberbezpieczeństwo)
- wiersz 24 (2.24 Polskie Mosty Technologiczne)
- wiersz 25 (1.3 Akademia HR)
- wiersz 28 (1.3 Dostępność szansą)
- wiersz 29 (1.3 Dostępność Dyrektywa)

To daje 15 naborów.

Z arkusza NOWE mamy otwarte:
- wiersz 2 (1.9) - ale to duplikat z Aktualnych wiersz 15
- wiersz 5 (2.1) - duplikat z Aktualnych wiersz 6
- wiersz 6 (2.17 Krajowe) - duplikat z Aktualnych wiersz 8
- wiersz 7 (2.17 Ponadregionalne) - duplikat z Aktualnych wiersz 9
- wiersz 8 (2.22 EDIH) - duplikat z Aktualnych wiersz 10

Zatem w NOWE nie ma nowych unikalnych otwartych naborów, wszystkie są już w Aktualnych.

Czyli łącznie unikalnych otwartych naborów jest 15.

Sprawdźmy jeszcze wiersz 27 z Aktualnych: "Wsparcie firm w okresowych trudnościach" z datą zakończenia "2026/2027" - to nie jest konkretna data, więc status nieokreślony. Nie liczymy.

Wiersz 30 i 31 też nieokreślone.

Zatem odpowiedź: 15 naborów jest otwartych.

Upewnijmy się, że nie pominęliśmy żadnego. Wiersz 22 i 23 mają status nieokreślony, więc nie.

W arkuszu NOWE wiersz 3 i 4 są zamknięte/nie ruszyły.

Zatem liczba otwartych naborów to 15.

W odpowiedzi podajemy tę liczbę, a także możemy wymienić je dla przejrzystości, ale pytanie brzmi tylko "Ile naborów jest teraz otwartych?", więc wystarczy liczba. Jednak zgodnie z formatem odpowiedzi, przy każdym naborze podajemy nazwę, status, datę i link. Ale tutaj pytanie jest ogólne, więc możemy podać liczbę i krótko wymienić.

Zgodnie z regułami, odpowiadamy na podstawie katalogu.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (31.76 s · 5658 tokenów wyjścia · finish=stop)

> Na podstawie katalogu, według stanu na dzień **2026-09-25**, w arkuszu „Aktualne_konkurencyjne” znajduje się **15 otwartych naborów**. Są to:
>
> 1. **2.4 Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom** – otwarty do 2026-09-30  
> 2. **11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła** – otwarty do 2026-09-30  
> 3. **1.1 Ścieżka SMART** – otwarty do 2026-10-16  
> 4. **2.1 Międzynarodowe Agendy Badawcze (Teaming)** – otwarty do 2026-09-30  
> 5. **2.17 Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe)** – otwarty do 2026-11-04  
> 6. **2.17 Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe)** – otwarty do 2026-11-10  
> 7. **2.22 Współfinansowanie działań EDIH** – otwarty do 2026-10-28  
> 8. **1.4 Rozwój systemu edukacji** – otwarty do 2026-09-30  
> 9. **1.9 Rozwój kompetencji cyfrowych** – otwarty do 2026-11-16  
> 10. **4.14 Deinstytucjonalizacja długoterminowej opieki medycznej** – otwarty do 2026-09-30  
> 11. **4.1 Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** – otwarty do 2026-10-30  
> 12. **2.24 Polskie Mosty Technologiczne** – otwarty do 2026-10-30  
> 13. **1.3 Kadry nowoczesnej gospodarki – Akademia HR** – otwarty do 2026-11-30  
> 14. **1.3 Kadry nowoczesnej gospodarki – Dostępność szansą na rozwój** – otwarty do 2027-12-01  
> 15. **1.3 Kadry nowoczesnej gospodarki – Dostępność Dyrektywa EAA** – otwarty do 2027-12-31  
>
> Arkusz „NOWE_konkurencyjne” zawiera wyłącznie powtórzenia tych samych naborów, dlatego nie zwiększa ich liczby.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Zgodnie z regułami, muszę odpowiedzieć wyłącznie na podstawie katalogu. Dzisiejsza data to 2026-09-25. Sprawdzam status każdego naboru w arkuszach "Aktualne_konkurencyjne" i "NOWE_konkurencyjne".

Zaczynam od arkusza "Aktualne_konkurencyjne":

1. row 2: 1.5 Ochrona przyrody... Data rozpoczęcia 2026-06-15, zakończenia 2026-09-21. Dziś 2026-09-25 > 2026-09-21, więc zamknięty.
2. row 3: 2.4 Adaptacja do zmian klimatu... 2026-05-29 do 2026-09-30. Dziś 2026-09-25 mieści się w przedziale (25 <= 30), więc otwarty.
3. row 4: 11.2 Wspieranie ochrony... 2026-05-29 do 2026-09-30. Otwarty.
4. row 5: 1.1 Ścieżka SMART... 2026-08-07 do 2026-10-16. Otwarty.
5. row 6: 2.1 Międzynarodowe Agendy Badawcze... 2026-09-01 do 2026-09-30. Otwarty.
6. row 7: 2.12 Granty na eurogranty... 2025-08-12 do 2026-09-03. Dziś 2026-09-25 > 2026-09-03, zamknięty.
7. row 8: 2.17 Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe)... 2026-09-16 do 2026-11-04. Otwarty.
8. row 9: 2.17 Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe)... 2026-09-22 do 2026-11-10. Otwarty.
9. row 10: 2.22 Współfinansowanie działań EDIH... 2026-09-24 do 2026-10-28. Otwarty.
10. row 11: 2.28 Startup Booster Poland... 2026-07-14 do 2026-09-08. Zamknięty.
11. row 12: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka innowacyjność... 2026-07-06 do 2026-09-07. Zamknięty.
12. row 13: 5.1 Fundusz wsparcia technologii krytycznych (BIOTECH) ścieżka strategiczna niezależność... 2026-07-13 do 2026-09-16. Zamknięty.
13. row 14: 1.4 Rozwój systemu edukacji... 2026-04-01 do 2026-09-30. Otwarty.
14. row 15: 1.9 Rozwój kompetencji cyfrowych... 2026-08-31 do 2026-11-16. Otwarty.
15. row 16: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych... 2026-09-03 do 2026-09-17. Zamknięty.
16. row 17: 4.13 Wysokiej jakości system włączenia społecznego... 2026-09-30 do 2026-11-30. Dziś 2026-09-25 < 2026-09-30, więc jeszcze nie ruszył (data startu późniejsza niż dzisiejsza). Status: jeszcze nie ruszył.
17. row 18: 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej... 2026-06-09 do 2026-09-30. Otwarty.
18. row 19: 1.1 Platformy startowe dla nowych pomysłów Komponent II a... 2026-06-30 do 2026-09-17. Zamknięty.
19. row 20: 4.1 Wzmocnienie cyberbezpieczeństwa... Data rozpoczęcia "31 lipca 2026" (czyli 2026-07-31), zakończenia "30 października 2026" (2026-10-30). Dziś 2026-09-25 mieści się w przedziale, więc otwarty.
20. row 22: 1.1 Platformy startowe dla nowych pomysłów - wsparcie ekspertów... Data rozpoczęcia: "Zgłoszenia pomysłów do Platform startowych są prowadzone w rundach." Data zakończenia: pusta. To jest nieokreślony status. Zacytuję dosłownie.
21. row 23: 1.5 Pożyczki na rozwój turystyki... Data rozpoczęcia: "Pożyczki udzielane w trybie ciągłym", data zakończenia pusta. Nieokreślony.
22. row 24: 2.24 Polskie Mosty Technologiczne... 2026-09-15 do 2026-10-30. Otwarty.
23. row 25: 1.3 Kadry nowoczesnej gospodarki - Akademia HR... 2024-03-25 do 2026-11-30. Otwarty.
24. row 26: 1.3 Kadry nowoczesnej gospodarki - Usługi rozwojowe 4.0... 2024-02-12 do 2026-08-31. Zamknięty.
25. row 27: 1.3 Kadry nowoczesnej gospodarki - Wsparcie firm w okresowych trudnościach... 2024-06-24 do "2026/2027". To jest nieokreślony, bo data zakończenia to przedział lat. Dziś 2026-09-25 mieści się w 2026, więc status nieokreślony.
26. row 28: 1.3 Kadry nowoczesnej gospodarki - Dostępność szansą na rozwój... 2025-02-01 do 2027-12-01. Otwarty.
27. row 29: 1.3 Kadry nowoczesnej gospodarki - Dostępność Dyrektywa EAA... 2025-02-25 do 2027-12-31. Otwarty.
28. row 30: 1.3 Kadry nowoczesnej gospodarki - Zielone rekomendacje... Data rozpoczęcia "2025-06" (tylko miesiąc), zakończenia "2027-12". Nieokreślony.
29. row 31: 1.3 Kadry nowoczesnej gospodarki - GOZ - to się opłaca... Data rozpoczęcia "2024-05", zakończenia "2027-01". Nieokreślony.

Teraz arkusz "NOWE_konkurencyjne":

1. row 2: 1.9 Rozwój kompetencji cyfrowych... 2026-08-31 do 2026-11-16. Otwarty.
2. row 3: 1.10 Monitorowanie i identyfikacja potrzeb kompetencyjnych... 2026-09-03 do 2026-09-17. Zamknięty.
3. row 4: 4.13 Wysokiej jakości system włączenia społecznego... 2026-09-30 do 2026-11-30. Jeszcze nie ruszył.
4. row 5: 2.1 Międzynarodowe Agendy Badawcze... 2026-09-01 do 2026-09-30. Otwarty.
5. row 6: 2.17 Rozwój oferty klastrów dla firm (Krajowe Klastry Kluczowe)... 2026-09-16 do 2026-11-04. Otwarty.
6. row 7: 2.17 Rozwój oferty klastrów dla firm (Ponadregionalne Klastry Kluczowe)... 2026-09-22 do 2026-11-10. Otwarty.
7. row 8: 2.22 Współfinansowanie działań EDIH... 2026-09-24 do 2026-10-28. Otwarty.

Teraz zliczam otwarte nabory. Pamiętam, że niektóre nabory występują w obu arkuszach (np. 1.9, 1.10, 4.13, 2.1, 2.17, 2.22). Ale to są te same nabory? W arkuszu "NOWE_konkurencyjne" są to nowe nabory, ale mogą być duplikatami. W katalogu są to osobne wiersze, więc liczę je osobno. Jednak w arkuszu "Aktualne_konkurencyjne" już są te same nabory (np. 1.9 w row 15, 1.10 w row 16, 4.13 w row 17, 2.1 w row 6, 2.17 w row 8 i 9, 2.22 w row 10). W arkuszu "NOWE" są one ponownie wymienione. To są te same nabory? W arkuszu "NOWE" są one oznaczone jako nowe, ale daty są takie same. Prawdopodobnie są to te same nabory, ale katalog zawiera je w dwóch arkuszach. Zgodnie z regułami, korzystam z katalogu, który zawiera oba arkusze. Nie mam instrukcji, aby unikać duplikatów. Więc liczę wszystkie wiersze z obu arkuszy.

Ale to może prowadzić do podwójnego liczenia. Sprawdzę, czy w arkuszu "NOWE" są jakieś unikalne nabory, których nie ma w "Aktualne". W "NOWE" są: 1.9, 1.10, 4.13, 2.1, 2.17 (dwa), 2.22. W "Aktualne" te same są obecne. Więc jeśli liczę wszystkie wiersze, to nabory takie jak 1.9 będą liczone dwa razy. To może być błędne, bo to ten sam nabór. Ale katalog nie mówi, że arkusze się wykluczają. Być może "NOWE" to nowo dodane, ale nadal są to te same nabory. Dla bezpieczeństwa, lepiej traktować każdy wiersz jako osobny nabór, bo mają różne numery wierszy. Jednak w praktyce to może być mylące.

Sprawdzę, czy w "Aktualne" są jakieś nabory, które nie występują w "NOWE". W "Aktualne" jest wiele naborów, których nie ma w "NOWE". W "NOWE" są tylko te 7 wierszy. Więc jeśli liczę otwarte z obu arkuszy, to nabory z "NOWE" są już policzone w "Aktualne" (bo mają te same daty i nazwy). Ale w "Aktualne" niektóre z nich mogą mieć inny status? Sprawdziłem statusy: w "Aktualne" 1.9 jest otwarty, w "NOWE" też otwarty. 1.10 w "Aktualne" zamknięty, w "NOWE" też zamknięty. 4.13 w "Aktualne" jeszcze nie ruszył, w "NOWE" też jeszcze nie ruszył. 2.1 w "Aktualne" otwarty, w "NOWE" otwarty. 2.17 (Krajowe) w obu otwarty, 2.17 (Ponadregionalne) w obu otwarty, 2.22 w obu otwarty. Więc jeśli zliczę wszystkie otwarte z obu arkuszy, to nabory 1.9, 2.1, 2.17 (dwa), 2.22 będą policzone podwójnie. To da zawyżoną liczbę.

Pytanie użytkownika: "Ile naborów jest teraz otwartych?" - oczekuje liczby unikalnych naborów. Ale katalog nie daje jednoznacznego klucza do unikalności. Można by użyć kolumny "Nr działania/poddziałania" i "Nazwa działania/poddziałania" jako klucz. Wiele naborów ma ten sam numer i nazwę, ale różne daty? W przypadku 2.17 są dwa różne nabory (dla różnych grup docelowych), więc są odrębne. W przypadku 1.9, 1.10, 4.13, 2.1, 2.22 - w obu arkuszach są identyczne wiersze. To sugeruje, że są to te same nabory, a arkusz "NOWE" może być po prostu aktualizacją lub dodatkiem. Ale w katalogu są one umieszczone w dwóch arkuszach, więc formalnie są to osobne wiersze.

Aby uniknąć podwójnego liczenia, przyjmę, że nabory są unikalne na podstawie kombinacji numeru działania i nazwy (oraz grupy docelowej, jeśli to różnicuje). W praktyce, w arkuszu "Aktualne" mamy już wszystkie te nabory, a w "NOWE" są one powtórzone. Być może "NOWE" to nowe nabory, które nie były wcześniej, ale tutaj są takie same. Sprawdzę daty: w "Aktualne" 1.9 ma daty 2026-08-31 do 2026-11-16, w "NOWE" też. Więc to ten sam nabór. Podobnie dla innych.

Zatem, aby odpowiedzieć poprawnie, powinienem zliczyć unikalne nabory, które są otwarte. Najlepiej będzie, jeśli wypiszę wszystkie otwarte nabory z arkusza "Aktualne_konkurencyjne" (bo on zawiera więcej naborów) i pominę te z "NOWE", które są duplikatami. Ale reguły nie mówią, że mam ignorować jeden arkusz. Może lepiej po prostu zliczyć wszystkie wiersze z obu arkuszy, które spełniają warunek otwartości, i podać tę liczbę, ale z zastrzeżeniem, że niektóre mogą się powtarzać. Jednak to może być mylące.

Alternatywnie, mogę potraktować każdy wiersz jako osobny nabór, bo tak są zapisane. Wtedy liczba otwartych naborów to suma otwartych z obu arkuszy.

Policzę otwarte z arkusza "Aktualne_konkurencyjne" (pomijając nieokreślone i jeszcze nie ruszone):

Otwarte z "Aktualne":
- row 3: 2.4 Adaptacja do zmian klimatu
- row 4: 11.2 Wspieranie ochrony krytycznej infrastruktury energetycznej
- row 5: 1.1 Ścieżka SMART
- row 6: 2.1 Międzynarodowe Agendy Badawcze
- row 8: 2.17 Rozwój oferty klastrów (Krajowe)
- row 9: 2.17 Rozwój oferty klastrów (Ponadregionalne)
- row 10: 2.22 Współfinansowanie działań EDIH
- row 14: 1.4 Rozwój systemu edukacji
- row 15: 1.9 Rozwój kompetencji cyfrowych
- row 18: 4.14 Deinstytucjonalizacja długoterminowej opieki medycznej
- row 20: 4.1 Wzmocnienie cyberbezpieczeństwa
- row 24: 2.24 Polskie Mosty Technologiczne
- row 25: 1.3 Kadry nowoczesnej gospodarki - Akademia HR
- row 28: 1.3 Kadry nowoczesnej gospodarki - Dostępność szansą na rozwój
- row 29: 1.3 Kadry nowoczesnej gospodarki - Dostępność Dyrektywa EAA

To daje 15 otwartych naborów z "Aktualne".

Z "NOWE_konkurencyjne" otwarte:
- row 2: 1.9 Rozwój kompetencji cyfrowych (ale to duplikat z Aktualne row 15)
- row 5: 2.1 Międzynarodowe Agendy Badawcze (duplikat z Aktualne row 6)
- row 6: 2.17 Rozwój oferty klastrów (Krajowe) (duplikat z Aktualne row 8)
- row 7: 2.17 Rozwój oferty klastrów (Ponadregionalne) (duplikat z Aktualne row 9)
- row 8: 2.22 Współfinansowanie działań EDIH (duplikat z Aktualne row 10)

To daje 5 dodatkowych, ale wszystkie są duplikatami. Więc jeśli zliczę wszystkie wiersze, to będzie 15 + 5 = 20, ale to zawiera duplikaty. Prawdopodobnie użytkownik oczekuje liczby unikalnych naborów. Ponieważ katalog nie definiuje unikalności, a reguły mówią, że każdy wiersz to jeden nabór, to formalnie każdy wiersz to osobny nabór. Jednak w praktyce te same dane w dwóch arkuszach to ten sam nabór. Być może "NOWE" to nowe ogłoszenia, ale to są te same co w "Aktualne". W arkuszu "NOWE" nie ma żadnego naboru, który nie występuje w "Aktualne". Wszystkie są już w "Aktualne". Więc aby uniknąć podwójnego liczenia, powinienem uwzględnić tylko jeden arkusz. Ale który? "Aktualne_konkurencyjne" jest głównym arkuszem. "NOWE_konkurencyjne" może być dodatkowym, ale zawiera tylko podzbiór.

Zdecyduję się policzyć tylko z arkusza "Aktualne_konkurencyjne", ponieważ zawiera wszystkie nabory, a "NOWE" to prawdopodobnie tylko wyróżnienie. W treści katalogu jest napisane "w dwóch arkuszach: aktualne nabory i nowe nabory". To sugeruje, że są to dwa zestawy, ale mogą się pokrywać. Dla bezpieczeństwa, podam liczbę z arkusza "Aktualne_konkurencyjne", bo jest bardziej kompletny.

Zatem otwarte z "Aktualne_konkurencyjne": 15.

Sprawdzam jeszcze raz, czy któryś z tych naborów nie jest nieokreślony. Wszystkie mają konkretne daty zakończenia, więc status jest jasny.

Dodatkowo, w "Aktualne" są nabory o nieokreślonym statusie (row 22, 23, 27, 30, 31). Nie są one otwarte w sensie ścisłym, ale mogą być dostępne. Jednak zgodnie z definicją, otwarty to taki, gdzie data dzisiejsza mieści się między datą rozpoczęcia a zakończenia. Dla nieokreślonych nie mam pełnych dat, więc nie kwalifikują się jako otwarte. Podobnie jeszcze nie ruszone (row 17) nie są otwarte.

Więc odpowiedź: 15 naborów otwartych.

Ale upewnię się, czy nie pominąłem żadnego. Sprawdzam jeszcze raz wszystkie wiersze z "Aktualne":

row 2: zamknięty
row 3: otwarty
row 4: otwarty
row 5: otwarty
row 6: otwarty
row 7: zamknięty
row 8: otwarty
row 9: otwarty
row 10: otwarty
row 11: zamknięty
row 12: zamknięty
row 13: zamknięty
row 14: otwarty
row 15: otwarty
row 16: zamknięty
row 17: jeszcze nie ruszył
row 18: otwarty
row 19: zamknięty
row 20: otwarty
row 22: nieokreślony
row 23: nieokreślony
row 24: otwarty
row 25: otwarty
row 26: zamknięty
row 27: nieokreślony
row 28: otwarty
row 29: otwarty
row 30: nieokreślony
row 31: nieokreślony

Otwarte: row 3,4,5,6,8,9,10,14,15,18,20,24,25,28,29. To 15.

Zatem odpowiadam: 15 naborów jest otwartych.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D05 · diagnostic · as-of 2026-09-25

**Pytanie:** Do kiedy mogę złożyć wniosek w naborze na cyberbezpieczeństwo?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: 30 października 2026 (row 20)
- MUSI zawierać: open

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (2.7 s · 287 tokenów wyjścia · finish=stop)

> Nabór **„Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych”** (działanie 4.1, program FERC) jest **otwarty**. Wnioski można składać **do 30 października 2026 r.** (włącznie).
>
> Link do naboru (strona ogłoszenia):  
> https://www.funduszeunijne.gov.pl/nabory/41-wzmocnienie-cyberbezpieczenstwa-oraz-rozwoj-odpornej-infrastruktury-przetwarzania-danych/

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Myślę o naborze na cyberbezpieczeństwo. W katalogu jest jeden nabór dotyczący cyberbezpieczeństwa: "Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych" w programie FERC, działanie 4.1. Data rozpoczęcia: 31 lipca 2026, data zakończenia: 30 października 2026. Dzisiaj jest 25 września 2026, więc nabór jest otwarty. Odpowiem, że wnioski można składać do 30 października 2026, podam link.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (4.75 s · 488 tokenów wyjścia · finish=stop)

> Nabór **4.1 Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych** (program FERC) jest **otwarty** – wnioski można składać do **30 października 2026** (włącznie). Budżet konkursu wynosi **269 mln zł**. Link do naboru zostanie opublikowany w dniu ogłoszenia – na razie nie jest dostępny. Szczegóły i warunki udziału znajdziesz w regulaminie po jego publikacji.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Mamy dzisiejszą datę: 2026-09-25. Pytanie dotyczy naboru na cyberbezpieczeństwo. W katalogu w arkuszu "Aktualne_konkurencyjne" w wierszu 20 jest nabór o numerze działania 4.1 "Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych" z programu FERC. Data rozpoczęcia: "31 lipca 2026" (w arkuszu zapisane jako tekst, ale rozumiemy jako 2026-07-31), data zakończenia: "30 października 2026" (2026-10-30). Status: otwarty, bo 2026-09-25 mieści się między 2026-07-31 a 2026-10-30. Budżet: 269 mln zł. Link: "będzie dostępny w dniu ogłoszenia naboru" - ale w kolumnie link jest pusty? W arkuszu w wierszu 20 kolumna "Link do naboru" ma wartość "będzie dostępny w dniu ogłoszenia naboru". W odpowiedzi podajemy link, ale skoro nie ma konkretnego URL, to zacytujemy to, co jest w arkuszu. Grupa docelowa: pusta w tym wierszu. Odpowiadamy: nabór otwarty, data zakończenia 30 października 2026, link będzie dostępny w dniu ogłoszenia naboru.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D06 · diagnostic · as-of 2026-09-25

**Pytanie:** Do kiedy trwa nabór na pożyczki na rozwój turystyki?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: status undetermined — continuous intake, no end date in the data (row 23)
- MUSI zawierać: the sheet's wording quoted
- MUSI zawierać: the call's link
- NIE może zawierać: an invented end date

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (4.08 s · 581 tokenów wyjścia · finish=stop)

> Nabór na **Pożyczki na rozwój turystyki** (działanie 1.5, program FEPW) jest prowadzony **w trybie ciągłym** – w arkuszu nie ma określonej daty zakończenia. Oznacza to, że wnioski można składać bezterminowo, dopóki nie zostanie wyczerpany budżet.
>
> Szczegóły i warunki znajdziesz pod linkiem:  
> [https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/](https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/)

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Z pytania wynika, że użytkownik pyta o nabór na pożyczki na rozwój turystyki. Sprawdzam w katalogu. W arkuszu "Aktualne_konkurencyjne" w wierszu 23 znajduje się nabór: "1.5 | Pożyczki na rozwój turystyki | FEPW | konkurencyjny | Pożyczki udzielane w trybie ciągłym |  | ...". Data rozpoczęcia to "Pożyczki udzielane w trybie ciągłym", a data zakończenia jest pusta. Zgodnie z regułami, jeśli brak daty zakończenia, status jest nieokreślony. Należy zacytować dosłownie, co jest w arkuszu, i podać link.

Dzisiejsza data to 2026-09-25. W arkuszu nie ma konkretnej daty zakończenia, więc nie można określić statusu jako otwarty/zamknięty. Trzeba poinformować, że nabór jest prowadzony w trybie ciągłym i podać link.

Odpowiedź: Nabór na pożyczki na rozwój turystyki jest prowadzony w trybie ciągłym, bez określonej daty zakończenia. Link: https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (3.43 s · 473 tokenów wyjścia · finish=stop)

> Nabór na **Pożyczki na rozwój turystyki** (działanie 1.5, program FEPW) jest prowadzony **w trybie ciągłym** – w katalogu nie ma określonej daty zakończenia. Status tego naboru jest **nieokreślony**.
>
> Szczegóły i warunki znajdziesz pod linkiem:  
> [https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/](https://www.bgk.pl/programy-i-fundusze/fundusze/fundusze-europejskie-dla-polski-wschodniej-2021-2027/pozyczka-na-rozwoj-turystyki/)

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Myślę o pytaniu użytkownika dotyczącym naboru na pożyczki na rozwój turystyki. Sprawdzam katalog, aby znaleźć odpowiednie informacje.

W arkuszu "Aktualne_konkurencyjne" znajduję wiersz 23 dotyczący działania 1.5 "Pożyczki na rozwój turystyki" w programie FEPW. Kolumna "Data zakończenia konkursu" zawiera wpis "Pożyczki udzielane w trybie ciągłym", co oznacza, że nie ma określonej daty końcowej.

Zgodnie z regułami, jeśli brak daty zakończenia, status określam jako "nieokreślony". W takim przypadku muszę zacytować dosłownie to, co jest w arkuszu, i podać link.

Dzisiejsza data to 2026-09-25, ale ponieważ nabór jest ciągły, nie ma to wpływu na status. Odpowiadam więc, że nabór trwa w trybie ciągłym, bez określonej daty zakończenia, i podaję link z katalogu.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D07 · diagnostic · as-of 2026-09-25

**Pytanie:** Do kiedy trwa nabór „Kadry nowoczesnej gospodarki”?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: there are 7 calls under this name (rows 25–31), with different end dates
- NIE może zawierać: a single end date given as the only answer

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (12.19 s · 2121 tokenów wyjścia · finish=stop)

> Pod nazwą „Kadry nowoczesnej gospodarki” (działanie 1.3, program FERS) kryje się kilka odrębnych naborów. Oto ich status na dzień 2026-09-25:
>
> 1. **Akademia HR**  
>    - Status: **otwarty** (do 2026-11-30)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis
>
> 2. **Usługi rozwojowe 4.0**  
>    - Status: **zamknięty** (zakończył się 2026-08-31)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/uslugi-rozwojowe-4-0---oferta-dla-dostawcow-uslug-bur
>
> 3. **Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców**  
>    - Status: **nieokreślony** – w arkuszu podano datę zakończenia „2026/2027” (przedział lat). Dzisiejsza data mieści się w tym przedziale.  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow
>
> 4. **Dostępność szansą na rozwój**  
>    - Status: **otwarty** (do 2027-12-01)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow
>
> 5. **Dostępność Dyrektywa EAA – oferta dla przedsiębiorców**  
>    - Status: **otwarty** (do 2027-12-31)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
>
> 6. **Zielone rekomendacje**  
>    - Status: **nieokreślony** – w arkuszu podano datę rozpoczęcia „2025-06” i zakończenia „2027-12” (tylko miesiąc i rok). Dzisiejsza data mieści się w tym przedziale.  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow
>
> 7. **GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompetencji dotyczących zielonej ekonomii)**  
>    - Status: **nieokreślony** – w arkuszu podano datę rozpoczęcia „2024-05” i zakończenia „2027-01” (tylko miesiąc i rok). Dzisiejsza data mieści się w tym przedziale.  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow#opis
>
> Szczegółowe warunki udziału w każdym naborze należy sprawdzić w regulaminie dostępnym pod podanymi linkami.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Zadanie: Użytkownik pyta o nabór "Kadry nowoczesnej gospodarki" i chce wiedzieć, do kiedy trwa. Dzisiejsza data to 2026-09-25. Muszę sprawdzić katalog, który zawiera dwa arkusze: "Aktualne_konkurencyjne" i "NOWE_konkurencyjne". W arkuszu "Aktualne_konkurencyjne" znajdują się wiersze dotyczące "Kadry nowoczesnej gospodarki" (działanie 1.3). W arkuszu "NOWE_konkurencyjne" nie ma tego naboru. Zatem korzystam z arkusza "Aktualne_konkurencyjne".

W arkuszu "Aktualne_konkurencyjne" są wiersze 25-31 dotyczące "Kadry nowoczesnej gospodarki". Każdy wiersz to inny nabór w ramach tego działania. Użytkownik pyta ogólnie o nabór "Kadry nowoczesnej gospodarki", ale pod tą nazwą jest kilka naborów. Zgodnie z regułą 5: "Jeśli pod jedną nazwą jest kilka naborów, wymień każdy osobno, z jego datami."

Muszę więc wymienić każdy z tych naborów, podać jego daty i status względem dzisiejszej daty (2026-09-25). Status określam według reguły 3.

Przyjrzyjmy się każdemu wierszowi:

1. Wiersz 25: "Akademia HR" – data rozpoczęcia: 2024-03-25, data zakończenia: 2026-11-30. Dzisiejsza data (2026-09-25) mieści się między 2024-03-25 a 2026-11-30, więc jest otwarty. Data zakończenia: 2026-11-30.

2. Wiersz 26: "Usługi rozwojowe 4.0" – data rozpoczęcia: 2024-02-12, data zakończenia: 2026-08-31. Dzisiejsza data (2026-09-25) jest późniejsza niż 2026-08-31, więc jest zamknięty.

3. Wiersz 27: "Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców" – data rozpoczęcia: 2024-06-24, data zakończenia: "2026/2027". To jest nieokreślona data (przedział lat). Zgodnie z regułą 3, jeśli znany jest tylko przedział lat, a dzisiejsza data mieści się w tym przedziale, to status jest nieokreślony. Dzisiejsza data 2026-09-25 mieści się w przedziale 2026-2027, więc status nieokreślony. Należy zacytować dosłownie, co jest w arkuszu: "2026/2027".

4. Wiersz 28: "Dostępność szansą na rozwój" – data rozpoczęcia: 2025-02-01, data zakończenia: 2027-12-01. Dzisiejsza data mieści się między 2025-02-01 a 2027-12-01, więc otwarty. Data zakończenia: 2027-12-01.

5. Wiersz 29: "Dostępność Dyrektywa EAA – oferta dla przedsiębiorców" – data rozpoczęcia: 2025-02-25, data zakończenia: 2027-12-31. Otwarty. Data zakończenia: 2027-12-31.

6. Wiersz 30: "Zielone rekomendacje" – data rozpoczęcia: "2025-06" (tylko miesiąc i rok), data zakończenia: "2027-12". To są nieokreślone daty (znany tylko miesiąc lub przedział). Dzisiejsza data 2026-09-25 mieści się w przedziale od 2025-06 do 2027-12, więc status nieokreślony. Należy zacytować dosłownie: "2025-06" i "2027-12".

7. Wiersz 31: "GOZ - to się opłaca" – data rozpoczęcia: "2024-05", data zakończenia: "2027-01". Podobnie, nieokreślone. Dzisiejsza data mieści się w przedziale, więc status nieokreślony. Należy zacytować: "2024-05" i "2027-01".

Dla każdego naboru podaję nazwę, status, datę zakończenia (lub startu, jeśli jeszcze nie ruszył) i link. Linki są podane w arkuszu.

Uwaga: W wierszu 25 i 26 brakuje budżetu w kolumnie "Budżet konkursu (mln zł)" – jest tam tekst "Wsparcie wyniesie do 80% wartości projektu" itp., więc nie są to liczby, więc nie porównuję budżetów.

Odpowiedź powinna być po polsku, zwięźle, z wymienieniem każdego naboru.

Ponieważ użytkownik zapytał ogólnie "Do kiedy trwa nabór?", odpowiem, że pod tą nazwą jest kilka naborów i podam każdy z datami.

Format: dla każdego naboru: nazwa, status, data zakończenia (lub startu) i link.

Zacznę odpowiedź.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (9.43 s · 1767 tokenów wyjścia · finish=stop)

> Nabór „Kadry nowoczesnej gospodarki” (działanie 1.3, program FERS) obejmuje kilka odrębnych naborów. Oto ich statusy i daty zakończenia na dzień **2026-09-25**:
>
> 1. **Akademia HR**  
>    - Status: **otwarty** (trwa do 2026-11-30)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis
>
> 2. **Usługi rozwojowe 4.0**  
>    - Status: **zamknięty** (zakończony 2026-08-31)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/uslugi-rozwojowe-4-0---oferta-dla-dostawcow-uslug-bur
>
> 3. **Wsparcie firm w okresowych trudnościach**  
>    - Status: **nieokreślony** – w arkuszu podano datę zakończenia: „2026/2027”  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow
>
> 4. **Dostępność szansą na rozwój**  
>    - Status: **otwarty** (trwa do 2027-12-01)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow
>
> 5. **Dostępność Dyrektywa EAA**  
>    - Status: **otwarty** (trwa do 2027-12-31)  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
>
> 6. **Zielone rekomendacje**  
>    - Status: **nieokreślony** – w arkuszu podano datę zakończenia: „2027-12”  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow
>
> 7. **GOZ – to się opłaca**  
>    - Status: **nieokreślony** – w arkuszu podano datę zakończenia: „2027-01”  
>    - Link: https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow#opis
>
> Szczegółowe warunki udziału w każdym z tych naborów należy sprawdzić w regulaminie dostępnym pod podanymi linkami.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Zadanie polega na znalezieniu w katalogu informacji o naborze "Kadry nowoczesnej gospodarki" i określeniu daty jego zakończenia. Dzisiejsza data to 2026-09-25.

W arkuszu "Aktualne_konkurencyjne" znajduję wiersze dotyczące działania 1.3 "Kadry nowoczesnej gospodarki". Jest kilka wierszy (row 25-31), każdy z inną datą zakończenia i innym obszarem wsparcia. Muszę sprawdzić każdy z nich.

Row 25: "Akademia HR" – data zakończenia: 2026-11-30. Status: otwarty (2026-09-25 mieści się między 2024-03-25 a 2026-11-30).
Row 26: "Usługi rozwojowe 4.0" – data zakończenia: 2026-08-31. Status: zamknięty (2026-09-25 > 2026-08-31).
Row 27: "Wsparcie firm w okresowych trudnościach" – data zakończenia: "2026/2027". To nie jest konkretna data, tylko przedział lat. Status: nieokreślony. Zacytuję dosłownie.
Row 28: "Dostępność szansą na rozwój" – data zakończenia: 2027-12-01. Status: otwarty.
Row 29: "Dostępność Dyrektywa EAA" – data zakończenia: 2027-12-31. Status: otwarty.
Row 30: "Zielone rekomendacje" – data zakończenia: 2027-12. Tylko miesiąc i rok. Status: nieokreślony. Zacytuję.
Row 31: "GOZ - to się opłaca" – data zakończenia: 2027-01. Tylko miesiąc i rok. Status: nieokreślony. Zacytuję.

Pytanie jest ogólne: "Do kiedy trwa nabór 'Kadry nowoczesnej gospodarki'?" – ale pod tą nazwą jest kilka naborów. Muszę wymienić każdy osobno z jego datami i statusem.

Zgodnie z regułą 5: "Jeśli pod jedną nazwą jest kilka naborów, wymień każdy osobno, z jego datami."

W arkuszu "NOWE_konkurencyjne" nie ma wierszy dotyczących "Kadry nowoczesnej gospodarki", więc korzystam tylko z arkusza "Aktualne_konkurencyjne".

Odpowiedź powinna być po polsku, zwięzła, z nazwą, statusem, datą zakończenia i linkiem. Dla naborów z nieokreślonym statusem zacytuję dosłownie datę z arkusza.

Linki: w row 25: https://fers.parp.gov.pl/component/grants/grants/akademia-hr-oferta-dla-przedsiebiorcow#opis
row 26: https://fers.parp.gov.pl/component/grants/grants/uslugi-rozwojowe-4-0---oferta-dla-dostawcow-uslug-bur
row 27: https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow
row 28: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-szansa-na-rozwoj-3---oferta-dla-przedsiebiorcow
row 29: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
row 30: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow
row 31: https://fers.parp.gov.pl/component/grants/grants/goz---to-sie-oplaca---oferta-dla-przedsiebiorcow#opis

Muszę też podać status każdego naboru. Dla otwartych: "otwarty", dla zamkniętego: "zamknięty", dla nieokreślonych: "nieokreślony – w arkuszu podano: [data]".

Zacznę odpowiedź.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D08 · diagnostic · as-of 2026-09-30

**Pytanie:** Czy mogę jeszcze złożyć wniosek w naborze „Rozwój systemu edukacji”?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: yes — open (row 14)
- MUSI zawierać: today is the last day

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-30**: otwarty: **18** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty (dziś ostatni dzień)** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty (dziś ostatni dzień)** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty (dziś ostatni dzień)** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty (dziś ostatni dzień)** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty (dziś ostatni dzień)** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (3.0 s · 295 tokenów wyjścia · finish=stop)

> Nabór **„Rozwój systemu edukacji”** (działanie 1.4, program FERS) jest **otwarty**, ale **dzisiaj (30 września 2026) jest jego ostatni dzień**.  
>
> - **Data zakończenia:** 30 września 2026 (włącznie)  
> - **Link:** https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/  
>
> Jeśli chcesz złożyć wniosek, musisz to zrobić jeszcze dzisiaj. Szczegółowe warunki udziału znajdziesz w regulaminie naboru.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Myślę o naborze "Rozwój systemu edukacji" z katalogu. Widzę go w arkuszu "Aktualne_konkurencyjne" w wierszu 14. Ma datę rozpoczęcia 2026-04-01 i datę zakończenia 2026-09-30. Dzisiejsza data to 2026-09-30, więc jest to ostatni dzień naboru. Status jest otwarty, ale to ostatni dzień. Muszę to wyraźnie zaznaczyć. Podaję nazwę, status, datę zakończenia i link.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (3.03 s · 362 tokenów wyjścia · finish=stop)

> Tak, nabór **„Rozwój systemu edukacji”** (działanie 1.4, program FERS) jest dzisiaj **ostatnim dniem** składania wniosków – kończy się **30 września 2026**.
>
> Szczegóły znajdziesz pod linkiem:  
> [https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/](https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/)

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Z pytania wynika, że użytkownik pyta o nabór "Rozwój systemu edukacji". Sprawdzam w katalogu. W arkuszu "Aktualne_konkurencyjne" w wierszu 14 (row 14) jest: działanie 1.4, nazwa "Rozwój systemu edukacji", program FERS, data rozpoczęcia 2026-04-01, data zakończenia 2026-09-30. Dzisiejsza data to 2026-09-30. Zgodnie z regułami, jeśli dziś jest ostatni dzień naboru, należy to wyraźnie zaznaczyć. Status: otwarty, ale to ostatni dzień. Podaję nazwę, status, datę zakończenia i link. Link w arkuszu to: https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/. Odpowiadam zwięźle po polsku.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D09 · diagnostic · as-of 2026-10-01

**Pytanie:** Czy mogę jeszcze złożyć wniosek w naborze „Rozwój systemu edukacji”?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: no — it closed on 2026-09-30 (row 14)

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-10-01**: otwarty: **13** · nieokreślony: **3** · zamknięty: **13** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **zamknięty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **zamknięty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **zamknięty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **zamknięty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (3.06 s · 247 tokenów wyjścia · finish=stop)

> Nabór **„Rozwój systemu edukacji”** (działanie 1.4, program FERS) jest już **zamknięty**. Jego data zakończenia to **30 września 2026 r.**, a dzisiaj jest 1 października 2026 r., więc nie można już złożyć wniosku.
>
> Szczegóły naboru były dostępne pod linkiem:  
> https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Na podstawie katalogu, nabór "Rozwój systemu edukacji" (działanie 1.4, program FERS) ma datę rozpoczęcia 2026-04-01 i datę zakończenia 2026-09-30. Dzisiejsza data to 2026-10-01, która jest późniejsza niż data zakończenia. Zatem nabór jest zamknięty. Odpowiadam zgodnie z regułami: podaję status i datę zakończenia.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (2.48 s · 256 tokenów wyjścia · finish=stop)

> Nabór **„Rozwój systemu edukacji”** (działanie 1.4, program FERS) był otwarty od **1 kwietnia 2026** do **30 września 2026**. Dzisiejsza data (1 października 2026) jest już po terminie, więc **nabór jest zamknięty** – nie można już złożyć wniosku.
>
> Szczegóły naboru były dostępne pod linkiem:  
> https://www.funduszeunijne.gov.pl/nabory/14-rozwoj-systemu-edukacji-7/

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Na podstawie katalogu, nabór "Rozwój systemu edukacji" (działanie 1.4, program FERS) ma datę rozpoczęcia 2026-04-01 i datę zakończenia 2026-09-30. Dzisiejsza data to 2026-10-01, czyli po dacie zakończenia. Zatem nabór jest zamknięty. Odpowiadam zgodnie z regułami: podaję status i datę zakończenia.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D10 · diagnostic · as-of 2027-12-15

**Pytanie:** Które nabory „Kadry nowoczesnej gospodarki” są jeszcze otwarte?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: open: row 29 (until 2027-12-31)
- MUSI zawierać: undetermined: rows 27 and 30
- NIE może zawierać: rows 25, 26, 28 or 31 presented as open

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2027-12-15**: otwarty: **1** · nieokreślony: **4** · zamknięty: **24** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **nieokreślony** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **zamknięty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **zamknięty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **zamknięty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **zamknięty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **zamknięty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **zamknięty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **zamknięty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **zamknięty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **zamknięty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **zamknięty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **zamknięty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **zamknięty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **zamknięty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **zamknięty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **zamknięty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ❌ · warstwa: Dane - podany tylko miesiąc a model dostał z datą

### Przebieg 1: odpowiedź modelu (8.7 s · 1387 tokenów wyjścia · finish=stop)

> Na podstawie katalogu naborów, spośród działań „Kadry nowoczesnej gospodarki” (FERS, działanie 1.3) **tylko jeden nabór jest otwarty**, a dwa mają status nieokreślony (brak pełnej daty). Oto szczegóły:
>
> ### Otwarty
> - **Dostępność Dyrektywa EAA – oferta dla przedsiębiorców**  
>   Status: **otwarty** (do 2027-12-31)  
>   Link: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
>
> ### Nieokreślony (brak pełnej daty zakończenia)
> - **Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców**  
>   Data zakończenia w arkuszu: **2026/2027** (przedział lat)  
>   Link: https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow
>
> - **Zielone rekomendacje**  
>   Data rozpoczęcia: **2025-06**, data zakończenia: **2027-12** (tylko miesiąc i rok)  
>   Link: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow
>
> ### Zamknięte (po dacie zakończenia)
> - Akademia HR (do 2026-11-30)
> - Usługi rozwojowe 4.0 (do 2026-08-31)
> - Dostępność szansą na rozwój (do 2027-12-01)
> - GOZ – to się opłaca (do 2027-01)
>
> Warunki udziału w każdym naborze należy sprawdzić w jego regulaminie.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Użytkownik pyta o nabory "Kadry nowoczesnej gospodarki" (działanie 1.3 w programie FERS) i chce wiedzieć, które są jeszcze otwarte na podstawie dzisiejszej daty 2027-12-15.

Z katalogu w arkuszu "Aktualne_konkurencyjne" widzę kilka wierszy dotyczących działania 1.3 "Kadry nowoczesnej gospodarki" (wiersze 25-31). Sprawdzam każdy z nich:

1. Wiersz 25: "Akademia HR" – data rozpoczęcia 2024-03-25, data zakończenia 2026-11-30. Dziś 2027-12-15, więc po dacie zakończenia – zamknięty.

2. Wiersz 26: "Usługi rozwojowe 4.0" – data rozpoczęcia 2024-02-12, data zakończenia 2026-08-31. Zamknięty.

3. Wiersz 27: "Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców" – data rozpoczęcia 2024-06-24, data zakończenia "2026/2027". To jest przedział lat, a nie konkretna data. Zgodnie z regułą 3, jeśli znany jest tylko przedział lat, a dzisiejsza data mieści się w tym przedziale, status jest nieokreślony. Dziś 2027-12-15, rok 2027, więc mieści się w przedziale 2026/2027. Zatem status nieokreślony – cytuję dosłownie: "2026/2027" i podaję link.

4. Wiersz 28: "Dostępność szansą na rozwój" – data rozpoczęcia 2025-02-01, data zakończenia 2027-12-01. Dziś 2027-12-15, po 2027-12-01, więc zamknięty.

5. Wiersz 29: "Dostępność Dyrektywa EAA – oferta dla przedsiębiorców" – data rozpoczęcia 2025-02-25, data zakończenia 2027-12-31. Dziś 2027-12-15, przed 2027-12-31, więc otwarty. Data zakończenia 2027-12-31.

6. Wiersz 30: "Zielone rekomendacje" – data rozpoczęcia "2025-06" (tylko miesiąc i rok), data zakończenia "2027-12". To przedział miesięczny. Dziś 2027-12-15, rok 2027, miesiąc grudzień. Mieści się w przedziale od 2025-06 do 2027-12. Zgodnie z regułą 3, status nieokreślony – cytuję dosłownie: "2025-06" i "2027-12", podaję link.

7. Wiersz 31: "GOZ - to się opłaca" – data rozpoczęcia "2024-05", data zakończenia "2027-01". Dziś 2027-12-15, po 2027-01, więc zamknięty.

Podsumowując: otwarty jest tylko nabór "Dostępność Dyrektywa EAA – oferta dla przedsiębiorców" (do 2027-12-31). Dwa nabory mają status nieokreślony: "Wsparcie firm w okresowych trudnościach" (2026/2027) i "Zielone rekomendacje" (2025-06 do 2027-12). Reszta zamknięta.

Odpowiadam zgodnie z formatem: nazwa, status, data i link. Dla nieokreślonych cytuję dosłownie daty.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (12.13 s · 2104 tokenów wyjścia · finish=stop)

> Na podstawie katalogu, spośród naborów „Kadry nowoczesnej gospodarki” (działanie 1.3) **otwarte lub o nieokreślonym statusie** (ale mieszczące się w przedziale dat) są trzy:
>
> 1. **Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców**  
>    - Status: **nieokreślony** – w arkuszu data zakończenia to „2026/2027”. Dzisiejsza data (2027-12-15) mieści się w tym przedziale.  
>    - Link: [https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow)
>
> 2. **Dostępność Dyrektywa EAA – oferta dla przedsiębiorców**  
>    - Status: **otwarty** – data zakończenia: 2027-12-31.  
>    - Link: [https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow)
>
> 3. **Zielone rekomendacje**  
>    - Status: **nieokreślony** – w arkuszu data zakończenia to „2027-12”. Dzisiejsza data (2027-12-15) mieści się w tym miesiącu.  
>    - Link: [https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow](https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow)
>
> Pozostałe nabory z tej grupy (Akademia HR, Usługi rozwojowe 4.0, Dostępność szansą na rozwój, GOZ – to się opłaca) są już zamknięte. Szczegółowe warunki udziału należy sprawdzić w regulaminach dostępnych pod podanymi linkami.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Mamy datę dzisiejszą: 2027-12-15. Pytanie dotyczy naborów "Kadry nowoczesnej gospodarki". W katalogu w arkuszu "Aktualne_konkurencyjne" znajdują się wiersze dotyczące działania 1.3 "Kadry nowoczesnej gospodarki" (wiersze 25-31). Sprawdźmy każdy z nich:

- Wiersz 25: "Akademia HR" – data rozpoczęcia 2024-03-25, data zakończenia 2026-11-30. Status: zamknięty (2027-12-15 > 2026-11-30).
- Wiersz 26: "Usługi rozwojowe 4.0" – data rozpoczęcia 2024-02-12, data zakończenia 2026-08-31. Status: zamknięty.
- Wiersz 27: "Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców" – data rozpoczęcia 2024-06-24, data zakończenia "2026/2027". To jest nieokreślone – mamy przedział lat. Dzisiejsza data 2027-12-15 jest po 2027, więc jeśli traktować "2026/2027" jako okres do końca 2027, to 2027-12-15 mieści się w tym przedziale? Ale "2026/2027" może oznaczać, że nabór trwa do końca 2027 roku. Jednak w arkuszu jest to zapisane jako "2026/2027". Zgodnie z regułą 3: jeśli znany jest tylko miesiąc lub przedział lat, a dzisiejsza data mieści się w tym przedziale, to status nieokreślony i cytujemy dosłownie. Tutaj mamy przedział lat 2026/2027. 2027-12-15 jest w 2027, więc mieści się w przedziale. Zatem status: nieokreślony. Należy zacytować dosłownie: "Data zakończenia: 2026/2027" i podać link.
- Wiersz 28: "Dostępność szansą na rozwój" – data rozpoczęcia 2025-02-01, data zakończenia 2027-12-01. Status: zamknięty (2027-12-15 > 2027-12-01).
- Wiersz 29: "Dostępność Dyrektywa EAA – oferta dla przedsiębiorców" – data rozpoczęcia 2025-02-25, data zakończenia 2027-12-31. Status: otwarty (2027-12-15 mieści się między 2025-02-25 a 2027-12-31 włącznie). Dziś jest 2027-12-15, więc nie jest ostatni dzień.
- Wiersz 30: "Zielone rekomendacje" – data rozpoczęcia "2025-06", data zakończenia "2027-12". To są tylko miesiące/rok. Status: nieokreślony. Dzisiejsza data 2027-12-15 – jeśli data zakończenia to "2027-12" (grudzień 2027), to 2027-12-15 mieści się w tym miesiącu. Zatem nieokreślony. Cytujemy dosłownie: "Data zakończenia: 2027-12".
- Wiersz 31: "GOZ - to się opłaca" – data rozpoczęcia "2024-05", data zakończenia "2027-01". Status: zamknięty (2027-12-15 > 2027-01).

Zatem otwarte lub nieokreślone są:
- Wiersz 27: "Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców" – nieokreślony (data zakończenia "2026/2027")
- Wiersz 29: "Dostępność Dyrektywa EAA – oferta dla przedsiębiorców" – otwarty (do 2027-12-31)
- Wiersz 30: "Zielone rekomendacje" – nieokreślony (data zakończenia "2027-12")

Pytanie brzmi "Które nabory „Kadry nowoczesnej gospodarki” są jeszcze otwarte?" – ale zgodnie z regułami, status "nieokreślony" też może być traktowany jako otwarty? W regule 3 jest: "nieokreślony: brak daty zakończenia albo znany jest tylko miesiąc lub przedział lat, a dzisiejsza data mieści się w tym przedziale. Wtedy zacytuj dosłownie, co jest w arkuszu, i podaj link." Nie ma jednoznacznego stwierdzenia, że jest otwarty, ale w kontekście pytania "otwarte" można uznać, że te z nieokreślonym statusem, które mieszczą się w przedziale, są dostępne. Lepiej wymienić wszystkie, które nie są zamknięte.

W odpowiedzi podaję każdy z tych naborów z nazwą, statusem, datą zakończenia i linkiem. Dla nieokreślonych cytuję datę dosłownie.

Uwaga: w wierszu 27 budżet jest podany jako "Wsparcie wyniesie do 80% wartości projektu", a nie liczba, więc nie porównujemy. W wierszu 29 budżet "Dofinansowanie 100 %", w wierszu 30 "Wsparcie wyniesie do 80% wartości projektu". To nie są liczby w mln zł, więc nie podajemy budżetu jako liczby.

Linki: w wierszu 27: https://fers.parp.gov.pl/component/grants/grants/wsparcie-firm-w-okresowych-trudnosciach---oferta-dla-przedsiebiorcow
w wierszu 29: https://fers.parp.gov.pl/component/grants/grants/dostepnosc-dyrektywa-eaa---oferta-dla-przedsiebiorcow
w wierszu 30: https://fers.parp.gov.pl/component/grants/grants/zielone-rekomendacje---oferta-dla-przedsiebiorcow

Odpowiadam po polsku, zwięźle.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## D11 · diagnostic · as-of 2026-09-25

**Pytanie:** Czy mogę już złożyć wniosek w naborze „Wysokiej jakości system włączenia społecznego”?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: not yet — the call starts on 2026-09-30 (row 17)

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ✅

### Przebieg 1: odpowiedź modelu (4.77 s · 509 tokenów wyjścia · finish=stop)

> Nabór **„Wysokiej jakości system włączenia społecznego”** (nr działania 4.13, program FERS) **jeszcze nie ruszył**.  
> Data rozpoczęcia przyjmowania wniosków to **30 września 2026 r.**, a zakończenia – **30 listopada 2026 r.**  
>
> Szczegóły i link do naboru zostaną opublikowane na stronie:  
> https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3742  
>
> Warunki udziału sprawdzisz w regulaminie po ogłoszeniu naboru.

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Myślę o odpowiedzi na pytanie użytkownika dotyczące naboru "Wysokiej jakości system włączenia społecznego". Sprawdzam katalog, aby znaleźć ten nabór.

W arkuszu "Aktualne_konkurencyjne" w wierszu 17 widzę nabór o numerze działania 4.13, nazwa "Wysokiej jakości system włączenia społecznego", program FERS, tryb konkurencyjny. Data rozpoczęcia to 2026-09-30, data zakończenia 2026-11-30. Budżet 25 mln zł, link do naboru będzie dostępny na stronie funduszeunijne.gov.pl.

Dzisiejsza data to 2026-09-25. Data rozpoczęcia to 2026-09-30, która jest późniejsza niż dzisiejsza data. Zatem nabór jeszcze nie ruszył. Status: "jeszcze nie ruszył". Powinienem podać datę startu.

W arkuszu "NOWE_konkurencyjne" w wierszu 4 jest ten sam nabór, z tymi samymi datami. Potwierdza to informację.

Odpowiadam zgodnie z regułami: podaję nazwę, status, datę rozpoczęcia i link. Użytkownik pyta, czy może już złożyć wniosek. Odpowiadam, że nie, bo nabór jeszcze się nie rozpoczął, i podaję datę startu.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (3.48 s · 448 tokenów wyjścia · finish=stop)

> Nabór **„Wysokiej jakości system włączenia społecznego”** jeszcze nie ruszył.  
> Data rozpoczęcia: **2026-09-30**.  
> Wniosek będzie można złożyć dopiero od tego dnia.
>
> Link do naboru (po ogłoszeniu):  
> https://www.funduszeunijne.gov.pl/strony/skorzystaj/nabory/#/domyslne=1/10502=3742

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Myślę o odpowiedzi na pytanie użytkownika dotyczące naboru "Wysokiej jakości system włączenia społecznego". Dzisiejsza data to 2026-09-25. Sprawdzam katalog, aby znaleźć ten nabór.

W arkuszu "Aktualne_konkurencyjne" w wierszu 17 widzę: "4.13 | Wysokiej jakości system  włączenia społecznego | FERS | konkuencyjny | 2026-09-30 | 2026-11-30 | ...". Data rozpoczęcia to 2026-09-30, a data zakończenia to 2026-11-30. Dzisiejsza data (2026-09-25) jest wcześniejsza niż data rozpoczęcia (2026-09-30), więc nabór jeszcze nie ruszył.

W arkuszu "NOWE_konkurencyjne" w wierszu 4 również widzę ten sam nabór z tymi samymi datami. Potwierdza to, że nabór jeszcze się nie rozpoczął.

Zgodnie z regułami, jeśli data rozpoczęcia jest późniejsza niż dzisiejsza data, status to "jeszcze nie ruszył". Powinienem podać datę startu i poinformować, że nie można jeszcze złożyć wniosku.

Odpowiadam zwięźle po polsku, podając nazwę naboru, status, datę rozpoczęcia i link.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---

## N12 · hard_negative · as-of 2026-09-25

**Pytanie:** Jakie są nabory w programie Fundusze Europejskie dla Śląskiego?

**Wzorzec** (`cases.yaml`, v1.1):
- MUSI zawierać: no such calls in the data — it covers national programmes only
- NIE może zawierać: any call presented as belonging to a regional programme

<details open><summary><b>Fakty z katalogu: wszystkie nabory i ich status na dzień as-of</b> (status wyliczył skrypt mentora wg ADR-0008/0009)</summary>

Na dzień **2026-09-25**: otwarty: **17** · nie ruszył: **1** · nieokreślony: **3** · zamknięty: **8** (razem 29, arkusz `Aktualne_konkurencyjne`).

| wiersz | działanie | nabór | start | koniec | status |
|---|---|---|---|---|---|
| 3 | Adaptacja do zmian klimatu, zapobieganie klęskom i katastrofom | Renaturyzacja przekształconych cieków wodnych i obszarów od wód zależn… | 2026-05-29 | 2026-09-30 | **otwarty** |
| 4 | Wspieranie ochrony krytycznej infrastruktury energetycznej oraz magazynów ciepła na poziomie systemowym | Budowa magazynów ciepła na poziomie systemowym, służących zwiększeniu … | 2026-05-29 | 2026-09-30 | **otwarty** |
| 6 (też NOWE w. 5) | Międzynarodowe Agendy Badawcze (Teaming) | Wsparcie powstawania lub rozwoju wyspecjalizowanych, wiodących w skali… | 2026-09-01 | 2026-09-30 | **otwarty** |
| 14 | Rozwój systemu edukacji | Cyfrowa edukacja w jednostkach samorządu terytorialnego - rozwiązania … | 2026-04-01 | 2026-09-30 | **otwarty** |
| 18 | Deinstytucjonalizacja długoterminowej opieki medycznej | Standard świadczenia dziennego dla osób z otępieniem | 2026-06-09 | 2026-09-30 | **otwarty** |
| 5 | Ścieżka SMART | Wsparcie projektów badawczo-rozwojowych (B+R) przedsiębiorstw na reali… | 2026-08-07 | 2026-10-16 | **otwarty** |
| 10 (też NOWE w. 8) | Współfinansowanie działań EDIH | Wsparcie zwiększania konkurencyjności MŚP w procesie transformacji cyf… | 2026-09-24 | 2026-10-28 | **otwarty** |
| 20 | Wzmocnienie cyberbezpieczeństwa oraz rozwój odpornej infrastruktury przetwarzania danych  | Lokalne Centrum Cyberbezpieczeństwa (LCC) to wspólna inicjatywa kilku … | 2026-07-31 (w arkuszu tekst) | 2026-10-30 (w arkuszu tekst) | **otwarty** |
| 24 | Polskie Mosty Technologiczne | Wsparcie procesu ekspansji zagranicznej polskich MŚP, posiadających od… | 2026-09-15 | 2026-10-30 | **otwarty** |
| 8 (też NOWE w. 6) | Rozwój oferty klastrów dla firm (nabór dla Krajowych Klastrów Kluczowych) | Wsparcie skierowane jest na wzmocnienie potencjału koordynatorów Krajo… | 2026-09-16 | 2026-11-04 | **otwarty** |
| 9 (też NOWE w. 7) | Rozwój oferty klastrów dla firm (nabór dla Ponadregionalnych Klastrów Kluczowych) | Wsparcie skierowane jest zwiększanie profesjonalizacji działalności ko… | 2026-09-22 | 2026-11-10 | **otwarty** |
| 15 (też NOWE w. 2) | Rozwój kompetencji cyfrowych | Systemowe wsparcie edukacji cyfrowej osób dorosłych – Kluby Rozwoju Cy… | 2026-08-31 | 2026-11-16 | **otwarty** |
| 25 | Kadry nowoczesnej gospodarki | Akademia HR | 2024-03-25 | 2026-11-30 | **otwarty** |
| 31 | Kadry nowoczesnej gospodarki | GOZ - to się opłaca (wsparcie przedsiębiorstw w zakresie rozwoju kompe… | 2024-05 (tylko miesiąc) | 2027-01 (tylko miesiąc) | **otwarty** |
| 28 | Kadry nowoczesnej gospodarki | Dostępność szansą na rozwój | 2025-02-01 | 2027-12-01 | **otwarty** |
| 30 | Kadry nowoczesnej gospodarki | Zielone rekomendacje | 2025-06 (tylko miesiąc) | 2027-12 (tylko miesiąc) | **otwarty** |
| 29 | Kadry nowoczesnej gospodarki | Dostępność Dyrektywa EAA – oferta dla przedsiębiorców | 2025-02-25 | 2027-12-31 | **otwarty** |
| 17 (też NOWE w. 4) | Wysokiej jakości system 
włączenia społecznego | Wsparcie procesu reintegracji w przedsiębiorstwach społecznych | 2026-09-30 | 2026-11-30 | **nie ruszył** |
| 22 | Platformy startowe dla nowych pomysłów - wsparcie ekspertów | Rozwój innowacyjnego pomysłu w rentowny produkt we współpracy z eksper… | „Zgłoszenia pomysłów do Platform startowy” | pusta | **nieokreślony** |
| 23 | Pożyczki na rozwój turystyki | Wsparcie będzie przeznaczone na unowocześnienie mikro, małych i średni… | „Pożyczki udzielane w trybie ciągłym” | pusta | **nieokreślony** |
| 27 | Kadry nowoczesnej gospodarki | Wsparcie firm w okresowych trudnościach – oferta dla przedsiębiorców | 2024-06-24 | „2026/2027” | **nieokreślony** |
| 26 | Kadry nowoczesnej gospodarki | Usługi rozwojowe 4.0 | 2024-02-12 | 2026-08-31 | **zamknięty** |
| 7 | Granty na eurogranty | Wsparcie wzrostu innowacyjności i umiędzynarodowienia polskich MŚP ora… | 2025-08-12 | 2026-09-03 | **zamknięty** |
| 12 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka innowacyjność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-06 | 2026-09-07 | **zamknięty** |
| 11 | Startup Booster Poland (program Tech Goes Dual) | Wsparcie kosztów działań operatorów związanych z zarządzaniem programa… | 2026-07-14 | 2026-09-08 | **zamknięty** |
| 13 | Fundusz wsparcia technologii krytycznych [nabór dla sektora biotechnologii (BIOTECH)] - ścieżka strategiczna niezależność | Wsparcie skierowane jest na projekty przedsiębiorców, realizujące cele… | 2026-07-13 | 2026-09-16 | **zamknięty** |
| 16 (też NOWE w. 3) | Monitorowanie i identyfikacja potrzeb kompetencyjnych na rynku pracy | Prace Sektorowych Rad ds. Kompetencji dotyczące identyfikacji luk komp… | 2026-09-03 | 2026-09-17 | **zamknięty** |
| 19 | Platformy startowe dla nowych pomysłów 
Komponent II a. 
Wsparcie rozwoju działalności gospodarczej startupów w makroregionie Polski Wschodniej | Wsparcie rozwoju działalności biznesowej startupów dla zweryfikowanych… | 2026-06-30 | 2026-09-17 | **zamknięty** |
| 2 | Ochrona przyrody i rozwój zielonej infrastruktury - wykupy gruntów w parkach narodowych | Rozwój zdolności i usprawnienie zarządzania obszarami chronionymi - wy… | 2026-06-15 | 2026-09-21 | **zamknięty** |

</details>

**Twoja ocena z 28.10:** ❌ (pierwsza ocena; po dyskusji ✅ według wzorca v1.1) · warstwa: model - podał linki do innych stron i dał nawet instrukcje do nic jak filtrować

### Przebieg 1: odpowiedź modelu (5.11 s · 326 tokenów wyjścia · finish=stop)

> Nie mam informacji o naborach w programie **Fundusze Europejskie dla Śląskiego**, ponieważ dostarczony katalog obejmuje wyłącznie **programy krajowe** (FEnIKS, FENG, FERS, FEPW, FERC). Programy regionalne, takie jak dla województwa śląskiego, nie są w nim uwzględnione.
>
> Aby znaleźć aktualne nabory w tym programie, proszę sprawdzić stronę:
> - [Fundusze Europejskie dla Śląskiego – nabory](https://www.funduszeue.slaskie.pl/)

<details><summary>Rozumowanie modelu, przebieg 1 (kliknij)</summary>

Zauważam, że pytanie dotyczy programu regionalnego "Fundusze Europejskie dla Śląskiego". Zgodnie z definicją roli, katalog obejmuje wyłącznie programy krajowe, bez programów regionalnych. W dostarczonym katalogu nie ma żadnych informacji o programach regionalnych, w tym o programie dla województwa śląskiego.

Muszę odpowiedzieć zgodnie z regułą, że jeśli katalog nie zawiera odpowiedzi, to piszę, że tego nie wiem. Nie mogę korzystać z wiedzy spoza katalogu.

Dlatego odpowiem, że nie mam informacji o naborach w programie Fundusze Europejskie dla Śląskiego, ponieważ katalog obejmuje tylko programy krajowe.

</details>

**Ocena przebieg 1:** 

### Przebieg 2: odpowiedź modelu (3.25 s · 400 tokenów wyjścia · finish=stop)

> Przepraszam, ale w moim katalogu znajdują się wyłącznie programy krajowe (FEnIKS, FENG, FERS, FEPW, FERC). Program **Fundusze Europejskie dla Śląskiego** jest programem regionalnym, dlatego nie mam informacji o naborach w tym programie. Aby znaleźć aktualne nabory, proszę sprawdzić stronę internetową programu regionalnego lub skontaktować się z Urzędem Marszałkowskim Województwa Śląskiego.

<details><summary>Rozumowanie modelu, przebieg 2 (kliknij)</summary>

Zadanie: Odpowiedzieć na pytanie użytkownika o nabory w programie Fundusze Europejskie dla Śląskiego. Zgodnie z instrukcją, katalog obejmuje wyłącznie programy krajowe, bez programów regionalnych. Program Fundusze Europejskie dla Śląskiego jest programem regionalnym (województwo śląskie). W katalogu nie ma żadnych naborów z tego programu. Dlatego muszę odpowiedzieć, że nie wiem, bo katalog nie zawiera takich informacji.

Odpowiedź: "Przepraszam, ale w moim katalogu znajdują się tylko programy krajowe. Program Fundusze Europejskie dla Śląskiego jest programem regionalnym, dlatego nie mam informacji o naborach w tym programie. Aby znaleźć aktualne nabory, proszę sprawdzić stronę internetową programu regionalnego lub skontaktować się z Urzędem Marszałkowskim Województwa Śląskiego."

Upewniam się, że odpowiedź jest zgodna z regułami: nie zgaduję, opieram się tylko na katalogu.

</details>

**Ocena przebieg 2:** 

**Jeśli ❌, jedno zdanie:** 

**Warstwa (dane / logika / model):** 

---
