# CDJ Tool

**Przygotuj pendrive dla Pioneer CDJ-2000 (oryginalnego, nie NXS) na Macu lub komputerze z Windowsem, bez rekordboxa. Zrobiony do pracy razem z [modem firmware CDJ-2000 od RaftTone](https://rafttone.com/cdj2000/).**
🇬🇧 [English version](README.md)

CDJ Tool analizuje utwory (BPM, siatka beatów, waveformy, punkty cue) i zapisuje pendrive, który **CDJ-2000**
wczytuje tak jak eksport z rekordboxa: baza utworów (`export.pdb`), pliki analizy (`ANLZ0000.DAT` / `.EXT`)
i kopie plików audio. To mała aplikacja na macOS (Apple Silicon i Intel) oraz Windows, która działa całkowicie **offline**.

> **Status:** wersja 1.2.0. Autor testował na prawdziwym sprzęcie: CDJ-2000 (nie NXS) z [modem RaftTone](https://rafttone.com/cdj2000/) v1.1,
> na utworach MP3 (baza, waveformy także w trybie 3BAND, BPM i siatka, tonacja, hot cue A–F, playlisty). Aplikację
> sprawdzono na Macach z Apple Silicon i z procesorem Intel oraz na Windowsie. Obsługa AAC, WAV, AIFF i FLAC jest nowsza i nadal testowana
> na sprzęcie; CDJ-2000 z oryginalnym firmware nie był jeszcze testowany przez autora
> (zobacz [Znane ograniczenia](#znane-ograniczenia)). Daj znać, co działa u Ciebie.

## Zrzuty ekranu

| Wybór folderu i pendrive'a | Formatowanie pendrive'a (opcjonalne) |
|---|---|
| ![Ekran główny](docs/screenshots/pl-main.jpg) | ![Formatowanie](docs/screenshots/pl-format.jpg) |

| Analiza i kopiowanie | Wyniki: BPM, siatka beatów, waveformy |
|---|---|
| ![Postęp](docs/screenshots/pl-progress.jpg) | ![Wyniki](docs/screenshots/pl-results.jpg) |

Interfejs jest dostępny po polsku, angielsku, niemiecku, francusku, hiszpańsku i włosku.

## Z jakimi odtwarzaczami działa?

| Odtwarzacz | Status |
|---|---|
| **CDJ-2000 z modem RaftTone** (oficjalne firmware 4.33 + mod) | **Główny cel, testowany przez autora** (MP3: baza, waveformy także 3BAND, BPM, tonacja, hot cue A–F, wczytywanie). Mod bierze waveform, siatkę beatów i cue z plików analizy na pendrive; utwory skopiowane ręcznie pokazują *NO WAVEFORM DATA*. CDJ Tool zapisuje właśnie te pliki. Opcjonalny FLAC (eksperymentalny, wypada gorzej niż MP3, niżej). |
| **CDJ-2000** (oryginalny, nie NXS), oryginalne firmware | **Powinien działać** (pendrive ma tę samą strukturę co eksport z rekordboxa), ale **autor tego nie testował**. Zgłoszenia mile widziane. |
| CDJ-2000NXS, NXS2, CDJ-900NXS2, XDJ-1000MK2 i podobne | Nie są celem i nie były testowane. Czytają tę samą klasyczną bazę, ale mogą potrzebować dodatkowych plików, których narzędzie nie zapisuje. |
| CDJ-3000X, OPUS-QUAD, OMNIS-DUO, XDJ-AZ | **Nieobsługiwane.** Według AlphaTheta czytają tylko nowszy format *OneLibrary* (`exportLibrary.db`), którego to narzędzie nie zapisuje. |
| CDJ-3000 | Nietestowany (firmware 3.30 woli OneLibrary). |

Mod RaftTone to osobny projekt. CDJ Tool jest niezależny, nie zawiera firmware'u ani kodu moda i nie jest z nim
powiązany. Budowanie i wgrywanie firmware'u opisuje strona moda; robisz to na własne ryzyko.

## Funkcje

- Analiza plików **MP3, AAC (.m4a), WAV i AIFF** (formaty, które gra zwykły CDJ-2000; ALAC nie jest obsługiwany i jest pomijany).
- **Opcjonalny FLAC** (eksperymentalny): zaznacz *Pliki FLAC (tylko z modem)*, jeśli Twój CDJ-2000 ma mod RaftTone, który gra FLAC (stereo, 16 lub 24 bity, 44,1 lub 48 kHz). Zwykły CDJ-2000 nie odtworzy FLAC. W teście autora na CDJ-2000 z modem pliki FLAC się ładują i grają, ale hot cue wczytują się wolno, a odtwarzacz nie wykorzystuje wyeksportowanego BPM i siatki beatów, więc musi przeanalizować utwór sam. FLAC wypada więc gorzej niż MP3, AAC, WAV i AIFF; używaj go tylko, jeśli go potrzebujesz. Raporty z innego sprzętu są mile widziane.
- Wykrywanie **BPM i siatki beatów**, **waveform przeglądowy i szczegółowy** (CDJ-2000 potrzebuje pliku `.EXT`, żeby pokazać waveform), automatyczne **hot cue i memory cue**. Na 15 utworach testowych siatka zgadzała się z eksportem rekordboxa co do 9 ms (mediana), a waveformy co do kilku milisekund.
- **Edytor siatki i cue** dla utworów już zapisanych na pendrive: kolorowy waveform z siatką, odtwarzanie z metronomem, przesuwanie siatki o 1 lub 10 ms, ustawianie „1” taktu, zmiana BPM (±0,01, ×2, ÷2), hot cue A–F i memory cue. Zapis zmienia dane na pendrive, a poprawka zostaje zapamiętana na komputerze, więc przy kolejnym zapisie pendrive'a utwór zachowa Twoją siatkę.
- **Hip-hop i inne wolne utwory** (ok. 65–90 BPM) dostają prawdziwe tempo zamiast podwójnego, z siatką na stopach.
- **Import siatek i cue** z innego oprogramowania DJ, używany zamiast własnej analizy przy każdym zapisie pendrive'a (w oknie *Narzędzia*): rekordbox (kolekcja wyeksportowana do XML), Traktor (`collection.nml`) i Serato (wersja testowa). Hot cue z pliku zajmują swoje sloty, a pozostałe zostają automatyczne.
- **Przekoduj do WAV** w edytorze dla utworów, które zacinają się lub zawieszają na CDJ-cie: kopia 16-bit stereo WAV zajmuje miejsce utworu na pendrive, z tymi samymi playlistami i okładką.
- **Uszkodzone pliki są oznaczane**: plik z uszkodzonymi ramkami, który może zacinać się na CDJ-cie, dostaje ostrzeżenie w dzienniku i w podsumowaniu.
- **Siatka dynamiczna** dla utworów, których tempo zmienia się w trakcie (np. przejście z 104 na 128 BPM). Zwykłe utwory są analizowane jak dotąd.
- **Windows:** ścieżkę folderu z muzyką można wkleić w kroku z muzyką.
- **Tonacja** (wersja testowa): z tagów pliku, gdy są (np. ze sklepu), w przeciwnym razie wykrywana; zapis klasyczny (Am) albo Camelot (8A). CDJ-2000 z firmware 4.33 pokazuje KEY przy przeglądaniu.
- **Playlisty odwzorowujące Twoje foldery**: podfoldery stają się folderami playlist, więc widok Playlist pokazuje układ Twoich folderów z BPM, tonacją i waveformem od razu.
- **Dla moda RaftTone v1.1:** każdy utwór dostaje 6 hot cue (banki A–F moda), opcjonalne *Hot Cue Auto Load* „ON” jak w rekordboxie i opcjonalny **waveform 3-pasmowy** (`ANLZ0000.2EX`, jak zapisuje go rekordbox) dla trybu 3BAND moda. Poprawki siatki, które mod zapisuje na pendrive (`MODGRID.BIN`, `MODHCUE.BIN`), nie są nigdy ruszane.
- **Dopisywanie do istniejącej biblioteki** na pendrive zamiast nadpisywania; playlisty, gatunki i wcześniejsza analiza zostają. Opcjonalne pełne zastąpienie (z kopią zapasową).
- **Proste okno**: trzy kroki (muzyka, pendrive, opcje), przełącznik odtwarzacza (*CDJ-2000* / *CDJ-2000 z modem RaftTone*), który jednym kliknięciem ustawia właściwe opcje, krótkie nazwy opcji z przyciskiem *i* do opisu i podsumowanie na końcu (zapisane utwory, pominięte pliki, okładki, czas, szybkość dysku).
- **Krótki test dysku** przed startem wyłapuje w kilka sekund uszkodzony, zablokowany lub źle sformatowany pendrive; odłączenie dysku w trakcie zatrzymuje pracę z jasnym komunikatem.
- Równoległa analiza dopasowana do szybkości dysku i limitu pamięci RAM oraz szacowany czas do końca. *Pełna moc* (domyślnie włączona) używa wszystkich rdzeni procesora oprócz dwóch; wyłączysz ją w *Zaawansowanych*, jeśli Mac ma być chłodniejszy. Wyniki analizy są zapamiętywane, więc ponowny zapis tych samych utworów trwa kilka minut.
- **Dziennik** z linią dla każdego utworu: BPM, tonacja i jej źródło, okładka, tagi uzupełnione z nazw.
- Każdy utwór trafia na pendrive w tle zaraz po analizie, więc zapis idzie równolegle z analizą (opcja, domyślnie włączona). Baza nadal jest zapisywana na końcu, więc przerwany zapis zostawia działającą poprzednią bibliotekę.
- Komputer nie usypia się podczas analizy i zapisu (opcja, domyślnie włączona; zamknięcie klapy laptopa nadal go usypia).
- Opcjonalne **formatowanie pendrive do FAT32 (MBR)** pod CDJ-2000.
- Niezawodny przycisk **wysuwania**.
- Interfejs w **6 językach**: Polski, English, Deutsch, Français, Español, Italiano, łącznie z dziennikiem, ostrzeżeniami i komunikatami o błędach. Język i opcje są zapamiętywane między uruchomieniami.
- **Okładki albumów** na ekranie odtwarzacza: okładka z tagów pliku (MP3, WAV, AIFF, M4A, FLAC), zapisana tak jak przez rekordbox. Opcjonalnie (domyślnie wyłączone) brakujące okładki z sieci: Deezer i Apple iTunes, po wykonawcy i tytule.
- **Brakujące tagi uzupełniane z nazw**: plik bez wykonawcy/tytułu dostaje je z nazwy („Wykonawca - Tytuł.mp3”), a album i rok z nazwy folderu („Wykonawca - Album 2011”). Istniejące tagi zostają bez zmian.
- **Długie utwory i sety do 3 godzin**, analizowane odcinkami przy umiarkowanym zużyciu pamięci; siatka może zmieniać tempo w trakcie seta (siatka dynamiczna, jak w rekordboxie).
- Bez konta, bez telemetrii. Sieć jest używana tylko po włączeniu okładek z sieci (wysyłane są tylko wykonawca, tytuł i album).

## Wymagania

- **Mac z Apple Silicon** (M1 lub nowszy), macOS 14 (Sonoma) lub nowszy: `CDJ-Tool-<wersja>.dmg`.
- **Mac z procesorem Intel**: `CDJ-Tool-<wersja>-intel.dmg`.
- **Windows 10 lub 11, 64-bit**: `CDJ-Tool-<wersja>-windows.zip` (rozpakuj, uruchom `Install.bat`).
- Pendrive w FAT32 (aplikacja potrafi go sformatować) i CDJ-2000.

## Instalacja (offline)

1. Pobierz `CDJ-Tool-<wersja>.dmg` ze strony [Releases](../../releases).
2. Otwórz plik i przeciągnij **CDJ Tool** do **Programy** (Applications).
3. Pierwsze uruchomienie wymaga jednego dodatkowego kroku, bo aplikacja nie jest notaryzowana przez Apple (poniżej).

Pełna instrukcja, obejście Gatekeepera i odinstalowanie: [docs/INSTALL.pl.md](docs/INSTALL.pl.md).

## Użycie

1. Wybierz folder z utworami i pendrive (na Macu możesz też przeciągnąć foldery albo sam pendrive na okno; w Windowsie wklej ścieżkę folderu: w Eksploratorze Shift + prawy przycisk, *Kopiuj jako ścieżkę*).
2. Wybierz odtwarzacz (*CDJ-2000* albo *CDJ-2000 z modem RaftTone*), w razie potrzeby wpisz nazwę playlisty.
3. Kliknij **Analizuj i zapisz na pendrive**, potem **Wysuń** i włóż pendrive do CDJ-2000.

Domyślnie nowe utwory są **dopisywane** do biblioteki, która już jest na pendrive. Zaznacz
*Zastąp zawartość pendrive'a*, aby zacząć od zera (stary folder `PIONEER` zostanie wcześniej
skopiowany do `Dokumenty/CDJ-Tool-kopie`).

## Znane ograniczenia

- Siatka beatów ma stałe tempo: tempo pochodzi ze stopy, a położenie beatów i początek taktu z sieci neuronowej
  Beat This!. Pasuje do muzyki four-on-the-floor; w utworach, w których rekordbox robi siatkę dynamiczną (z pływającym
  tempem), różnica może sięgać ok. 80 ms. Sprawdź siatkę na odtwarzaczu, zanim zaufasz SYNC lub beat jump z moda;
  popraw ją w edytorze siatki w aplikacji albo na decku (mod zapamiętuje tę poprawkę).
- Utwory ze zmiennym tempem dostają siatkę dynamiczną tylko wtedy, gdy sieć nie zgadza się ze stałą siatką; utwory bez wyraźnej stopy nie są obsługiwane dobrze.
- Import siatek i cue z Traktora i Serato to wersja testowa: ich czas w MP3 może różnić się od CDJ-a o klatkę. Sprawdź zaimportowane utwory na decku.
- Zapis bazy obsługuje około 10 000 utworów na pendrive; większe zbiory trzeba podzielić.
- Testowane tylko na CDJ-2000 z modem RaftTone. Inne odtwarzacze: zobacz tabelę wyżej.
- Widok *Folder* na CDJ-2000 nie korzysta z danych analizy (eksport z rekordboxa zachowuje się tak samo);
  używaj *All Tracks* lub *Playlist*.
- 24-bitowe pliki WAV z nagłówkiem `WAVE_FORMAT_EXTENSIBLE` mogą nie wczytać się na CDJ-2000; użyj zwykłego PCM.
- Aplikacja jest podpisana ad-hoc, nie notaryzowana.

## Jak to działa

Formaty plików poznano metodą inżynierii wstecznej: eksporty z rekordboxa porównywano z wynikiem tego
narzędzia, fragment po fragmencie. Notatki: [docs/FORMAT.pl.md](docs/FORMAT.pl.md).

## Budowanie ze źródeł

Zobacz [docs/BUILD.md](docs/BUILD.md). W skrócie: `src/cdjtool` to backend w Pythonie 3.9+ (NumPy, SciPy, ffmpeg)
z interfejsem w HTML, opakowany małym launcherem w Swifcie (`CDJToolApp.swift`).

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Wesprzyj projekt

CDJ Tool jest darmowy. Jeśli oszczędził Ci trochę czasu, możesz [postawić mi kawę ☕](https://buymeacoffee.com/cdjtool). To dobrowolne i nie odblokowuje żadnych dodatkowych funkcji.

## Licencja po ludzku

CDJ Tool to wolne oprogramowanie na licencji **MIT**: każdy może go używać, kopiować, zmieniać i udostępniać, także
komercyjnie, byle zachować informację o prawach autorskich. Składniki dołączone do aplikacji (Python, NumPy, SciPy,
ONNX Runtime, model Beat This!, FFmpeg) mają własne, wolne licencje. Wszystkie teksty licencji są w aplikacji
(folder `Licenses`) i wymienione w [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Nie musisz nic robić ani za nic płacić.

## Zastrzeżenie

CDJ Tool to niezależny, nieoficjalny projekt. **Nie jest powiązany z firmami Pioneer DJ, AlphaTheta ani RaftTone, ani
z zespołem rekordbox, nie jest przez nie wspierany ani zatwierdzony.** *Pioneer DJ*, *CDJ* i *rekordbox* są znakami towarowymi
ich właścicieli i występują tu wyłącznie dla opisu zgodności. Narzędzie zapisuje pliki w formacie poznanym w ramach
badań nad interoperacyjnością; używasz go na własne ryzyko, **testuj na pendrive, który możesz wyczyścić**.
Oprogramowanie jest dostarczane „tak jak jest”, bez gwarancji (zobacz [LICENSE](LICENSE)).

## Autor i podziękowania

© 2026 **Wiktor Bakowicz**. Licencja [MIT](LICENSE).
Położenie beatów i taktów wyznacza **Beat This!** (Foscarin, Schlüter, Widmer, ISMIR 2024, MIT) przez ONNX Runtime.
Składniki osób trzecich: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
Powstało z pomocą asystenta AI (Claude, Anthropic).
