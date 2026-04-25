# OOP Coursework Report -- Bank Card System

## 1. Introduction

### Kas yra ši programa?

Ši programa yra paprasta banko kortelių valdymo sistema, leidžianti
kurti skirtingų tipų korteles (debetines ir kreditines), atlikti
operacijas (nuėmimas, įnešimas) ir išsaugoti duomenis į failą.

### Kaip paleisti programą?

1.  Atsisiųsti projektą iš GitHub
2.  Paleisti Python failą:

```{=html}
<!-- -->
```
    python main.py

### Kaip naudoti programą?

-   Sistema automatiškai sukuria kelias korteles
-   Atlieka operacijas:
    -   pinigų nuėmimas
    -   pinigų įnešimas
-   Išsaugo duomenis į `.csv` failą (`banko_duomenys.csv`)

------------------------------------------------------------------------

## 2. Body / Analysis

### Funkcionalumo įgyvendinimas

Programa leidžia: - Kurti skirtingų tipų korteles - Atlikti operacijas
su balansu - Saugo duomenis į CSV failą - Naudoja OOP principus ir
dizaino šabloną

------------------------------------------------------------------------

### OOP principai

#### Abstrakcija

Naudojama `BaseCard` klasė, kuri apibrėžia bendrą struktūrą ir metodus.

#### Inkapsuliacija

Balansas saugomas kaip `_balance` ir pasiekiamas tik per metodus.

#### Paveldėjimas

`DebitCard` ir `CreditCard` paveldi `BaseCard`.

#### Polimorfizmas

Skirtingos `withdraw()` implementacijos priklausomai nuo kortelės tipo.

------------------------------------------------------------------------

### Design Pattern -- Factory Method

Naudojama `CardFactory` klasė objektų kūrimui, leidžianti lengvai plėsti
sistemą.

------------------------------------------------------------------------

### Kompozicija

`Bank` klasė saugo kortelių sąrašą (`self.cards`).

------------------------------------------------------------------------

### Failų rašymas

Duomenys išsaugomi CSV formatu naudojant `csv` modulį.

------------------------------------------------------------------------

### Testavimas

Naudojamas `unittest` framework testuoti pagrindinį funkcionalumą.

------------------------------------------------------------------------

## 3. Results

-   Programa įgyvendina visus 4 OOP principus\
-   Pritaikytas Factory Method šablonas\
-   Sėkmingai veikia CSV išsaugojimas\
-   Unit testai patvirtina funkcionalumą\
-   Sistema lengvai plečiama

------------------------------------------------------------------------

## 4. Conclusions

Sukurta banko sistema demonstruoja OOP principų taikymą praktikoje.
Programa leidžia valdyti korteles, atlikti operacijas ir saugoti
duomenis.

Ateityje galima: - pridėti GUI - naudoti duomenų bazę - pridėti
operacijų istoriją
