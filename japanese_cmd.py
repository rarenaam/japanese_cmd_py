import random
import csv
from collections import Counter
from itertools import filterfalse
import time
import math
import os
import sys

hint = 2
test_mode = True
oefenen = False
nl_jp = False
nwoorden = 0

# class
class Woord:
    def __init__(self, jp, nl, romaji, categorie, taal, hoofdklank):
        self.jp = jp
        self.nl = nl
        self.romaji = romaji
        self.categorie = categorie
        self.taal = taal
        self.hoofdklank = hoofdklank

    def check_antwoord(self, antwoord):
        if nl_jp:
            return antwoord.lower().strip() == self.jp
        else:
            return antwoord.lower().strip() == self.nl

    def hint(self):
        if nl_jp:
            return woord.romaji[:hint]
        else:
            return woord.romaji[:hint]

    def help(self):
        if nl_jp:
            return self.jp
        else:
            return self.nl

    def voortgang(self, goed, fout):
        totaal = goed + fout
        perc = round(goed / max(totaal, 1) * 100)
        groen = round(goed / max(totaal, 1) * 10)
        rood = 10 - groen
        print(f"Score: {goed} goed, {fout} fout ({perc}%)")
        print("Score: " + "🟢️" * groen + "🔴" * rood)

# CSV inlezen
woorden = []
with open("woorden.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        woorden.append(Woord(row["jp"], row["nl"], row["romaji"], row["catagorie"], row["taal"], row["hoofdklank"]))

print("Wil je nederlands -> japans leren of")
print("       japans     -> nederlands leren")
while True:
    jp_of_nl = input(
        "type 'jp' als je het japans wilt produceren en 'nl' als je het nederlands wilt produceren: ").lower().strip()
    if jp_of_nl == "jp":
        nl_jp = True
        print()
        break
    elif jp_of_nl == "nl":
        nl_jp = False
        print()
        break
    else:
        print("probeer 'nl' of 'jp' te typen")
        print()

# vragen of je toets of stampen wilt
print("Wat wil je vandaag doen?")
print("Een toets maken of woorden stampen?")
print()
keuze = input("type 'toets' of 'woorden': ").lower().strip()
print()
while True:

    if keuze == "toets":
        test_mode = True
        break
    elif keuze == "woorden":
        test_mode = False
        break
    else:
        print("type 'toets' of 'woorden'")
        keuze = input("Een toets maken of woorden stampen ").lower().strip()
        print()

# als je toets wilt doen hoeveel wooden wil je in de toets
if test_mode:
    while True:
        nwoorden = input("Hoeveel woorden wil je toetsen? ")
        if nwoorden.isdigit() and int(nwoorden) > 0:
            break
        else:
            print("Dit is geen heel getal groter dan 0!")

# als je stampen kiest is woorden hoveelheid 9.999.999
if not test_mode:
    while True:
        print("Wil je een specifieke hoeveelheid aan woorden leren of wil je zelf kiezen om te stoppen?")
        stampen_keuze = input("laat leeg om zelf te kiezen wanneer je stop of type een getal: ")
        if not stampen_keuze == "":
            if stampen_keuze.isdigit() and int(stampen_keuze) > 0:
                nwoorden = stampen_keuze
                break
            else:
                print("Dit is geen heel getal groter dan 0!")
        else:
            nwoorden = 9999999
            break

# Optioneel: gebruiker kiest categorie
while True:
    print()
    print(
        "Beschikbare categorieën: drinken, voedsel, lichaam, literatuur, emotie, school, cultuur, natuur, transport, kleding, sport, groeten, familie, tijd, katakana, hiragana, alfabet, katakana alfabet, hiragana alfabet of overig")
    gekozen_categorie = input("Welke categorie wil je oefenen? (laat leeg voor alles): ").lower().strip()
    print()
    if gekozen_categorie == "hiragana alfabet" or gekozen_categorie == "katakana alfabet":

        while True:

            specifiek = input(f"Wil je een specifieke rij leren in de {gekozen_categorie}, ja of nee? ").lower().strip()
            print()

            if specifiek == "ja":
                while True:
                    geldige_hoofdklanken = ["a", "ka", "sa", "ta", "na", "ma", "ha", "wa", "ra", "ya", ]
                    hoofdklank_keuze = input(f"Welke hoofdklank(en) wil je leren? {geldige_hoofdklanken}: ")
                    print()
                    gekozen_rijen = [r.strip() for r in hoofdklank_keuze.split(",")]
                    ongeldige_rijen = [r for r in gekozen_rijen if r not in geldige_hoofdklanken]
                    if ongeldige_rijen:
                        print(f"Ongeldige Hopofdklanken: {', '.join(ongeldige)}, kies opnieuw!")

                    else:
                        woorden = [w for w in woorden if
                                   w.hoofdklank.lower() in gekozen_rijen and w.categorie == gekozen_categorie]
                        print(f"{len(woorden)} woorden geselecteerd voor de rijen: {', '.join(gekozen_rijen)}")
                        break

                print()
                break

            elif specifiek == "nee":
                print()
                woorden = [w for w in woorden if w.categorie.lower() == gekozen_categorie]
                break
            else:
                print("probeer 'ja' of 'nee' te typen!")
            break
        break

    elif gekozen_categorie == "katakana" or gekozen_categorie == "hiragana":
        woorden = [w for w in woorden if w.taal == gekozen_categorie]
        break

    elif gekozen_categorie:
        gefilterde_categorie = [w for w in woorden if w.categorie.lower() == gekozen_categorie]
        if gefilterde_categorie:
            woorden = gefilterde_categorie
            break
        else:
            print("Geen woorden in die categorie gevonden, probeer het opnieuw")

    else:
        break

# variabelen
goed = 0
fout = 0
woorden_getoetst = 0
woorden_gehad = []
woorden_niet_gehad = []
woorden_fout = []
woorden_goed = []

# stopt alle woorden in de lijst woorden_gehad
for woord in woorden:
    woorden_niet_gehad.append(woord)

# hele loop
tijd = time.time()
while True:

    # checked of woorden_niet_gehad leeg is zo ja vult hij ze weer bij en maakt de lijst woorden_gehad leeg

    if not woorden_niet_gehad and not oefenen:
        woorden_niet_gehad.extend(woorden_gehad)
        woorden_gehad.clear()
        print("Je hebt alle woorden/letters gehad!")
    if oefenen:
        woorden_gehad.clear()
        woorden_niet_gehad.clear()
        woorden_goed.clear()
        woorden_niet_gehad = woorden_fout.copy()
        woorden_fout.clear()
        nwoorden = 2 * len(woorden_niet_gehad)
        woorden_niet_gehad = woorden_niet_gehad * 2
        oefenen = False

    # pakt een random woord uit woorden_niet_gehad en stop hem in woorden_gehad
    hint = 2
    woord = random.choice(woorden_niet_gehad)
    woorden_getoetst += 1
    woorden_niet_gehad.remove(woord)
    woorden_gehad.append(woord)
    if oefenen:
        test_mode = False

    # loop met commands en fout en goed
    while True:
        if nl_jp:
            answer = input(f"{woord.nl}: ").lower().strip()
        else:
            answer = input(f"{woord.jp}: ").lower().strip()

        # hint command
        if answer == "hint":
            if test_mode:
                print("Je mag geen hints, help of voortgang krijgen.")
            if not test_mode:
                print(f"Romaji: {woord.hint()}")
                hint += 2

        # help command
        elif answer == "help":
            if test_mode:
                print("Je mag geen hints, help of voortgang krijgen.")
            else:
                print(f"Nederlands: {woord.help()}")


        # 1e stop command
        elif answer == "stop":
            break

        # score comamand
        elif answer == "voortgang":
            if test_mode:
                print()
                print("Je mag geen hints, help of voortgang krijgen.")
            else:
                woord.voortgang()
                print()

        # cheked of het antwoord goed is zo niet doet hij de loop opnieuw
        elif woord.check_antwoord(answer):
            woorden_goed.append(woord)
            goed += 1
            print()
            break
        else:
            if not test_mode:
                fout += 1
                print(f"Helaas, {answer} is niet goed!")
                woorden_fout.append(woord)
            else:
                print()
                fout += 1
                woorden_fout.append(woord)
                break

        # stop de loop als je de hoeveelhied aan gekozen woorden hebt bereikt
        if woorden_getoetst >= int(nwoorden):
            break

    # laat de resultaten van de toets zien en de woorden stampen
    if woorden_getoetst >= int(nwoorden) or answer == "stop":
        eind = time.time()
        duur = eind - tijd
        goed_teller = Counter(woorden_goed)
        fout_teller = Counter(woorden_fout)
        print("--------------------------------------------------------")
        woord.voortgang(goed, fout)
        print()
        print("de woorden die je goed hebt zijn:")
        if nl_jp:
            for woord_obj, aantal in goed_teller.items():
                print(f"{woord_obj.nl} - {woord_obj.jp}: {aantal}")
            print()
            print("de woorden die je fout had zijn:")
            for woord_obj, aantal in fout_teller.items():
                print(f"{woord_obj.nl} - {woord_obj.jp}: {aantal}")
        else:
            for woord_obj, aantal in goed_teller.items():
                print(f"{woord_obj.jp} - {woord_obj.nl}: {aantal}")
            print()
            print("de woorden die je fout had zijn:")
            for woord_obj, aantal in fout_teller.items():
                print(f"{woord_obj.jp} - {woord_obj.nl}: {aantal}")

        print()
        print(f"Je deed er in totaal {math.floor(duur / 60)} minuten en {round(duur % 60, 1)} seconde over.")
        print(f"Gemiddeld deed je per woord er {round(duur / woorden_getoetst, 1)} seconde over")
        print("--------------------------------------------------------")
        print()

        if woorden_fout:
            print("Wil je je foute woorden oefenen?")
            print()
            while True:
                oefenen_jn = input("type 'ja' of 'nee': ").lower().strip()
                if oefenen_jn == "ja":
                    oefenen = True
                    break
                elif oefenen_jn == "nee":
                    oefenen = False
                    break
                else:
                    print("Probeer opnieuw met 'ja' of 'nee' te antwoorden!")
                    print()

        if not oefenen:
            break
