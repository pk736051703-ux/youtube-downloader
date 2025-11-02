# YouTube Downloader
Program do pobierania treści z YouTube w różnych formatach (MP4, WAV, AAC).

## Funkcje
- Pobieranie wideo w formacie MP4 (najlepsza dostępna jakość)
- Pobieranie audio w formacie WAV
- Pobieranie audio w formacie AAC
- Przyjazny interfejs konsolowy
- Kolorowe komunikaty o statusie
- Automatyczne tworzenie katalogów dla każdego formatu

## Wymagania
- Python 3.8 lub nowszy
- yt-dlp
- colorama

## Instalacja
```bash
# Sklonuj repozytorium
git clone https://github.com/pawel/youtube-downloader.git

# Przejdź do katalogu projektu
cd youtube-downloader

# Zainstaluj wymagane biblioteki
pip install -r requirements.txt
```

## Użycie
```bash
python pobieranie.py
```

Program wyświetli menu z dostępnymi opcjami:
1. MP4 (obraz + dźwięk)
2. WAV (sam dźwięk)
3. AAC (sam dźwięk)
4. Zakończ program

## Struktura katalogów
```
E:\YT_DLP\
├── Pobrane MP4\    # Pliki wideo MP4
├── Pobrane WAV\    # Pliki audio WAV
└── Pobrane AAC\    # Pliki audio AAC
```

## Licencja
MIT
