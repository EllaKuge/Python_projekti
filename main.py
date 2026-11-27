# Treenipäiväkirja

TIEDOSTO = "treenit.csv"

# Luetaan treenit tiedostosta
def lue_tiedosto():
    treenit = []
    try:
        with open(TIEDOSTO) as tiedosto:
            for rivi in tiedosto:
                osat = rivi.strip().split(";")
                treenit.append([osat[0], int(osat[1])])
    except FileNotFoundError:
        pass
    return treenit


# Tallennetaan treenit tiedostoon
def tallenna_tiedostoon(treenit):
    with open(TIEDOSTO, "w") as tiedosto:
        for treeni in treenit:
            tiedosto.write(f"{treeni[0]};{treeni[1]}\n")


def nayta_valikko():
    print()
    print("1 - Lisää treeni")
    print("2 - Näytä treenit")
    print("3 - Yhteenveto")
    print("0 - Lopeta")


def lisaa_treeni(treenit):
    laji = input("Laji: ")
    try:
        kesto = int(input("Kesto minuutteina: "))
    except ValueError:
        print("Kesto pitää antaa numerona.")
        return
    treenit.append([laji, kesto])
    tallenna_tiedostoon(treenit)
    print("Treeni tallennettu!")


def nayta_treenit(treenit):
    if len(treenit) == 0:
        print("Ei treenejä.")
        return
    for treeni in treenit:
        print(f"{treeni[0]}, {treeni[1]} min")


# Lasketaan treenien määrä, kokonaisaika, keskiarvo ja pisin treeni
def yhteenveto(treenit):
    if len(treenit) == 0:
        print("Ei treenejä.")
        return

    yhteensa = 0
    pisin = treenit[0]
    for treeni in treenit:
        yhteensa += treeni[1]
        if treeni[1] > pisin[1]:
            pisin = treeni

    print(f"Treenejä: {len(treenit)}")
    print(f"Yhteensä: {yhteensa} min")
    print(f"Keskiarvo: {yhteensa / len(treenit):.1f} min")
    print(f"Pisin: {pisin[0]}, {pisin[1]} min")


# Pääohjelma
treenit = lue_tiedosto()

while True:
    nayta_valikko()
    valinta = input("Valinta: ")
    if valinta == "1":
        lisaa_treeni(treenit)
    elif valinta == "2":
        nayta_treenit(treenit)
    elif valinta == "3":
        yhteenveto(treenit)
    elif valinta == "0":
        print("Heippa!")
        break
    else:
        print("Tuntematon valinta.")

