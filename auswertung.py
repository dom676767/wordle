def tipp_auswerten(tipp, loesung):
    ergebnis = ["", "", "", "", ""]
    for i in range(5):
        if tipp[i] == loesung[i]:
            ergebnis[i] = "[" + tipp[i].upper() + "] "
    text = ""
    for i in range(5):
        text = text + ergebnis[i]
    return text