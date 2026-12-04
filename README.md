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

## Online zetten met GitHub Pages

1. Zet alle bestanden in de hoofdmap van de repository.
2. Ga naar **Settings → Pages**.
3. Kies bij **Source** voor *Deploy from a branch*, met branch `main` en map `/ (root)`.
4. Na een minuutje staat de pagina op `https://<gebruikersnaam>.github.io/<repository>/`.

Let op: op een gratis account is een GitHub Pages-site altijd openbaar, ook als de repository privé is. De links naar RembertPRO zijn dan voor iedereen zichtbaar, maar alleen te openen met een schoolaccount.

## Aanpassen in `index.html`

Alles wat je wilt wijzigen, staat bovenaan het script:

- **`LINKS`**: per tool de link naar RembertPRO. Voor een aparte link per wiel gebruik je bv. `"Padlet|BaO"` als sleutel.
- **`DESC`**: de korte omschrijving per tool.
- **`VCAPPS`**: de apps op het VibeCode-wiel, met per app een naam, plaats, vak, maker, omschrijving, link naar de app en link naar RembertPRO.
- **`SPOTS`**: de klikbare plaatsen op het wiel. Die zijn berekend uit de PDF van het Canva-ontwerp. Verandert het wiel, dan moeten ze opnieuw berekend worden.
