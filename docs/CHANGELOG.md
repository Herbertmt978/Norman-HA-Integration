# Changelog

## Unreleased

- Experimental RF bridge: when a section's command fails, count it as sent only if the bridge's own record names that exact command. Before, if another client commanded the same bridge while a room was being sent, a section the bridge refused could be recorded as sent. This needs bridge firmware 0.12.3; earlier firmware works as before and keeps that limit.

## 0.5.1 — 29 December 2026

- Promote the v0.5.1 RF betas to stable. Only the experimental ESPHome RF bridge uses these changes:
  - Accept the status of bridge firmware 0.12.0 and later (protocol 4), which v0.5.0 rejects.
  - After a lost command reply, check the bridge's own record of the command and still send the room's remaining sections. The action then reports any section it could not confirm. Nothing is retried automatically.
  - Keep RF covers available through two missed status checks in a row.
- Mark an RF section uncertain when its action is cancelled while a lost reply is being checked. It kept its earlier position before.
- Offer Gen 2 covers with a single rail in the target picker of the `nudge_position` action, which listed only covers with a second rail.
- Register devices without the dictionary form of `DeviceInfo`, which Home Assistant 2026.12 deprecates and 2027.12 removes.
- Add `categories` (`blinds_curtains`) and `connectivity` (`esphome`, `network`) to the manifest.
- Describe installation through the Home Assistant Marketplace, which replaced HACS in Home Assistant 2026.11. HACS is still covered for older versions.
- See the [release notes](releases/v0.5.1.md).

## 0.5.1b3 — 13 October 2026 (beta)

- Keep the last good RF bridge inventory through two consecutive failed status polls, so a reply missed while the radio is busy no longer makes covers unavailable and silently skips automation actions.

## 0.5.1b2 — 13 October 2026 (beta)

- RF rooms are sent as separate section commands again: one bridge-run sequence (0.5.1b1) repeatedly missed a lounge panel that separate commands moved every time (32/32 in camera trials).
- With protocol 4 bridges, a lost action reply is checked against the bridge's command sequence and result; confirmed bursts count as sent, unaccepted commands are reported as not sent, and the remaining sections are always attempted unless the bridge is unreachable.

## 0.5.1b1 — 13 October 2026 (beta)

- RF rooms on bridge firmware 0.12.0 (protocol 4) are sent as one command that the bridge paces section by section; HA polls the bridge for completion. API stalls can no longer cut a room short, and automatic repeats cover every section.
- Older bridges keep one command per section. Gen 1 and Gen 2 hub behaviour is unchanged from v0.5.0.

## 0.5.0 — 13 October 2026

- Promote the v0.5.0 betas to stable: Gen 2 room covers, paced Gen 2 control requests with distinct identifiers, numeric-string room IDs, bottom-only shade support and Gen 1 login retries. See the [release notes](releases/v0.5.0.md).
- RF room covers send each section as a separate command instead of one multi-target batch, after batched sends intermittently missed panels in camera-checked trials. A failed section becomes uncertain and later sections are not sent; no automatic retry.
- RF timeouts name the failing operation and elapsed time; a failed pre-command status check sends nothing and preserves earlier assumed positions.
- Gen 2 fixes for issues #25 and #26 still await confirmation on physical Gen 2 hardware.

## 0.5.0b4 — 12 October 2026 (beta)

- Space Gen 2 control requests by at least 750 ms per hub and allocate distinct command timestamps and signed 31-bit task IDs, including when the wall clock stalls or moves backwards.
- Include the registered ThingName in control requests. Individual covers, HA cover groups and room covers use the same paced client.
- Accept numeric-string room IDs without changing existing room or individual identities; retain individual covers for invalid room identities.
- Add privacy-safe discovery warnings and diagnostic counts, ID types and rejection reasons for missing room devices.
- Support bottom-only shades, including null middle-rail fields; preserve previously observed rails and offer tilt only after a valid rail value has been seen.
- Protect in-flight status reads, bound notification debouncing to five seconds, add a 35-second command follow-up and poll every 60 seconds.
- Bound movement states using live local targets or a 120-second observed-movement window, and report an unknown room direction when members move oppositely.
- Expose optional disabled-by-default raw battery readings without assuming volts or percentages; correct the nudge service feature and suppress unchanged state writes.
- Retry transient Gen 1 login HTTP 500s with bounded delays and retain a valid snapshot for at most two exhausted transient polls; hard failures invalidate retention.
- Add transport and public-service regression coverage. These changes address plausible causes of issues #25 and #26; physical Gen 2 feedback remains required. No automatic movement retries or native room broadcast are added.
- Stable v0.4.1 remains unchanged. This beta retains the inherited v0.5 RF and schema-compatibility work.

## 0.5.0b3 — 11 October 2026 (beta)

- Add a separate cover for each discovered Gen 2 ShadeAuto room, retaining individual covers.
- Use existing per-shade commands sequentially, preserving each shade's other rail and pending target. Native simultaneous room broadcasts are not assumed.
- Preflight all room members before sending commands; stop and report uncertainty on partial failure without automatic retries.
- Add room discovery, public-service, reload, multi-hub and failure-path regression tests.
- This opt-in beta includes the existing v0.5 RF work and Home Assistant schema-compatibility changes from main. Gen 2 room operation still needs user hardware testing; the maintainer only owns Gen 1. Stable v0.4.1 is unchanged.

## 0.5.0b1 — ESPHome RF bridge candidate

- Add a separate commissioned ESPHome RF bridge entry without hub credentials,
  RF packet generation in HA, automatic retry or hub fallback.
