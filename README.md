<div align="center">

<img src="brand/header.svg" alt="Norman for Home Assistant: plantation shutter panels in warm daylight with a position slider" width="880">

# Norman for Home Assistant

Local control for Norman Gen 1 and Gen 2 (ShadeAuto) shutter and blind hubs.

[![Home Assistant Marketplace](https://img.shields.io/badge/Marketplace-Integration-41BDF5?logo=home-assistant&logoColor=white)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Herbertmt978&repository=Norman-HA-Integration&category=integration)
[![Latest release](https://img.shields.io/github/v/release/Herbertmt978/Norman-HA-Integration?display_name=tag&sort=semver)](https://github.com/Herbertmt978/Norman-HA-Integration/releases/latest)
[![Tests](https://github.com/Herbertmt978/Norman-HA-Integration/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Herbertmt978/Norman-HA-Integration/actions/workflows/tests.yml)
![Home Assistant 2024.11+](https://img.shields.io/badge/Home%20Assistant-2024.11%2B-18BCF2?logo=home-assistant&logoColor=white)

[![Open this repository in the Home Assistant Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Herbertmt978&repository=Norman-HA-Integration&category=integration)

[Install](#installation) · [Compare generations](#choose-your-generation) · [Automations](#automations) · [RF bridge preview](#experimental-rf-bridge) · [Limits](#network-and-hardware-limits) · [Development](#development-and-verification)

</div>

---

Choose the hub generation during setup and add each hub separately if you use
both. The integration needs Home Assistant 2024.11.0 or newer and no cloud
account. This is an independent community project, not an official Norman
integration.

**Current release:** [v0.5.1](docs/releases/v0.5.1.md) supports current RF bridge
firmware and Home Assistant 2026.12's device registration. Gen 2 room covers,
added in [v0.5.0](docs/releases/v0.5.0.md), have automated test coverage but still
need confirmation on physical Gen 2 hardware; the maintainer only has Gen 1.
Rollback steps are in the release notes.

## Experimental RF bridge

Norman also includes an **experimental ESPHome RF transport** for
a commissioned ESP32/nRF24 bridge. It can control individual sections and rooms
without a Norman hub, but it reports assumed state rather than measured shutter
position. It has additional Home Assistant requirements, and existing hub entries
are never switched to RF automatically. Read the [RF setup and limitations
guide](docs/esphome-rf.md) before trying it.

## Choose your generation

| | Gen 1 | Gen 2 (ShadeAuto) |
| --- | --- | --- |
| Setup | Hub address, password and app version | Hub address; no Gen 1 password |
| Local API | HTTP, normally port 80 | HTTP on fixed port 10123 |
| Controls | Room and panel/group covers, Open, Close and position | Peripheral covers, Open, Close, position and tilt/second rail; room covers |
| Position settings | Global, room and panel movement profiles | Upstream SmartDrape/two-rail mapping, 0–100 |
| Battery sensors | One diagnostic percentage sensor per reported motor | Not currently exposed |
| Updates | Polling every 60 seconds | Local notifications with status refreshes |
| Custom actions | None | Nudge position and nudge tilt |
| Guide | [Gen 1 operation and troubleshooting](docs/gen1.md) | [Gen 2 / ShadeAuto operation and troubleshooting](docs/gen2.md) |

## Installation

Norman is in the Home Assistant Marketplace. Before Home Assistant 2026.11, use
HACS instead, which must already be installed. There is also a manual method below.
Both generations are supported from version **0.4.0**.

1. Open **Settings > Marketplace** (or HACS) and search for **Norman**, or use the
   button at the top of this page. The button opens HACS on versions before 2026.11.
2. Select **Install** (**Download** in HACS), then restart Home Assistant if asked.
   HACS always needs a restart; the Marketplace needs one only after an update.
3. Open **Settings > Devices & services > Add integration** and search for **Norman**.
4. Choose **Gen 1** or **Gen 2 (ShadeAuto)**, then enter that hub's connection details.

HACS downloads carry over to the Marketplace when you upgrade Home Assistant.

For manual installation, download this repository and copy the complete
`custom_components/norman_gen1` directory into Home Assistant's `custom_components`
directory, then restart and follow steps 3–4.

### Gen 1 setup

Enter the local hub address, password and app version. The app version defaults
to `2.11.21`. The Norman Gen 1 factory password is:

```text
123456789
```

It is pre-filled; replace it if you changed the hub password. See the
[Gen 1 guide](docs/gen1.md) for discovery, room controls, movement profiles,
batteries and reauthentication.

### Gen 2 (ShadeAuto) setup

Select **Gen 2 (ShadeAuto)** and enter the hub's local IP address or hostname.
The integration uses port `10123` automatically; do not append a port. A root
`http://` URL is also accepted. Pair the blinds with the hub in the ShadeAuto app
first. No Gen 1 password, app-version string or movement profile is needed.

See the [ShadeAuto guide](docs/gen2.md) for rail behavior, nudge actions,
notifications and the current hardware-validation limits.

## Upgrading an existing Gen 1 installation

Existing entries continue to use Gen 1 automatically. You do not need to remove
or re-add them. Their entity IDs, device links, battery sensors and movement
settings are preserved. To add a ShadeAuto hub, add another **Norman** entry.

The internal integration domain and installation folder remain `norman_gen1`
for compatibility with existing installations. This identifier does **not** limit
the integration to Gen 1. Keep it unchanged when installing manually or using
the Gen 2 nudge actions.

## Automations

Both generations use Home Assistant's standard `cover` actions, such as
`cover.open_cover`, `cover.close_cover` and `cover.set_cover_position`.

```yaml
action: cover.set_cover_position
target:
  entity_id: cover.living_room_shutters
data:
  position: 35
```

ShadeAuto also supports `cover.set_cover_tilt_position`,
`norman_gen1.nudge_position` and `norman_gen1.nudge_tilt`.
These nudge actions apply to Gen 2 covers; examples are in the
[ShadeAuto guide](docs/gen2.md#actions).

## Connection changes and removal

Use **Reconfigure** to change an existing hub's connection settings. The
integration checks that the new address belongs to the same hub. Generation is
chosen when adding an entry; add a separate entry for a different-generation hub.

Remove an entry from **Settings > Devices & services** to unload its entities
and connections. If no hubs use the integration, uninstall it in the Marketplace
(or HACS) as well.

## Network and hardware limits

Both backends use local HTTP. Keep the hubs on a trusted LAN or isolated IoT
network and do not expose their APIs to the internet. Gen 1 sends its hub password
over that local HTTP connection. ShadeAuto uses its local registration API.

Gen 1 has been checked against an existing physical hub. Gen 2 derives from
keito's SmartDrape/two-rail implementation and has passed automated protocol and
real Home Assistant runtime tests with an HTTP hub fixture. Gen 2 hardware
confidence comes from [keito's upstream SmartDrape testing](https://github.com/keito/home-assistant-norman/);
this combined implementation has not been separately tested on physical Gen 2 hardware.
Other device-specific mappings need verified device data. No unverified stop
command or direct Bluetooth shutter control is advertised. Direct RF is confined
to the separately commissioned experimental transport described above.

## Development and verification

Unit tests cover protocol and Gen 1 behavior; `ha_tests` exercises both generations
through real Home Assistant test runtimes. CI requires at least 95% combined
coverage and 100% config-flow coverage, with minimum-version and pinned-version
lanes. Every run also checks the latest HA test harness, so compatibility
regressions are visible before merging as well as in the scheduled watch.

Home Assistant selects the runtime validation engine: HA 2026.9 and later
resolve the legacy import to Probatio, while older releases retain Voluptuous.
The modern MyPy environments mirror that alias through the local typing stub,
so strict checks see Probatio classes even with HA's transitional annotations.
No runtime dependency or global alias is added by Norman. Minimum-version
runtime tests still use the real Voluptuous engine.

```bash
python -m pip install -r requirements_test.txt
ruff check .
ruff format --check .
python -m pytest tests -q
```

For HA tests on Linux, install `requirements_ha_minimum.txt` or
`requirements_ha_current.txt` in a separate environment, then run
`python -m pytest ha_tests -q`. Full typing and coverage commands are in
[the test workflow](.github/workflows/tests.yml).

Dependabot checks monthly for updates to the pinned aiohttp, Ruff, pytest, and
pytest-asyncio dependencies in `requirements_test.txt`. aiohttp updates require
manual compatibility review and are never queued for automatic merge. Only a
single stable patch or minor test-tool update limited to that file may be queued
for automatic merge.
Major and pre-release updates, Home Assistant compatibility fixtures, runtime
dependencies, grouped updates, and unexpected file changes stay manual. GitHub
branch protection still requires every check and resolved review conversation;
this policy does not approve pull requests or publish releases.
Reviewer change requests are checked before queuing. Reviews submitted after
queuing are not monitored by this workflow and do not cancel the queue; the
configured branch checks and resolved-thread rule still apply.

See the [verification record](docs/aegis/work/2026-09-10-gen2-shadeauto/90-evidence.md),
[changelog](docs/CHANGELOG.md) and [future Core submission checklist](docs/core-submission.md).

## Attribution and license

The Gen 2 backend is derived from
[keito/home-assistant-norman](https://github.com/keito/home-assistant-norman), with
changes for HA compatibility, connection cleanup, response validation,
notification parsing and control-state handling. Its Apache-2.0 license and
attribution are retained in [NOTICE](NOTICE) and
[licenses/keito-Apache-2.0.txt](licenses/keito-Apache-2.0.txt).
The remaining project code retains its [MIT license](LICENSE).
