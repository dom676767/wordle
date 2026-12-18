def tipp_auswerten(tipp, loesung):
    ergebnis = ["", "", "", "", ""]
    rest = []
    for i in range(5):
        if tipp[i] == loesung[i]:
            ergebnis[i] = "[" + tipp[i].upper() + "] "
        else:
            rest.append(loesung[i])
    for i in range(5):
        if ergebnis[i] == "":
            if tipp[i] in rest:
                ergebnis[i] = "(" + tipp[i].upper() + ") "
                rest.remove(tipp[i])
            else:
                ergebnis[i] = "-" + tipp[i].upper() + "- "
    text = ""
    for i in range(5):
        text = text + ergebnis[i]
    return text


def nochmal_fragen():
    antwort = input("Nochmals spielen? (j/n): ").lower()
    while antwort != "j" and antwort != "n":
        print("Bitte nur j oder n eingeben.")
        antwort = input("Nochmals spielen? (j/n): ").lower()
    return antwort


def statistik_anzeigen(ergebnisse):
    runden = len(ergebnisse)
    siege = 0
    summe = 0
    for versuche in ergebnisse:
        if versuche > 0:
            siege = siege + 1
            summe = summe + versuche
    print("Gespielte Runden:", runden)
    print("Siege:", siege)
    quote = round(siege / runden * 100, 1)
    print("Siegquote:", quote, "%")
    if siege > 0:
        durchschnitt = round(summe / siege, 1)
        print("Durchschnitt Versuche pro Sieg:", durchschnitt)
    else:
        print("Durchschnitt Versuche pro Sieg: keiner, noch kein Sieg") 