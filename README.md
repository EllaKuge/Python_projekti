# Treenipäiväkirja/Python projekti
Projektin nimi on Treenipäiväkirja ja projektiin on osallistunut Ella Kugler ja Lea Salonen.

## Demo-linkki:  
Pääset sivustolleni osoitteessa [google.com](https://google.com)
Jos tehdään video, niin linkki siihen varmaan tähän kohtaan?

## Työmäärän jakautuminen  
Työ jaettiin ideoimalla sovellus, jonka ideoinnista vastasi Lea. Ella aloitti Githubiin ja VSC tutustumisen, ja aloitti README-tiedoston kirjoittamisen. Koodi kirjoitettiin yhteistuumin ja tekoälyn sparraamana. Testattiin yhdessä sovelluksen toimivuus.

## Sisällysluettelo:

- [Tietoa sovelluksesta](#tietoa-sovelluksesta)  
- [Kuvakaappaukset](#kuvakaappaukset)  
- [Teknologiat](#teknologiat)  
- [Asennus](#asennus)  
- [Suunnitelma / Vuokaavio](#suunnittelu)  
- [Tila](#tila)  
- [Lähteet ja tekijät](#lähteet-ja-tekijät)  
- [Lisenssi](#lisenssi)  

## Tietoa sovelluksesta  
Treenipäiväkirja on sovellus, jolla kirjataan treenejä ja katsotaan yhteenvetoa:

1 - Lisää treeni  
2 - Näytä treenit  
3 - Yhteenveto  
0 - Lopeta  
Valinta: 1  
Laji: juoksu  
Kesto minuutteina: 45  
Treeni tallennettu!  


Ominaisuudet ja niissä käytetyt kurssin asiat:

Valikko pyörii, kunnes käyttäjä valitsee 0: while, if/elif, break.
Lisää treeni: kysyy lajin ja keston ja lisää ne listaan. Jos kesto ei ole numero, ohjelma antaa virheilmoituksen eikä kaadu: input, int(), try/except.
Näytä treenit: tulostaa kaikki treenit siistinä listana: for, f-merkkijonot.
Yhteenveto: näyttää treenien määrän, kokonaisminuutit, keskiarvon ja pisimmän treenin: laskurit, sum(), len(), max().
Tallennus: treenit tallentuvat CSV-tiedostoon, josta ne luetaan ohjelman käynnistyessä, joten tiedot säilyvät: tiedostojen lukeminen ja kirjoittaminen.

## Kuvakaappaukset  
Testattiin sovelluksen toimivuus syöttämällä lajeja ja niiden kestoa minuutteina. Toimivuutta testattiin useampana kertana, ja jokainen syöttö tallentuu CSV-tiedostoon. Siksi jokaista syöttöä ei kuvakaappauksessa näy, ja täten kesto ei täsmää kuvakaappauksessa näkyvillä syötöillä.

Kuvakaappaus toimivasta sovelluksesta.

![Kuva](Sovellustestaus.png)

Kuvakaappaus CSV-tiedostosta, jossa näkyy kaikki tallenetut syötöt.

![Kuva](Csvkuvakaappaus.png)

## Teknologiat  
Kuvaile, mitä teknologioita käytettiin ja mikä rooli niillä oli projektissa.  
Käytin seuraavia teknologioita: `html`, `css`, ...
## Käytetyt teknologiat

Sovellus on toteutettu Python-ohjelmointikielellä. Treenitiedot tallennetaan pysyvästi CSV-tiedostoon (`treenit.csv`), jota luetaan ja kirjoitetaan Pythonin `csv`-moduulilla. Tiedoston olemassaolo tarkistetaan `os`-moduulilla. Ohjelmaa käytetään komentoriviltä, ja sen käyttöliittymä on tekstipohjainen. Ohjelman rakenne ja toimintalogiikka suunniteltiin vuokaaviolla ennen koodausta. Projektin versionhallinnassa ja julkaisussa käytettiin Gitiä ja GitHubia.

Ohjelmassa käytettiin funktioita, `while`-silmukkaa valikon toistamiseen sekä `if / elif / else` -ehtolauseita valintojen käsittelyyn ja virheenkäsittelyyn. Treenitiedot säilytetään listoissa ja sanakirjoissa, ja käyttäjän syötteet luetaan `input()`-funktiolla.

## Suunnittelu
Kuvaile, miten lähestyit ongelmaa tai sovelluksen suunnittelua. Lisää tähän vuokaavio sovelluksen toiminnasta.
## Vuokaavio

![Vuokaavio](Treenipaivakirja_vuokaavio.drawio.png)

## Tila  
[Projektin nimi] on vielä työn alla. `Versio 2` julkaistaan pian.

## Lähteet ja tekijät  
Lista osallistujista ja lähteistä, joita käytit projektin aikana. Mainitse myös, jos käytit ChatGPT:tä tai muita tekoälytyökaluja ja miten ne auttoivat sinua.

- Ella Kugler
- Lea Salonen
- Claudea hyödynnettiin koodin virheiden löytämisessä sekä ideoinnissa.
- Mooc-kurssin sisältö
- [Python Functions](https://www.w3schools.com/python/python_functions.asp) Lähde Mooc-osan 6 tueksi, jotta osattiin eriyttää ohjelman toiminnallisuutta pienempiin palasiin.

## Lisenssi  
Valitse projektiisi sopiva lisenssi tämän [ohjeen](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-license-to-a-repository) avulla.

Esimerkki: MIT-lisenssi © [tekijä](author.com)
