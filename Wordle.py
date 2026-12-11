import random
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


print(wort_waehlen(wortliste))