- Discover up to32 learned section targets and their room covers using native
  protocol3. Interleave up to8 targets in one room batch through the single radio,
  preserve uncertainty on failure and never automatically retry a send.
- Offer learned open and per-target preferred close endpoints; retain unknown
  startup state and explicitly assumed command state, without a position slider.
- Validate each target's slot, fingerprint, room and endpoints before commands.
- Select complete rooms per transmitting bridge; reject duplicate profile
  ownership, changed inventories and rooms beyond the eight-section batch limit.
- Keep existing Gen1/Gen2 entries and ESPHome's independent relay/Bluetooth features unchanged.

## 0.4.1 — 10 September 2026

- Preserve accepted ShadeAuto rail targets across delayed status reads and serialize overlapping commands.
- Handle notification connection timeouts as failures with the normal retry delay.
- Reject invalid rail positions before they reach Home Assistant state or control requests.

## 0.4.0 — 10 September 2026

- Supports Gen 1 and Gen 2 (ShadeAuto) hubs in one integration, selected during setup.
- Integrates the attributed ShadeAuto local API with current HA compatibility, response cleanup and safer two-rail controls.
- Preserves existing Gen 1 IDs, options, controls and battery sensors.
- Updates the repository branding, installation instructions and generation-specific guides.

## Historical releases

Versions through 0.3.4 predate the combined-generation implementation. Their
release notes below describe the Gen 1 behavior available at that time.

### 0.3.4

- Uses the registered hub's device ID to preserve room and battery-device links on newer Home Assistant versions.
- Retains compatibility with Home Assistant 2024.11 and older supported device-registry APIs.
- Leaves entity IDs, room command settings, position profiles, and automations unchanged.

### 0.3.3

- Makes paced, exact level commands the reliable default for whole-room Open, Close, and position control.
- Adds an explicit per-room option for simultaneous native Open/Close broadcasts, while retaining safe broadcast fallback for rooms without usable levels.
- Exposes the effective command route and privacy-safe numeric room/window correlations in entity attributes and diagnostics.

### 0.3.2

- Treats a valid Gen 1 `RemoteControl` HTTP response with no explicit error as accepted, matching the hub's fire-and-forget behaviour and preventing false command-failure notifications.
- Continues to report connection, authentication, session, malformed-response, unexpected-hub, and explicit non-zero `errorCode` failures.
- Rewords the remaining command error so it is reserved for genuine failures rather than a missing acknowledgement field.

### 0.3.1

- Aligns every correlated motor-battery name with the commandable room/panel label shown under Controls instead of exposing inconsistent hub-internal names.
- Adds translated `motor 1`, `motor 2` suffixes only when one commandable panel contains multiple physical motors, following the hub's panel-slot order with a stable window-ID fallback.
- Keeps battery unique IDs and existing entity IDs unchanged, and preserves user-assigned Home Assistant names during the upgrade.

### 0.3.0

- Added numeric Open and Closed settings with global defaults and sparse room or panel overrides. New installs use Open `37` and Closed `100`; Closed can be reversed to `0`.
- Migrates every discovered v0.2 movement profile to equivalent numeric values without changing existing directions or cover unique IDs.
- Uses the live-verified room-wide hub command when every target matches, so compatible room panels open or close together; mixed overrides retain exact per-panel control.
- Maps aggregate room state through each panel's own profile and keeps the native Home Assistant position slider for arbitrary positions.
- Added translated diagnostic battery sensors for physical motors using the existing 60-second snapshot, with no additional hub poll or login.
- Added real Home Assistant tests for numeric option flows, migration, mixed-profile commands and state, semantic broadcasts, batteries, dynamic discovery, and minimum-version compatibility.

### 0.2.2

- Verified login, discovery, concurrent sessions, control acknowledgement, and logout against the physical Gen 1 hub.
- Fully drains failed CGI responses before recovery and gives an actionable hub-restart message when the embedded login service remains unavailable.
- Accepts the hub's real `{"remote":"ok"}` control acknowledgement instead of reporting a successful command as unconfirmed.
- Organizes covers into hub-linked room devices: a room-wide main cover plus honest panel/group subcontrols, while preserving existing entity unique IDs.
- Documents the proprietary 2.4 GHz Norman repeater network and why ESPHome Bluetooth proxies cannot replace it.

### 0.2.1

- Carried hub-issued session cookies through the forced logout and single login retry.
- Added real HTTP regression coverage for cookies returned with the 500 response, logout transition cookies, and identical cookie values reissued during logout.
- Added a validation guard for the bundled local icon and logo and documented Home Assistant and HACS branding compatibility.

### 0.2.0

- Reworked the integration around a typed config-entry coordinator and shared entity base.
- Serialized complete hub transactions and validation against the same runtime lock.
- Added permanent hub-identity pinning, reauthentication, safe reconfiguration, dynamic discovery, and shutdown coordination.
- Isolated hub cookies from Home Assistant's shared session and added upgrade-safe option, entity, and device registry migrations.
- Corrected conventional, tilt, and reversed-tilt position semantics and blocked unsafe no-level fallbacks.
- Hardened response parsing, authentication/session classification, command confirmation, diagnostics privacy, and host validation.
- Added real Home Assistant tests across the declared minimum and current versions, current-Core linting, and a 95% combined coverage gate.
- Kept `123456789` as the documented and pre-filled factory password.
- Raised the minimum Home Assistant version to 2024.11.0.

### 0.1.12

- Added a one-time session reset and retry when `GatewayLogin` returns the hub's stale-session HTTP 500 page.

### 0.1.7–0.1.11

- Added group-level room control, transaction logout, plantation-shutter position handling, reversed close support, and configurable room/panel movement profiles.
