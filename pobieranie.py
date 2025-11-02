import os
import sys
import yt_dlp
from colorama import init, Fore, Style

# Inicjalizacja colorama dla kolorowych komunikatów w Windows
init()

class YoutubeDownloader:
    def __init__(self):
        self.base_path = "E:\\YT_DLP"
        self.folders = {
            'mp4': os.path.join(self.base_path, "Pobrane MP4"),
            'wav': os.path.join(self.base_path, "Pobrane WAV"),
            'aac': os.path.join(self.base_path, "Pobrane AAC")
        }
        self.create_folders()

    def create_folders(self):
        """Tworzenie folderów, jeśli nie istnieją"""
        for folder in self.folders.values():
            if not os.path.exists(folder):
                os.makedirs(folder)

    def display_menu(self):
        """Wyświetlanie menu głównego"""
        print("=" * 37)
        print(" Co chcesz pobrać?")
        print()
        print(" [1] MP4 (obraz + dźwięk)")
        print(" [2] WAV (sam dźwięk)")
        print(" [3] AAC (sam dźwięk)")
        print(" [4] Zakończ program")
        print("=" * 37)

    def get_user_choice(self):
        """Pobieranie wyboru użytkownika"""
        while True:
            choice = input("Wybierz (1, 2, 3 lub 4): ").strip()
            if choice in ['1', '2', '3', '4']:
                return choice
            print(f"{Fore.RED}❌ Wybrano niepoprawną opcję.{Style.RESET_ALL}")

    def get_youtube_url(self):
        """Pobieranie linku do filmu"""
        url = input("\nPodaj link do filmu YouTube: ").strip()
        if not url:
            print(f"{Fore.RED}❌ Nie podano linku.{Style.RESET_ALL}")
            return None
        return url

    def download_mp4(self, url):
        """Pobieranie w formacie MP4"""
        ydl_opts = {
            'format': 'bestvideo+bestaudio',
            'merge_output_format': 'mp4',
            'outtmpl': os.path.join(self.folders['mp4'], '%(title)s.%(ext)s')
        }
        self._download(url, ydl_opts, "MP4")

    def download_wav(self, url):
        """Pobieranie w formacie WAV"""
        ydl_opts = {
            'format': 'bestaudio',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'wav',
            }],
            'outtmpl': os.path.join(self.folders['wav'], '%(title)s.%(ext)s')
        }
        self._download(url, ydl_opts, "WAV")

    def download_aac(self, url):
        """Pobieranie w formacie AAC"""
        ydl_opts = {
            'format': 'bestaudio',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'aac',
            }],
            'outtmpl': os.path.join(self.folders['aac'], '%(title)s.%(ext)s')
        }
        self._download(url, ydl_opts, "AAC")

    def _download(self, url, ydl_opts, format_name):
        """Główna funkcja pobierająca"""
        print(f"\n--- POBIERANIE {format_name} ---")
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"{Fore.GREEN}✅ Plik {format_name} zapisano w:")
            print(self.folders[format_name.lower()])
        except Exception as e:
            print(f"{Fore.RED}❌ Wystąpił błąd podczas pobierania {format_name}:")
            print(str(e))
        print(Style.RESET_ALL)

    def run(self):
        """Główna pętla programu"""
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '4':
                print("Program zostaje zamknięty.")
                input("Naciśnij Enter, aby zakończyć...")
                sys.exit()

            url = self.get_youtube_url()
            if not url:
                continue

            if choice == '1':
                self.download_mp4(url)
            elif choice == '2':
                self.download_wav(url)
            elif choice == '3':
                self.download_aac(url)

            print("\n========================")
            print("--- WYBIERZ, CO CHCESZ ZROBIĆ ---")
            print("1. Zakończyć działanie programu")
            print("2. Pobrać następny link")
            print("========================")
            
            next_choice = input("Wybierz 1 lub 2: ").strip()
            if next_choice == '1':
                print("Program zostaje zamknięty.")
                input("Naciśnij Enter, aby zakończyć...")
                break
            elif next_choice != '2':
                print(f"{Fore.RED}❌ Niepoprawny wybór, wracam do początku.{Style.RESET_ALL}")

            os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Ustawienie kodowania konsoli na UTF-8
    os.system("chcp 65001 > nul")
    # Ustawienie koloru konsoli na zielony
    os.system("color 0A")
    # Ustawienie tytułu okna
    os.system('title Pobieranie z YouTube - MP4 / WAV / AAC (wielokrotne)')
    
    downloader = YoutubeDownloader()
    downloader.run()

if __name__ == "__main__":
    main()