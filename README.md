# johannamuurinen.fi

Johanna Muurisen eduskuntavaalisivusto (Vihreät, Uusimaa, 2027).

## Tiedostot

- `index.html` – koko sivusto: etusivu, Politiikka, Kantani, Tutkimus ja Hevoset. Osiot ovat samassa tiedostossa, ja niihin pääsee osoitteilla kuten `johannamuurinen.fi/#politiikka`.
- `blogi/` – blogi. Lista on osoitteessa `johannamuurinen.fi/blogi/` ja jokainen kirjoitus omalla sivullaan, esim. `johannamuurinen.fi/blogi/ratkaisuja-lannasta/`. Osoiterivin osoitteen voi kopioida suoraan someen, ja jakoon tulee kirjoituksen oma otsikko ja kuva. Vanhat osoitteet `#blogi` ja `#planetaariset-rajat` ohjautuvat uusille sivuille.
- `_blogi/` – blogin lähteet: jokainen kirjoitus on oma tiedostonsa (`<osoite>.html`), jonka alussa on otsikko, päiväys, kuvaus ja jakokuva. `_blogi/rakenna.py` tekee niistä blogin sivut, kopioi ulkoasun etusivulta ja päivittää etusivun blogi-noston. Ajetaan komennolla `python3 _blogi/rakenna.py` aina, kun kirjoitus lisätään tai etusivun ulkoasu muuttuu.
- `kuvat/` – sivuston kuvat. `jakokuva.jpg` näkyy, kun sivun linkki jaetaan somessa; blogikirjoituksilla on omat jakokuvansa (`blogi-<kirjoitus>.jpg`).
- `fonts/` – fontit (Barlow Semi Condensed, IBM Plex Sans ja IBM Plex Mono). Ne ladataan omalta palvelimelta, joten kävijöiden tietoja ei välity Googlelle.
- `CNAME` – kertoo GitHubille, että sivu näkyy osoitteessa johannamuurinen.fi. Älä poista.
- `favicon.svg` – selaimen välilehden kuvake.
- `.nojekyll` – estää GitHubia käsittelemästä tiedostoja. Älä poista.

## Tekstin muuttaminen

Avaa `index.html` GitHubissa, paina kynäkuvaketta ja etsi muutettava teksti (Ctrl/Cmd + F). Tallenna painamalla *Commit changes*. Sivu päivittyy minuutin parin kuluttua.
