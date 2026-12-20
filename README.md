# 🌌 Zen Pixel Atmosphere Cosmos

**Nebula Theme for Zen Browser**

*Bring a nebula to your browser bars without changing your pages.*

![Version | 0.1.6](https://img.shields.io/badge/Version-0.1.6-8b92c8) ![Status | Beta](https://img.shields.io/badge/Status-Beta-795bb3) ![Target | Linux and Windows](https://img.shields.io/badge/Target-Linux%20%7C%20Windows-4c9a83)

**English** · [Português (Brasil)](README.pt-BR.md)

---

> **Standalone by Design.** Cosmos does not require Zen Pixel Font Control or modify typography. It is an unofficial local mod, not a marketplace release.
>
> **Beta Validation.** The Linux installer was tested with a simulated profile. The Windows package was inspected but not run on Windows. The appearance and settings panel have not been verified in a running Zen instance during this preparation.

## 📖 Contents

[Overview](#overview) · [Features](#features) · [Requirements](#requirements) · [Installation](#installation) · [Customization](#customization) · [Fallback](#fallback) · [Uninstallation](#uninstallation) · [Troubleshooting](#troubleshooting) · [Project Structure](#project-structure) · [Validation](#validation) · [Credits and References](#credits-and-references)

---

## Overview

Cosmos is a local mod for [Zen Browser](https://zen-browser.app/). It places an embedded nebula texture on the sidebar and top bar, while Zen still controls the main window background. It does not style websites, change typography or alter the layout or behavior of compact mode.

## Features

| Control | Options |
| --- | --- |
| Palette | Aurora, Pulsar, Órion |
| Sidebar nebula | Medium, Intense, Soft, Off |
| Top-bar nebula | Soft, Intense, Off |
| Active tab | Beam, Thin line, No stripe |

The texture is embedded in the stylesheet. The theme makes no external image requests.

## Requirements

- **Linux:** Zen Browser and Python 3. Run as a normal user, without `sudo`.
- **Windows 10/11:** Zen Browser, Windows PowerShell 5.1 and .NET Framework. No administrator privileges or policy changes.
- Access to the active Zen profile and its `prefs.js`.

---

## Installation

### 1. Download and Find Your Profile

[Linux ZIP](downloads/v0.1.6/Zen-Pixel-Atmosphere-Cosmos-0.1.6-Linux.zip) · [Windows ZIP](downloads/v0.1.6/Zen-Pixel-Atmosphere-Cosmos-0.1.6-Windows.zip) · [SHA-256](downloads/v0.1.6/SHA256SUMS.txt)

Previous versions: [0.1.5](downloads/v0.1.5/) · [0.1.4](downloads/v0.1.4/)

Extract the entire ZIP. In Zen, open `about:support`, locate **Profile Folder**, and copy the path to the folder containing `prefs.js`. Close all instances of Zen before proceeding.

### 2. Install on Linux

Open a terminal in the extracted `Cosmos` folder, next to `manage.py`. Replace the example profile path with your actual path and run:

```bash
PROFILE='/absolute/path/to/your/profile'

python3 manage.py install "$PROFILE"
python3 manage.py install "$PROFILE" --apply
```

The first command is a dry run and writes nothing. The second installs or updates the mod and creates a `zpac-backup-*` backup inside your profile.

### 3. Install on Windows

Run `Instalar-Cosmos.cmd` as a normal user. Choose **Sim** (Yes) to install or update, select `prefs.js` from the active profile, then check the path and confirm. The file identifies the profile; the installer does not edit it.

### 4. Enable and Verify

Reopen Zen and find **Zen Pixel Atmosphere Cosmos** under **Zen Mods**. If needed, toggle it off and on to reload the stylesheet.

---

## Customization

Use the dropdowns in **Zen Mods**. The panel labels are in Brazilian Portuguese: **Paleta** (palette), **Nebulosa lateral** (sidebar nebula), **Nebulosa superior** (top-bar nebula), and **Aba ativa** (active tab).

## Fallback

On Linux, if the mod does not load, open `about:config`, note the original value of `toolkit.legacyUserProfileCustomizations.stylesheets`, set it to `true` and close Zen. From the same terminal, with the profile path set, run:

```bash
python3 manage.py fallback "$PROFILE" --apply
```

This disables the local Cosmos entry and adds a managed block to `chrome/userChrome.css` using the default visual settings. Reapply the normal installation to return to the Zen Mods panel.

## Uninstallation

- **Linux:** Close Zen and run `python3 manage.py uninstall "$PROFILE" --apply`. If you used the fallback, restore the original stylesheet preference only if no other custom CSS needs it.
- **Windows:** Close Zen, run `Instalar-Cosmos.cmd` and choose **Não** (No) to uninstall. Select the same profile and confirm.

Backups remain in the profile. Do not delete the entire `chrome` folder.

---

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The installer cannot find the profile | Use the active profile from `about:support`. |
| The mod is missing or has no effect | Toggle it if visible, restart Zen, or try the Linux fallback. If another mod paints the same bars, temporarily disable that mod to compare. |
| The top bar shows no nebula | Check the top-bar control and whether the address bar is integrated into the sidebar. That layout can hide the top background. |

## Project Structure

```text
.
├── README.md
├── README.pt-BR.md
├── CHANGELOG.md
├── LICENSE.txt
├── downloads/v0.1.6/    # Linux/Windows packages and checksums
├── linux/              # manage.py
├── windows/            # Instalar-Cosmos.cmd
└── mod/                # Shared CSS, preferences and metadata
```

To run an installer from the source tree, copy `mod/` into `linux/` or `windows/` first. The distribution ZIPs already include the folder.

## Validation

| Check | Result |
| --- | --- |
| Linux, simulated Zen profile | Dry run, installation, reinstallation, fallback, return to the panel installation mode, removal, backup creation and preservation of unrelated settings were verified. |
| Windows | Package inspected; native execution not verified. |
| Published ZIPs | Both archive integrity tests and SHA-256 checks passed. |

Visual behavior, the settings panel and compatibility across Zen versions still need real-browser testing.

## Credits and References

- Cosmos theme and nebula artwork by **Miak-Mark**.
- Installer adapted from [Zen Pixel Font Control](https://github.com/Miak-Mark/Zen-Pixel-Font-Control).
- See [LICENSE.txt](LICENSE.txt) for the included license notice and upstream credits. Zen reference: [Live CSS editing](https://docs.zen-browser.app/guides/live-editing).

This project is not affiliated with or endorsed by Zen Browser.
