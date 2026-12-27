| [🇩🇪<br>**Deutsch**](README.md) | [🇬🇧<br>**English**](README.en.md) | 🇳🇱<br>**Nederlands** |
|:-:|:-:|:-:|

[![Abonneren op YouTube](https://img.shields.io/badge/YouTube-Abonneren-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-Volgen-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-Volgen-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-Volgen-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-Lezen-3b6642)](https://meinesmartewelt.de)
[![Steunen](https://img.shields.io/badge/Steunen-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

![FRITZ!Box Manager](docs/images/fritzbox_manager.webp)

# FRITZ!Box Manager

📖 Blogartikel: [https://meinesmartewelt.de](https://meinesmartewelt.de)

> *Verkorte Nederlandse versie – de volledige documentatie is de [Duitse README](README.md).*

> **Teststatus:** Gecontroleerd met een gesimuleerde TR-064-interface en met testgegevens in de browser. Waarden, eenheden en diensten van andere FRITZ!Box-modellen en FRITZ!OS-versies kunnen afwijken (zie "Bekende beperkingen").

Home Assistant-integratie met dashboardkaart voor de systeemgegevens van je FRITZ!Box, bedoeld als vervanging van de kaarten rond FRITZ!Box Tools. De kaart toont overzicht, box, internet en wifi, opent je zusterintegraties **FRITZ!Box Anrufe** (gesprekken), **FRITZ!Box Netzwerk** (netwerk) en **FRITZ!Box Ereignisse** (gebeurtenissen) als popup en heeft een instellingentab met versieweergave.

## Functies

- Overzicht (kaartjes voor Internet, Download, Upload, Wifi, Box, dataverkeer, DSL en snelle toegang – **elk kaartje is apart in of uit te schakelen**, bijv. DSL bij glasvezel), Box (model, firmware, uptime, optioneel experimentele CPU-temperatuur), Internet (status, IP's, snelheden, dataverkeer, DSL-waarden), Wifi (alle netwerken, popup, in-/uitschakelen – alleen beheerders, uitschakelen met bevestiging in twee klikken), Modules (popups van de zusterkaarten), Instellingen (versie + updatemelding, opties, onderhoud, gebeurtenissenlogboek).
- **Back-up (experimenteel, maar actief):** een back-up van de FRITZ!Box-instellingen starten en opslaan in de Home Assistant-configuratiemap – zie [EXPERIMENTELL.md](EXPERIMENTELL.md) (Duits).
- Entiteiten: sensoren, binaire sensoren, wifi-schakelaars, knoppen (herstart, opnieuw verbinden).
- Talen: Duits, Engels, Nederlands.

## Nieuw in 0.5.0

Eerste openbare versie.

- **Kaartjes apart schakelbaar.** Elk kaartje van het overzicht heeft een eigen schakelaar (`show_tile_*`). Zonder DSL (bijv. glasvezel) schakel je *DSL-lijn* uit; de DSL-waarden verdwijnen dan ook uit de categorie *Internet*.
- **Kaarteditor als accordeon.** Categorieën zijn inklapbare onderdelen in de editor; kaartjes en modules staan in hun categorie.
- **Opties gebundeld.** Optionele instellingen (CPU-temperatuur, aantal back-ups) staan in een inklapbaar onderdeel in het optiesdialoogvenster en in de kaart (*Instellingen → Opties*).
- **Wifi in HTTP-modus** toleranter: alleen de basisgegevens zijn verplicht; wordt de onversleutelde opvraging geweigerd, dan wordt eenmalig de versleutelde interface (poort 49443) gebruikt, ook bij het schakelen. **Niet getest met een echte box**, oorzaak niet bevestigd. Helpt het niet, meld dan de reden onder *Instellingen → Verbinding*.
- **CPU-temperatuur** (experimenteel, uit) wordt net als bij *FRITZ!Box Netzwerk* via de webinterface van de box gelezen. **Back-up** van boxinstellingen (experimenteel, actief): zie [EXPERIMENTELL.md](EXPERIMENTELL.md) (Duits).
- Glasvezelmodellen zonder DSL tonen "–" in plaats van nullen, en bij een lege wifi-lijst noemt de kaart de reden.

## Schermafbeeldingen

Alle afbeeldingen tonen **testgegevens** (geen echte FRITZ!Box). De badges "Experimentell" en de kaarteditor staan er niet op.

| Overzicht | Wifi-popup |
|:-:|:-:|
| ![Overzicht (testgegevens)](docs/images/overview-en.webp) | ![Wifi-popup (testgegevens)](docs/images/wlan-popup.webp) |

*(De schermafbeeldingen zijn in het Engels resp. Duits.)*

## Vereisten

Home Assistant 2025.6+, een FRITZ!Box met TR-064 en een gebruiker met de nodige rechten. De popups vereisen de zusterintegraties (optioneel).

## Installatie

**HACS:** voeg `https://github.com/Meine-smarte-Welt/fritzbox_manager` toe als aangepaste repository (categorie *Integratie*). Herstart Home Assistant.
**Handmatig:** kopieer `custom_components/fritzbox_manager` naar `config/custom_components/`.

De kaart wordt automatisch als Lovelace-resource geregistreerd (YAML-modus: voeg `/fritzbox_manager_files/fritzbox-manager-card.js` zelf toe als *module*). Herlaad de browser (Ctrl+F5).

## Instellen en kaart

*Instellingen → Apparaten & diensten → Integratie toevoegen → FRITZ!Box Manager.* Kaart:

```yaml
type: custom:fritzbox-manager-card
```

Sleutels: `title`, `show_title`, `show_overview|system|internet|wifi|modules|settings`, `show_tile_internet|download|upload|wifi|box|traffic|dsl|quick`, `default_tab`, `zoom`, `read_only`, `entry_id`, `module_*_config`, `color_*`. Zie [`examples/`](examples/). In tegenstelling tot de andere managers heeft deze kaart geen kolomlijsten en dus geen zoeken, filteren, sorteren of kolomschakelaars.

### Kaartjes in- en uitschakelen

Het overzicht bestaat uit kaartjes. Elk kaartje kan apart worden uitgeschakeld, in de grafische editor onder **Overzicht** of in YAML:

```yaml
type: custom:fritzbox-manager-card
show_tile_dsl: false      # geen DSL-waarden (overzicht en categorie "Internet"), bijv. bij glasvezel
show_tile_quick: false    # geen snelle toegang
```

Sleutels: `show_tile_internet`, `show_tile_download`, `show_tile_upload`, `show_tile_wifi`, `show_tile_box`, `show_tile_traffic`, `show_tile_dsl`, `show_tile_quick` (standaard `true`). `show_tile_dsl` verbergt de DSL-waarden ook in de categorie *Internet*. Staan alle kaartjes uit, dan toont het overzicht een melding.

### Kaarteditor

In de grafische editor zijn de categorieën samengevat als **inklapbare onderdelen (accordeon)**: *Overzicht* (met de kaartjes), *Box*, *Internet*, *Wifi*, *Modules* (met de modules) en *Instellingen*, daarna *Darstellung* (weergave), *Bearbeiten* (bewerken), en *Farben* (kleuren). De editorlabels zijn Duits.

## Services en gebeurtenissen

Services (alleen beheerders): `fritzbox_manager.set_wlan`, `reconnect`, `reboot`, `check_for_update`, `create_backup` (experimenteel, actief). Gebeurtenissen: `fritzbox_manager_internet_offline`, `_internet_online`, `_ip_changed`, `_update_available`, `_backup_created`.

## Versieweergave

De versie staat in de kaartinstellingen, in de kaarteditor en in het optiesvenster. GitHub wordt elke 12 uur gecontroleerd.

## Beveiliging

Schrijfacties alleen voor beheerders en in de backend gecontroleerd; riskante acties vragen twee klikken; alle kaarttekst wordt ge-escaped; kleuren via allowlist; `read_only` verbergt alle bediening.

## Feedback en privacy

- Feedback gaat naar `https://feedback.meinesmartewelt.de/`. Er wordt **alleen na jouw klik** op "Verzenden" verstuurd.
- Het groene vinkje stuurt project, versie, functiesleutel en de Home Assistant-versie. Het venster toont vooraf precies deze gegevens.
- Het rode kruisje, "Feedback geven" en "Wens voorstellen" openen de pagina in een venster. **De pop-up laadt feedback.meinesmartewelt.de pas na een klik.** Daar kun je tekst en afbeeldingen toevoegen.
- Er worden geen namen, entiteit-ID's, adressen of logboeken automatisch meegestuurd.
- Of je al feedback over een functie hebt gegeven, onthoudt Home Assistant in je gebruikersgegevens (`frontend/user_data`, sleutel `fritzbox_manager_feedback`), alleen voor de huidige versie.
- Tickets en hulp: [meinesmartewelt.de/meine-tickets](https://meinesmartewelt.de/meine-tickets).

## Bekende beperkingen

- **Beperkte praktijktest.** Geautomatiseerde tests gebruiken een gesimuleerde TR-064-interface en testgegevens in de browser. Waarden, eenheden en diensten van andere FRITZ!Box-modellen en FRITZ!OS-versies zijn niet gecontroleerd; meld afwijkingen als issue.
- Gast-wifi en frequentieband zijn heuristieken (bij 3+ netwerken geldt het laatste als gast; band afgeleid van het kanaal; 6 GHz niet onderscheiden).
- Geen CPU-/RAM-belasting; CPU-temperatuur alleen experimenteel via de niet-openbare webinterface van de box (standaard uit). De gebruiker heeft toegang tot de webinterface nodig; redenen staan in de kaart onder *Instellingen → Verbinding* (`cpu: web_login` = aanmelding geweigerd, `web_blocked` = aanmelding geblokkeerd, `web_unreachable` = webinterface niet bereikbaar, `web_http`/`web_no_data` = onverwacht antwoord).
- **Back-up is niet gecontroleerd:** of de box de back-up via TR-064 levert, hangt af van model, FRITZ!OS, gebruikersrechten en eventueel tweefactorbevestiging; het kan met een foutmelding eindigen. Het wachtwoord wordt niet opgeslagen – zonder kan het bestand niet op de box worden hersteld. Het bestandsformaat wordt niet gevalideerd. Herstellen gebeurt bewust alleen op de box zelf (*Systeem → Back-up*).
- Glasvezelmodellen hebben geen DSL-waarden (bijv. FRITZ!Box 5690 Pro).
- Engels en Nederlands zijn niet door moedertaalsprekers gecontroleerd.
- Popups vereisen de zusterintegraties en -kaarten; Notification Center is niet gekoppeld.

## Versiegeschiedenis

| Versie | Wijzigingen |
|---|---|
| **0.6.0** | Back-up: vraagt de box om een extra bevestiging (tweede factor), dan toont de kaart hoe je bevestigt (knop, telefoon of code uit de authenticator-app), wacht maximaal 2 minuten en kun je annuleren. Opgelost (#1): de module "Oproepen" toont live weergave, antwoordapparaat, statistieken, instellingen, filter en zoeken. |
| **0.5.1** | Experimentele functies zijn altijd actief en alleen gemarkeerd: de hoofdschakelaar, de back-upschakelaar en `show_experimental` vervallen (opgeslagen waarden worden genegeerd). Nieuw: badge "Experimentell" met groen vinkje en rood kruisje (feedback alleen na een klik), feedback, wens, lijst van experimentele functies en "Meine smarte Welt" in de instellingen, abonneer- en Linktree-hint in de dialogen, knoppen en sectie "Feedback en privacy" in de README, release-workflow. |
| **0.5.0** | Eerste openbare versie: integratie, kaart met 6 categorieën, kaartjes van het overzicht apart schakelbaar, kaarteditor met accordeon, module-popups, wifi schakelen, versieweergave, opties in een inklapbaar onderdeel. Experimenteel: back-up (actief), CPU-temperatuur (optie, uit). |

## Bestandsintegriteit

`.py`-, `.js`- en `.yaml`-bestanden dragen hun SHA256 (inhoud vanaf regel 2) in de eerste regel. JSON-bestanden:

| Bestand | SHA256 |
|---|---|
| `custom_components/fritzbox_manager/manifest.json` | `2d4e019cc097d2478f07f7d428232374f8e08fb9c8399dae15dec6c7b31c51a1` |
| `custom_components/fritzbox_manager/strings.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/icons.json` | `b8b33129c6a6251f46d807f220e325b85d5923ec945e91a33b77a1f2f529ce0e` |
| `custom_components/fritzbox_manager/translations/de.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/translations/en.json` | `cb4d3dfdcab09a8fc7d312f9d84abc67420c8bf6c59dabf923901a9357783cc5` |
| `custom_components/fritzbox_manager/translations/nl.json` | `9560c2d06b71b6cc7b2b1297456def594c8ae397586e3f87fc9a6203804daea6` |
| `hacs.json` | `360a813ce8c9ed6a42abd57d21c4b416646ffe3fe6777d8fd89145e9ef989a71` |

## Licentie

MIT, zie [LICENSE](LICENSE).
