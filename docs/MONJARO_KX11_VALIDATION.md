# Monjaro KX11 Android 9 validation plan

This downstream branch targets the UAE 2025 Monjaro, not the Android 11 G636 or KX11_A2. The exact firmware is not yet verified. Keep factory CarPlay installed and test parked.

## Source review

- Upstream DiPlay main (476e311): API 24 minimum; legacy Android 9 Wi-Fi Direct is firmware dependent. See ANDROID9_WIFI_DIRECT.md. Test car hotspot as fallback if P2P fails.
- GeePlay (05c85ef): separate product and vehicle adapter modules; API 28, but validated G636 Android 11 only.
- DiPlay-Geely (7ef61df): API 25, Xingyue L target, README states no vehicle validation for the current source candidate.
- DiPlay-GeeLy (f955b91): KX11_A2 Android 11 validation, companion vehicle bridge, shared upstream package ID. Do not assume compatibility with UAE firmware.
- Upstream issue [#1343](https://github.com/shihabal3amri/DiPlay/issues/1343): Monjaro Android 9 stock A2DP sink emits AVRCP pause when DiPlay takes focus. First reproduce and collect the upstream diagnostic report. Test disabling media audio via stock Bluetooth UI if available. Only after evidence consider an opt-in, scoped A2DP handoff; preserve HFP, pairing and factory controls. No automatic Bluetooth changes in this branch.

## Read-only host preflight

`python3 tools/monjaro_preflight.py`

Use `--serial` only if multiple ADB devices are attached. The probe reports selected firmware properties, declared features, radio settings and exact receiver package presence. It never installs, grants, roots, changes settings or logs the ADB serial. Review firmware values before sharing publicly. Missing or unknown features do not prove incompatibility.

Host tests: `python3 -m unittest discover -s tools -p test_monjaro_preflight.py`.

## Acceptance sequence

1. Record exact firmware/API/ABI and stock wired CarPlay baseline.
2. Test one receiver at a time; Wi-Fi Direct, then supported car hotspot if needed.
3. Check music, navigation prompts, calls, Siri, audio focus and reconnect after ignition cycle.
4. Verify stock CarPlay remains available; uninstall only the test application if needed.
5. Do not enable vehicle bridge, cluster/HUD integration or privileged vehicle APIs without separate validation.

## Build limitations

Upstream source-only builds omit accessory authentication material; this branch does not copy or publish such material. Android SDK 37 and the upstream build requirements are needed to build/test the app; this host utility does not require them. GPL-3.0 and retained third-party notices remain in force.
