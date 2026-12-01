# johannamuurinen.fi

Johanna Muurisen eduskuntavaalisivusto (Vihreät, Uusimaa, 2027).

## Tiedostot

- `index.html` – koko sivusto: etusivu, Politiikka, Kantani, Tutkimus ja Hevoset. Osiot ovat samassa tiedostossa, ja niihin pääsee osoitteilla kuten `johannamuurinen.fi/#politiikka`.
- Blogi on samassa tiedostossa: lista osoitteessa `#blogi` ja kirjoitukset omilla osoitteillaan (esim. `#planetaariset-rajat`). Ohje uuden kirjoituksen lisäämiseen on `index.html`:ssä BLOGI-kommentin kohdalla.
- `blogi/<kirjoitus>/index.html` – jakosivu: someet lukevat siitä kirjoituksen otsikon ja kuvan, ja kävijä ohjataan suoraan kirjoitukseen. Jaa somessa tämä osoite, esim. `johannamuurinen.fi/blogi/planetaariset-rajat/`.
- `kuvat/` – sivuston kuvat. `jakokuva.jpg` näkyy, kun sivun linkki jaetaan somessa.
- `fonts/` – fontit (Barlow Semi Condensed, IBM Plex Sans ja IBM Plex Mono). Ne ladataan omalta palvelimelta, joten kävijöiden tietoja ei välity Googlelle.
- `CNAME` – kertoo GitHubille, että sivu näkyy osoitteessa johannamuurinen.fi. Älä poista.
- `favicon.svg` – selaimen välilehden kuvake.
- `.nojekyll` – estää GitHubia käsittelemästä tiedostoja. Älä poista.

## Tekstin muuttaminen

Avaa `index.html` GitHubissa, paina kynäkuvaketta ja etsi muutettava teksti (Ctrl/Cmd + F). Tallenna painamalla *Commit changes*. Sivu päivittyy minuutin parin kuluttua.
