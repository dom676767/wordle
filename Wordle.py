import random  # Zufall laden
from auswertung import tipp_auswerten, nochmal_fragen, statistik_anzeigen  # Teil B holen

wortliste = [  # Alle Woerter
    "apfel", "blume", "stuhl", "tisch", "katze",  # Woerter 1-5
    "pferd", "wolke", "sonne", "regen", "licht",  # Woerter 6-10
    "nacht", "kerze", "brief", "insel", "vogel",  # Woerter 11-15
    "stein", "feuer", "wagen", "zebra", "pizza",  # Woerter 16-20
    "tiger", "hafen", "kugel", "leder", "mauer",  # Woerter 21-25
    "nebel", "onkel", "pilot", "radio", "salat",  # Woerter 26-30
    "sport", "tasse", "decke", "birne", "beere",  # Woerter 31-35
    "karte", "kette", "lampe", "maske", "nadel",  # Woerter 36-40
    "palme", "adler", "engel", "eimer", "gabel",  # Woerter 41-45
    "hotel", "jacke", "kamel", "stern", "honig",  # Woerter 46-50
]  # Liste Ende


def wort_waehlen(liste):  # Wort aussuchen
    return random.choice(liste)  # Zufallswort


def tipp_eingeben():  # Tipp abfragen
    tipp = input("Dein Tipp: ").lower()  # Eingabe klein
    while len(tipp) != 5 or not tipp.isalpha():  # Ungueltig?
        print("Ungültig! Bitte genau 5 Buchstaben eingeben.")  # Fehlermeldung
        tipp = input("Dein Tipp: ").lower()  # Neu fragen
    return tipp  # Gueltiger Tipp


def runde_spielen(loesung):  # Eine Runde
    for versuch in range(1, 7):  # Max. 6 Versuche
        print("Versuch", versuch, "von 6")  # Versuch anzeigen
        tipp = tipp_eingeben()  # Tipp holen
        print(tipp_auswerten(tipp, loesung))  # Hinweise zeigen
        if tipp == loesung:  # Erraten?
            if versuch == 1:  # Im 1. Versuch?
                print("Gewonnen! Du hast es im 1. Versuch geschafft!")  # Sofort gewonnen
            else:  # Spaeter erraten
                print("Gewonnen! Du hast", versuch, "Versuche gebraucht.")  # Sieg-Meldung
            return versuch  # Versuche zurueck
    print("Verloren! Das Wort war:", loesung.upper())  # Loesung zeigen
    return 0  # 0 = verloren


def regeln_anzeigen():  # Regeln zeigen
    print("")  # Leerzeile
    print("===== Regeln =====")  # Titel
    print("Errate das Wort mit 5 Buchstaben. Du hast 6 Versuche.")  # Spielziel
    print("[X] = richtiger Buchstabe an der richtigen Stelle")  # Gruen erklaeren
    print("(X) = Buchstabe kommt im Wort vor, aber an einer anderen Stelle")  # Gelb erklaeren
    print("-X- = Buchstabe kommt im Wort nicht vor")  # Grau erklaeren
    print("")  # Leerzeile


def menue_waehlen():  # Menue anzeigen
    print("1 = Spielen")  # Option 1
    print("2 = Regeln anzeigen")  # Option 2
    print("3 = Beenden")  # Option 3
    wahl = input("Deine Wahl: ")  # Wahl abfragen
    while wahl != "1" and wahl != "2" and wahl != "3":  # Ungueltig?
        print("Bitte nur 1, 2 oder 3 eingeben.")  # Fehlermeldung
        wahl = input("Deine Wahl: ")  # Neu fragen
    return wahl  # Wahl zurueck


print("Willkommen bei Wordle!")  # Begruessung
ergebnisse = []  # Leere Liste
wahl = ""  # Noch keine Wahl
while wahl != "3":  # Bis Beenden
    wahl = menue_waehlen()  # Menue zeigen
    if wahl == "1":  # Spielen?
        nochmal = "j"  # Start mit j
        while nochmal == "j":  # Solange j
            loesung = wort_waehlen(wortliste)  # Neues Wort
            ergebnis = runde_spielen(loesung)  # Runde spielen
            ergebnisse.append(ergebnis)  # Ergebnis merken
            nochmal = nochmal_fragen()  # Frage nochmals
    elif wahl == "2":  # Regeln?
        regeln_anzeigen()  # Regeln zeigen
if len(ergebnisse) > 0:  # Runde gespielt?
    statistik_anzeigen(ergebnisse)  # Statistik zeigen
print("Tschuess!")  # Verabschiedung






