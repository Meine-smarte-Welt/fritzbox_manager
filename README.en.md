| [🇩🇪<br>**Deutsch**](README.md) | 🇬🇧<br>**English** | [🇳🇱<br>**Nederlands**](README.nl.md) |
|:-:|:-:|:-:|

[![Subscribe on YouTube](https://img.shields.io/badge/YouTube-Subscribe-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-Follow-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-Follow-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-Read-3b6642)](https://meinesmartewelt.de)
[![Support](https://img.shields.io/badge/Support-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

![FRITZ!Box Manager](docs/images/fritzbox_manager.webp)

# FRITZ!Box Manager

📖 Blog post: [https://meinesmartewelt.de](https://meinesmartewelt.de)

> *Short English version – the complete documentation is the [German README](README.md).*

> **Test status:** Checked against a simulated TR-064 interface and with test data in the browser. Values, units and services of other FRITZ!Box models and FRITZ!OS versions may differ (see "Known limitations").

Home Assistant integration with a dashboard card for your FRITZ!Box system data, meant as a replacement for the FRITZ!Box Tools cards. It shows overview, box, internet and Wi-Fi, opens your sibling integrations **FRITZ!Box Anrufe** (calls), **FRITZ!Box Netzwerk** (network) and **FRITZ!Box Ereignisse** (events) as popups, and has a settings tab with version display.

## Features

- Overview (cards for Internet, Download, Upload, Wi-Fi, Box, data volume, DSL and quick access – **each card can be switched on or off individually**, e.g. DSL on fibre), Box (model, firmware, uptime, optional experimental CPU temperature), Internet (status, IPs, rates, traffic, DSL values), Wi-Fi (all networks, popup, switch on/off – admins only, two-click confirm for switching off), Modules (popups of the sibling cards), Settings (version + update hint, options, maintenance, event log).
- **Backup (experimental, but active):** trigger a backup of the FRITZ!Box settings and store it in the Home Assistant config folder – see [EXPERIMENTELL.md](EXPERIMENTELL.md) (German).
- Entities: sensors, binary sensors, Wi-Fi switches, buttons (reboot, reconnect).
- Languages: German, English, Dutch.

## What's new in 0.5.0

First public release.

- **Cards individually switchable.** Every overview card has its own switch (`show_tile_*`). Without DSL (e.g. fibre) switch off *DSL line*; the DSL values then disappear from the *Internet* category too.
- **Card editor as accordion.** Categories are collapsible sections in the editor; cards and modules sit in their category.
- **Options grouped.** Optional settings (CPU temperature, backups to keep) are in a collapsible section in the options dialog and in the card (*Settings → Options*).
- **Wi-Fi in HTTP mode** more tolerant: only the basic network data is mandatory; if the unencrypted query is refused, the encrypted interface (port 49443) is used once, also for switching. **Unverified on a real box**, cause unconfirmed. If it does not help, please report the reason shown under *Settings → Connection*.
- **CPU temperature** (experimental, off) is read from the box's web interface like *FRITZ!Box Netzwerk*. **Backup** of box settings (experimental, active): see [EXPERIMENTELL.md](EXPERIMENTELL.md) (German).
- Fibre models without DSL show "–" instead of zeros, and an empty Wi-Fi list names the reason.

## Screenshots

All images show **test data** (no real FRITZ!Box). The "Experimentell" badges and the card editor are not shown.

| Overview | Wi-Fi popup |
|:-:|:-:|
| ![Overview (test data)](docs/images/overview-en.webp) | ![Wi-Fi popup (test data)](docs/images/wlan-popup.webp) |

*(The Wi-Fi popup screenshot is the German one.)*

## Requirements

Home Assistant 2025.6+, a FRITZ!Box with TR-064 enabled and a user with the needed rights. The popups need the sibling integrations (optional).

## Installation

**HACS:** add `https://github.com/Meine-smarte-Welt/fritzbox_manager` as custom repository (category *Integration*). Restart Home Assistant.
**Manual:** copy `custom_components/fritzbox_manager` to `config/custom_components/`.

The card is registered as a Lovelace resource automatically (YAML mode: add `/fritzbox_manager_files/fritzbox-manager-card.js` as *module* yourself). Reload the browser (Ctrl+F5).

## Setup and card

*Settings → Devices & services → Add integration → FRITZ!Box Manager.* Card:

```yaml
type: custom:fritzbox-manager-card
```

Keys: `title`, `show_title`, `show_overview|system|internet|wifi|modules|settings`, `show_tile_internet|download|upload|wifi|box|traffic|dsl|quick`, `default_tab`, `zoom`, `read_only`, `entry_id`, `module_*_config`, `color_*`. See [`examples/`](examples/). Unlike the other managers this card has no column lists, so there is no search, filter, sort or column switches.

### Switching cards on and off

The overview consists of cards. Each one can be switched off individually, in the visual editor under **Overview** or in YAML:

```yaml
type: custom:fritzbox-manager-card
show_tile_dsl: false      # no DSL values (overview and "Internet" category), e.g. on fibre
show_tile_quick: false    # no quick access
```

Keys: `show_tile_internet`, `show_tile_download`, `show_tile_upload`, `show_tile_wifi`, `show_tile_box`, `show_tile_traffic`, `show_tile_dsl`, `show_tile_quick` (default `true`). `show_tile_dsl` also hides the DSL values in the *Internet* category. If all cards are off, the overview shows a hint.

### Card editor

In the visual editor the categories are grouped as **collapsible sections (accordion)**: *Overview* (with its cards), *Box*, *Internet*, *Wi-Fi*, *Modules* (with the modules) and *Settings*, followed by *Darstellung* (appearance), *Bearbeiten* (editing) and *Farben* (colors). The editor labels are German.

## Services and events

Services (admin only): `fritzbox_manager.set_wlan`, `reconnect`, `reboot`, `check_for_update`, `create_backup` (experimental, active). Events: `fritzbox_manager_internet_offline`, `_internet_online`, `_ip_changed`, `_update_available`, `_backup_created`.

## Version display

The version is shown in the card settings, in the card editor and in the options dialog. GitHub is checked every 12 hours.

## Security

Write actions are admin-only and validated in the backend; risky actions need two clicks; all card text is escaped; colours are allow-listed; `read_only` hides all controls.

## Feedback and privacy

- Feedback goes to `https://feedback.meinesmartewelt.de/`. Something is sent **only after you click** "Send" or "Submit".
- The green check mark sends the project, version, feature key and the Home Assistant version. The window shows exactly these details beforehand.
- The red cross, "Give feedback" and "Suggest a wish" open the page in a window. **The popup only loads feedback.meinesmartewelt.de after a click.** There you can add text and images.
- No names, entity IDs, addresses or logs are sent automatically.
- Whether you already gave feedback on a feature is remembered by Home Assistant in your user data (`frontend/user_data`, key `fritzbox_manager_feedback`), for the current version only.
- Tickets and help: [meinesmartewelt.de/meine-tickets](https://meinesmartewelt.de/meine-tickets).

## Known limitations

- **Limited real-world testing.** Automated tests use a simulated TR-064 interface and browser test data. Values, units and services of other FRITZ!Box models and FRITZ!OS versions are unverified; please report differences as an issue.
- Guest Wi-Fi and frequency band are heuristics (with 3+ networks the last one counts as guest; band derived from channel; 6 GHz not distinguished).
- No CPU/RAM load; CPU temperature only experimentally via the box's undocumented web interface (off by default). The user needs web interface access; reasons are shown in the card under *Settings → Connection* (`cpu: web_login` = login rejected, `web_blocked` = login blocked, `web_unreachable` = web interface not reachable, `web_http`/`web_no_data` = unexpected reply).
- **Backup is unverified:** whether the box delivers the backup via TR-064 depends on model, FRITZ!OS, user rights and possibly two-factor confirmation; it may end with an error message. If the box asks for a confirmation, do it within 2 minutes with a button on the box the phone code or the authenticator app code. For the app code the backup goes through the web interface, which AVM does not document; the app secret is not stored. Scheduled backups via automation then need you to confirm. The password is not stored – without it the file cannot be restored on the box. The file format is not validated. Restoring is deliberately done on the box only (*System → Backup*).
- Fibre models have no DSL values (e.g. FRITZ!Box 5690 Pro).
- English and Dutch are not reviewed by native speakers.
- Popups need the sibling integrations and cards; Notification Center is not connected.

## Version history

| Version | Changes |
|---|---|
| **0.6.0** | Backup: if the box asks for an additional confirmation (second factor), the card shows how to confirm (button, phone or authenticator app code), waits up to 2 minutes and lets you cancel. Fixed (#1): the "Calls" module shows live view, answering machine, statistics, settings, filter and search. |
| **0.5.1** | Experimental features are always active and only marked: the master switch, the backup switch and `show_experimental` are gone (stored values are ignored). New: "Experimentell" badge with green check mark and red cross (feedback only after a click), feedback, wishes, list of experimental features and "Meine smarte Welt" in the settings, subscribe and Linktree hint in the dialogs, buttons and "Feedback and privacy" section in the README, release workflow. |
| **0.5.0** | First public release: integration, card with 6 categories, overview cards individually switchable, card editor with accordion, module popups, Wi-Fi switching, version display, options in a collapsible section. Experimental: backup (active), CPU temperature (option, off). |

## File integrity

`.py`, `.js` and `.yaml` files carry their SHA256 (content from line 2) in the first line. JSON files:

| File | SHA256 |
|---|---|
| `custom_components/fritzbox_manager/manifest.json` | `2d4e019cc097d2478f07f7d428232374f8e08fb9c8399dae15dec6c7b31c51a1` |
| `custom_components/fritzbox_manager/strings.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/icons.json` | `b8b33129c6a6251f46d807f220e325b85d5923ec945e91a33b77a1f2f529ce0e` |
| `custom_components/fritzbox_manager/translations/de.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/translations/en.json` | `cb4d3dfdcab09a8fc7d312f9d84abc67420c8bf6c59dabf923901a9357783cc5` |
| `custom_components/fritzbox_manager/translations/nl.json` | `9560c2d06b71b6cc7b2b1297456def594c8ae397586e3f87fc9a6203804daea6` |
| `hacs.json` | `360a813ce8c9ed6a42abd57d21c4b416646ffe3fe6777d8fd89145e9ef989a71` |

## License

MIT, see [LICENSE](LICENSE).
