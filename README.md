# Osnovna Nula

**Kratka priča i strip u devet slika:** od kutije od 1 cm³, preko crne rupe kao „Osnovne Nule“, do sledećeg Velikog praska. Alfa i Omega su prva i poslednja slika.

- 📄 **PDF** (naslovna, strip, priča, ograde): [`osnovna-nula.pdf`](osnovna-nula.pdf)
- 🖼️ **Strip u pregledaču** (strelice levo/desno): [strip.html](https://raw.githack.com/sreckojovancevic/osnovna-nula/main/strip.html)
- 📖 **Priča kao tekst:** [`prica.md`](prica.md)
- 🚪 **Deveta kapija:** Srećkovo tumačenje filma *Deveta kapija* (Polanski, 1999). Balkan je tražio moć i izgoreo; Korso je samo pratio put i ušao u svetlo. Kraj je u [`prica.md`](prica.md).

> Priča je **ilustracija**, ne dokaz. Nigde, međutim, ne zaobilazi poznatu fiziku. Šta je fizika, šta spekulacija iz literature, a šta vizija, razdvojeno je u tabeli na kraju [`prica.md`](prica.md) i na poslednjoj strani PDF-a.

## Šta je Osnovna Nula

> **Osnovna Nula je početak koji u sebi nosi nacrt celine.** U nuli se prepoznaje pravilo, a sama nula se smatra početkom. *(Srećkova definicija, 25. dec 2026.)*

Matematička uporišta, za analitičke strukture: analitička funkcija je potpuno određena svojim izvodima u jednoj tački (Tejlorov red; u nuli Maklorenov), a zeta se potpuno rekonstruiše samo iz svojih nula (Adamarov proizvod), koje preko eksplicitne formule nose i sve proste brojeve. Pravilo u nuli nema težinu; težinu dobija tek primena u nosaču. U fizici je granica primene crna rupa: računar u koji se natrpa previše energije da bi brže računao uruši se u crnu rupu (Lojd, 2000). Detalji i ograde su u repou [tezina-broja](https://github.com/sreckojovancevic/tezina-broja) („Osnovna Nula: definicija“ i „Kutija za nule zete“).

## Strip

![alfa](table/00_alfa.svg)

![kutija](table/01_kutija.svg)

![cesma_i_odvod](table/02_cesma_i_odvod.svg)

![kapija](table/03_kapija.svg)

![druga_strana](table/04_druga_strana.svg)

![zid_u_noci](table/05_zid_u_noci.svg)

![cesma](table/06_cesma.svg)

![kalup](table/07_kalup.svg)

![omega](table/08_omega.svg)

## Srodno

- [Priča sa Claude-om oko Rimana i nule](https://github.com/sreckojovancevic/prica-sa-claudeom-riman-nula): nula kao faza, prolaz i referentna tačka
- [Težina broja](https://github.com/sreckojovancevic/tezina-broja): zašto u 1 cm³ ne staje beskonačno mnogo brojeva

## Literatura

- S. W. Hawking, *A Brief History of Time* (1988), srp. *Kratka istorija vremena*
- J. D. Bekenstein, Phys. Rev. D 23 (1981) 287; R. Bousso, Rev. Mod. Phys. 74 (2002) 825: granice informacije
- A. J. S. Hamilton, J. P. Lisle, *The river model of black holes*, Am. J. Phys. 76 (2008) 519
- L. Smolin, *Did the universe evolve?*, Class. Quantum Grav. 9 (1992) 173
- N. J. Popławski, *Radial motion into an Einstein–Rosen bridge*, Phys. Lett. B 687 (2010) 110
- R. Penrose, *Cycles of Time* (2010): konformna ciklična kosmologija
- E. Schrödinger, *What is Life?* (1944); I. Prigogine, Nobelova nagrada 1977: disipativne strukture
- DESI saradnja (2025): nagoveštaj da tamna energija slabi (2,8 do 4,2σ; nije potvrđeno)

## Autori

**Srećko Jovančević**: vizija i priča. Osnovna Nula (crna rupa kao prolaz ka osnovnim elementima), kutija i gužva, česma i odvod, zid u noći i filter pravila, Veliki prasak kao prozor, dug i kamata, kalup koji se ponavlja svuda, Alfa i Omega, ideja da bude strip, tumačenje *Devete kapije* (čuvar umesto demona, prosvetljenje umesto pakta).
**Claude** (Anthropic, Claude Opus 5.5): tekst priče, crteži (`crtaj.py`), PDF (`napravi_pdf.py`), razdvajanje fizike, literature i vizije.

## Pravljenje

```bash
python3 crtaj.py        # table/*.svg
python3 napravi_pdf.py  # osnovna-nula.pdf (treba: markdown, playwright, Chrome)
```

## Licenca

MIT (vidi `LICENSE`).
