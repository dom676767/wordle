import random
from auswertung import tipp_auswerten, statistik_anzeigen

wortliste = [
    "apfel", "blume", "stuhl", "tisch", "katze",
    "pferd", "wolke", "sonne", "regen", "licht",
    "nacht", "kerze", "brief", "insel", "vogel",
    "stein", "feuer", "wagen", "zebra", "pizza",
    "tiger", "hafen", "kugel", "leder", "mauer",
    "nebel", "onkel", "pilot", "radio", "salat",
    "sport", "tasse", "decke", "birne", "beere",
    "karte", "kette", "lampe", "maske", "nadel",
    "palme", "adler", "engel", "eimer", "gabel",
    "hotel", "jacke", "kamel", "stern", "honig",
]


def wort_waehlen(liste):
    return random.choice(liste)


def tipp_eingeben():
    tipp = input("Dein Tipp: ").lower()
    while len(tipp) != 5 or not tipp.isalpha():
        print("Ungültig! Bitte genau 5 Buchstaben eingeben.")
        tipp = input("Dein Tipp: ").lower()
    return tipp


def runde_spielen(loesung):
    for versuch in range(1, 7):
        print("Versuch", versuch, "von 6")
        tipp = tipp_eingeben()
        print(tipp_auswerten(tipp, loesung))
        if tipp == loesung:
            if versuch == 1:
                print("Gewonnen! Du hast es im 1. Versuch geschafft!")
            else:
                print("Gewonnen! Du hast", versuch, "Versuche gebraucht.")
            return versuch
    print("Verloren! Das Wort war:", loesung.upper())
    return 0


def regeln_anzeigen():
    print("")
    print("===== Regeln =====")
    print("Errate das Wort mit 5 Buchstaben. Du hast 6 Versuche.")
    print("[X] = richtiger Buchstabe an der richtigen Stelle")
    print("(X) = Buchstabe kommt im Wort vor, aber an einer anderen Stelle")
    print("-X- = Buchstabe kommt im Wort nicht vor")
    print("")


def menue_waehlen():
    print("1 = Spielen")
    print("2 = Regeln anzeigen")
    print("3 = Beenden")
    wahl = input("Deine Wahl: ")
    while wahl != "1" and wahl != "2" and wahl != "3":
        print("Bitte nur 1, 2 oder 3 eingeben.")
        wahl = input("Deine Wahl: ")
    return wahl


print("Willkommen bei Wordle!")
ergebnisse = []
wahl = ""
while wahl != "3":
    wahl = menue_waehlen()
    if wahl == "1":
        loesung = wort_waehlen(wortliste)
        ergebnis = runde_spielen(loesung)
        ergebnisse.append(ergebnis)
    elif wahl == "2":
        regeln_anzeigen()
if len(ergebnisse) > 0:
    statistik_anzeigen(ergebnisse)
print("Tschuess!") 





