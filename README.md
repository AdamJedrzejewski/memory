# Retro Memory - English Quest

Edukacyjna gra memory w stylu pixel-art/retro z lat 90. do nauki angielskiego dla uczniów klasy 4 szkoły podstawowej.

## Cechy gry

- Styl pixel-art 8-bit z lat 90.
- 2 kategorie: Food i Animals
- 16 kart (8 par) na planszy 4x4
- Słówka angielskie + obrazki pikselowe
- Licznik czasu i ruchów
- Efekty dźwiękowe 8-bit
- Animacje w stylu retro
- Responsywny design

## Struktura projektu

```
retro-memory/
├── index.html              # Główny plik HTML
├── css/
│   └── style.css          # Stylowanie retro
├── js/
│   └── game.js            # Logika gry
├── data/
│   └── vocabulary.json    # Słownictwo
├── assets/
│   └── images/            # Pixel-art ikony (16 ikon)
└── generate_icons.py      # Skrypt do generowania ikon
```

## Jak uruchomić

### Opcja 1: Bezpośrednio w przeglądarce

1. Otwórz plik `index.html` w przeglądarce (Chrome, Firefox, Edge)
2. **UWAGA**: Niektóre przeglądarki mogą blokować wczytywanie plików lokalnych (CORS). W takim przypadku użyj opcji 2.

### Opcja 2: Lokalny serwer (zalecane)

**Używając Python:**
```bash
# Python 3
cd retro-memory
python -m http.server 8000
```

**Używając Node.js:**
```bash
# Zainstaluj http-server globalnie
npm install -g http-server

# Uruchom serwer
cd retro-memory
http-server -p 8000
```

Następnie otwórz w przeglądarce: `http://localhost:8000`

### Opcja 3: Live Server (VS Code)

1. Zainstaluj rozszerzenie "Live Server" w VS Code
2. Kliknij prawym przyciskiem na `index.html`
3. Wybierz "Open with Live Server"

## Regenerowanie ikon

Jeśli chcesz zmienić wygląd ikon:

```bash
cd retro-memory
pip install Pillow
python generate_icons.py
```

Ikony zostaną wygenerowane w folderze `assets/images/`

## Dodawanie nowych kategorii

1. Edytuj plik `data/vocabulary.json`
2. Dodaj nową kategorię według wzoru:

```json
"new_category": [
    { "en": "word", "pl": "słowo", "icon": "icon.png" }
]
```

3. Wygeneruj nowe ikony w skrypcie `generate_icons.py`
4. Dodaj przycisk kategorii w `index.html` (sekcja category-screen)

## Technologie

- HTML5
- CSS3 (animacje, grid, flexbox)
- Vanilla JavaScript (ES6+)
- Web Audio API (dźwięki)
- Python + Pillow (generowanie ikon)
- Google Fonts (Press Start 2P)

## Kompatybilność

- Chrome 90+
- Firefox 88+
- Edge 90+
- Safari 14+
- Urządzenia mobilne (responsive)

## Funkcje do rozszerzenia

- [ ] Tryb nauki (podgląd wszystkich słówek przed grą)
- [ ] Wymowa słów (Text-to-Speech API)
- [ ] Tryb dwóch graczy
- [ ] Poziomy trudności (6x6, 8x8)
- [ ] Zapisywanie najlepszych wyników (LocalStorage)
- [ ] Więcej kategorii (School, Clothes, Nature, etc.)
- [ ] Statystyki postępów
- [ ] Pixel-art bohater/maskotka

## Licencja

Projekt edukacyjny - wolny do użytku i modyfikacji.
