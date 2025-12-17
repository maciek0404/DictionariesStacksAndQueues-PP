import queue
import time

def system_kolejkowy():
    # Inicjalizacja kolejki i licznika biletów
    kolejka = queue.Queue()
    aktualny_numer = 0

    print("--- SYSTEM OBSŁUGI KLIENTA (BIURO) ---")
    
    while True:
        print("\nDOSTĘPNE OPCJE:")
        print("1. [KLIENT] Pobierz bilet (Nowy klient)")
        print("2. [URZĘDNIK] Obsłuż klienta (Następny!)")
        print("3. [INFO] Sprawdź długość kolejki")
        print("4. Wyjście")

        wybor = input("Wybierz opcję (1-4): ").strip()

        # --- OPCJA 1: NOWY KLIENT (Dodawanie do kolejki) ---
        if wybor == "1":
            aktualny_numer += 1  # Zwiększamy numer biletu
            kolejka.put(aktualny_numer)  # Wrzucamy numer do kolejki
            print(f"--> [BILET] Wydano bilet numer: {aktualny_numer}")
            print("    Proszę czekać na wywołanie.")

        # --- OPCJA 2: OBSŁUGA (Pobieranie z kolejki) ---
        elif wybor == "2":
            if not kolejka.empty():
                # .get() pobiera element z początku kolejki i go usuwa
                klient_do_obslugi = kolejka.get()
                print(f"--> Klient z numerem {klient_do_obslugi} proszony do stanowiska.")
                # Symulacja czasu obsługi (dla efektu)
                # time.sleep(1) 
            else:
                print("--> [INFO] Brak klientów w poczekalni. Możesz zrobić sobie kawę.")

        # --- OPCJA 3: STATUS ---
        elif wybor == "3":
            liczba_osob = kolejka.qsize()
            print(f"--> [INFO] W kolejce oczekuje aktualnie: {liczba_osob} osób.")

        # --- WYJŚCIE ---
        elif wybor == "4":
            print("Zamykanie systemu...")
            break

        else:
            print("Nieznana opcja. Wybierz 1, 2, 3 lub 4.")

# Uruchomienie programu
system_kolejkowy()