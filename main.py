import random


def pobierz_liczbe(komunikat, min_wartosc, max_wartosc):
    """Pilnuje, aby użytkownik podał poprawną liczbę w zadanym przedziale."""
    while True:
        try:
            wartosc = int(input(komunikat))
            if min_wartosc <= wartosc <= max_wartosc:
                return wartosc
            print(f"Błąd! Liczba musi być z zakresu od {min_wartosc} do {max_wartosc}.")
        except ValueError:
            print("To nie jest prawidłowa liczba! Spróbuj ponownie.")


while True:
    print("\n=======================================================")
    print("      SYMULATOR WYPRAWY: WĘDRÓWKA ŻÓŁWIA (2D)          ")
    print("=======================================================\n")
    
    
    imie = input("Podaj imię swojego żółwia: ")
    
    print("\nUstaw pozycję startową żółwia na mapie (zakres od -50 do 50):")
    x = pobierz_liczbe("Podaj startową pozycję X: ", -50, 50)
    y = pobierz_liczbe("Podaj startową pozycję Y: ", -50, 50)
    
    print("\nUstaw początkową kondycję żółwia (od 50 do 150):")
    kondycja = pobierz_liczbe("Podaj poziom kondycji: ", 50, 150)
    
    
    start_x, start_y = x, y
    start_kondycja = kondycja
    
   
    MIN_X, MAX_X = -50, 50
    MIN_Y, MAX_Y = -50, 50
    
   
    elementy_swiata = {
        "Oaza z czystą wodą (Bonus)": (10, 20),
        "Piaszczysta wydma (Przeszkoda)": (-15, -10),
        "Ocean (CEL WYPRAWY)": (0, 40)
    }
    
    
    liczba_krokow = 0
    odwiedzone_miejsca = []
    najwazniejsze_zdarzenie = "Brak wyjątkowych wydarzeń"
    przyczyna_konca = ""
    wyprawa_trwa = True
    
    print(f"\nWyprawa rozpoczęta! Żółw {imie} rusza z pozycji ({x}, {y}).")
    print("Cel: Ocean na pozycji (0, 40). Powodzenia!")
    
   
    while wyprawa_trwa:
        liczba_krokow += 1
        print(f"\n--- KROK {liczba_krokow} ---")
        
        
        stare_x, stare_y = x, y
        stara_kondycja = kondycja
        
        
        print("Kierunki: W (góra), S (dół), A (lewo), D (prawo)")
        kierunek = input("Gdzie ma iść żółw?: ").upper()
        
        
        dystans = pobierz_liczbe("Jak duży krok chcesz zrobić (od 1 do 5 pól)?: ", 1, 5)
        
        
        if kierunek == "W":
            y += dystans  
            akcja = f"Ruch w górę o {dystans}"
        elif kierunek == "S":
            y -= dystans
            akcja = f"Ruch w dół o {dystans}"
        elif kierunek == "A":
            x -= dystans
            akcja = f"Ruch w lewo o {dystans}"
        elif kierunek == "D":
            x += dystans
            akcja = f"Ruch w prawo o {dystans}"
        else:
            akcja = "Odpoczynek (błędny klawisz)"
            dystans = 0
            print("Nieznany kierunek! Żółw stoi w miejscu.")
            
        
        kondycja -= (dystans + 2) 
        
        
        print(f"Wykonana akcja: {akcja}")
        print(f"Pozycja: ({stare_x}, {stare_y}) -> ({x}, {y})")
        print(f"Kondycja: {stara_kondycja} -> {kondycja}")
        
        
        for nazwa, poz in elementy_swiata.items():
            if x == poz[0] and y == poz[1]:
                print(f"[ODKRYCIE] Żółw stanął na polu: {nazwa}!")
                if nazwa not in odwiedzone_miejsca:
                    odwiedzone_miejsca.append(nazwa)
                
                
                if nazwa == "Oaza z czystą wodą (Bonus)":
                    kondycja += 30
                    print("Żółw gasi pragnienie! Zyskuje +30 kondycji.")
                elif nazwa == "Piaszczysta wydma (Przeszkoda)":
                    kondycja -= 20
                    print("Ciężki marsz po piasku! Traci dodatkowe -20 kondycji.")
                elif nazwa == "Ocean (CEL WYPRAWY)":
                    przyczyna_konca = "SUKCES! Żółw bezpiecznie dotarł do Oceanu!"
                    wyprawa_trwa = False
        
        
        if wyprawa_trwa and random.randint(1, 4) == 1:
            wydarzenie = random.choice(["lis", "cien"])
            if wydarzenie == "lis":
                print("[ZDARZENIE LOSOWE] Lis próbuje ugryźć żółwia! Ucieczka kosztuje 15 kondycji.")
                kondycja -= 15
                najwazniejsze_zdarzenie = "Ucieczka przed lisem"
            elif wydarzenie == "cien":
                print("[ZDARZENIE LOSOWE] Żółw schował się w cieniu skały i odpoczął! +10 kondycji.")
                kondycja += 10
                najwazniejsze_zdarzenie = "Odpoczynek w cieniu skały"
                
        
        if kondycja <= 0:
            przyczyna_konca = "PORAŻKA! Żółw opadł z sił (kondycja spadła do 0)."
            wyprawa_trwa = False
        elif x < MIN_X or x > MAX_X or y < MIN_Y or y > MAX_Y:
            przyczyna_konca = "PORAŻKA! Żółw przekroczył granice mapy i zgubił się na stałe."
            wyprawa_trwa = False

    
    print("\n=======================================================")
    print("                RAPORT KOŃCOWY WYPRAWY                 ")
    print("=======================================================")
    print(f"Imię bohatera: {imie}")
    print(f"Ustawienia startowe: Pozycja ({start_x}, {start_y}), Kondycja: {start_kondycja}")
    print(f"Ostateczna pozycja żółwia: ({x}, {y})")
    print(f"Liczba wykonanych ruchów: {liczba_krokow}")
    print(f"Pozostała kondycja: {max(0, kondycja)}")
    print(f"Odwiedzone punkty na mapie: {', '.join(odwiedzone_miejsca) if odwiedzone_miejsca else 'Brak'}")
    print(f"Główne wydarzenie na trasie: {najwazniejsze_zdarzenie}")
    print(f"WYNIK WYPRAWY: {przyczyna_konca}")
    print("=======================================================\n")
    
    
    ponownie = input("Czy chcesz uruchomić symulację od nowa? (TAK/NIE): ").upper()
    if ponownie != "TAK":
        print("Dziękujemy za udział w symulacji wędrówki żółwia!")
        break
