# AppWheel Scholengroep Sint-Rembert

Interactieve versie van het AppWheel 2026-2027 (SO en BaO). Klik op een tool om de infokaart te openen:
- de cirkel waarin de tool staat (sterk ondersteund, beperkt ondersteund of inspirerend);
- een korte omschrijving;
- de taken waarbij de tool op het wiel staat;
- een knop naar het materiaal op RembertPRO.

Een klik op **VibeCode** in het midden opent het VibeCode-wiel.

© Scholengroep Sint-Rembert – Annelies Croene | CC BY-NC-SA 4.0.
Productnamen en logo's zijn eigendom van hun respectieve merkhouders en vallen niet onder deze licentie.

## Bestanden

| Bestand | Inhoud |
|---|---|
| `index.html` | De volledige pagina: opmaak, gegevens en script |
| `so.webp`, `bao.webp` | Het AppWheel voor SO en BaO |
| `vc_so.webp`, `vc_bao.webp` | Het VibeCode-wiel voor SO en BaO |
| `logo_so.png`, `logo_bao.png` | Logo Sint-Rembert (SO) en Rembert Basis (BaO) |
| `scripts/werk_lijst_bij.py` | Verwerkt een nieuwe lijst met RembertPRO-URL's en werkt het archief bij |

## Online zetten met GitHub Pages

1. Zet alle bestanden in de hoofdmap van de repository.
2. Ga naar **Settings → Pages**.
3. Kies bij **Source** voor *Deploy from a branch*, met branch `main` en map `/ (root)`.
4. Na een minuutje staat de pagina op `https://<gebruikersnaam>.github.io/<repository>/`.

Let op: op een gratis account is een GitHub Pages-site altijd openbaar, ook als de repository privé is. De links naar RembertPRO zijn dan voor iedereen zichtbaar, maar alleen te openen met een schoolaccount.

## De lijst met RembertPRO-URL's is de basis

- Elke tool met een URL in `TOOLS` is actief.
- Staat een tool op het wiel zonder URL, dan gaat hij naar het **archief** en wordt hij op het wiel gearceerd.
- Heeft een URL geen tool op het wiel, dan gaat die tool ook naar het archief.
- Het archief toont per app het schooljaar, de reden en de link naar het materiaal op RembertPRO.
- Onderaan het archief staat een controleregel: hoeveel tools er op de wielen staan, hoeveel daarvan een link hebben en hoeveel apps er in het archief zitten.

### Een nieuwe lijst verwerken

Bewaar de lijst als `lijst.txt`, met één tool per regel. Deze vormen worden herkend:

```
https://…/Bronmateriaal/Padlet
Padlet: https://…
[Padlet](https://…)
```

Voer daarna dit uit vanuit de hoofdmap van de repository:

```
python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728 --proef                 # alleen het rapport
python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728                         # aanvullen of wijzigen
python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728 --volledig              # de lijst vervangt alles
python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728 --volledig --reden "Licentie stopgezet"
```

Het script vergelijkt de lijst met het wiel en meldt:
- welke links toegevoegd, gewijzigd of weggevallen zijn;
- welke apps naar het archief gaan of eruit terugkomen;
- welke URL's bij geen enkele tool op het wiel horen.

Daarna schrijft het de blokken `TOOLS` en `ARCHIEF` in `index.html` opnieuw weg. Een app die weer in de lijst staat en op het wiel, gaat automatisch uit het archief.

## Aanpassen in `index.html`

Alles wat je wilt wijzigen, staat bovenaan het script:

- **`TOOLS`**: per tool de link naar RembertPRO, bijgewerkt door het script. Voor een aparte link per wiel gebruik je bv. `"Padlet|BaO"` als sleutel.
- **`ARCHIEF`**: de gearchiveerde apps, elk met `n` (naam), `jaar`, `reden` en `url`. Je kunt een reden ook met de hand aanpassen.
- **`DESC`**: de korte omschrijving per tool.
- **`DOELEN`**: de vraag "Wat wil je bereiken?", met per thema de doelen en per doel de tools in volgorde van hoe goed ze passen. Het advies toont alleen tools die op het gekozen wiel staan en niet gearchiveerd zijn, met de sterk ondersteunde tools eerst.
- **`VCAPPS`**: de apps op het VibeCode-wiel, met per app een naam, plaats, vak, maker, omschrijving, link naar de app en link naar RembertPRO.
- **`SPOTS`**: de klikbare plaatsen op het wiel. Die zijn berekend uit de PDF van het Canva-ontwerp. Verandert het wiel, dan moeten ze opnieuw berekend worden.
