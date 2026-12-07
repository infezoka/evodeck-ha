# EvoDeck Voice for Home Assistant

Custom integration that exposes the EvoDeck voice bridge as Home Assistant
`cover` entities:

- `cover.okna_v_mashine` — all windows
- `cover.lyuk_v_mashine` — sunroof
- `cover.shtorka_v_mashine` — sunshade

Closing is always allowed. Opening is gated by the integration option and the
car's local `P + 0 km/h` check.

## HACS (public GitHub)

1. HACS → Integrations → three dots → **Custom repositories**.
2. Add this repository URL, category **Integration**.
3. Install **EvoDeck Voice**, restart Home Assistant.
4. Settings → Devices & Services → **Add Integration** → **EvoDeck Voice**.
5. Enter server URL, site id and HA token from `voiceadmin.py secrets` on the
   relay server.

## Manual

Copy `custom_components/evodeck_voice` into `/config/custom_components/` and
restart Home Assistant.

## Relay

The integration talks to an EvoDeck relay (`logsrv`), one site per car + HA:

- `POST /v1/voice/command` — HA token
- `GET /v1/voice/state` — HA token
- the car polls `/v1/voice/poll` with its own device token

The server only accepts command IDs from its template; the car validates the
same IDs locally.
