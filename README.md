# PhoneTrackerX Android

A simple Kivy Android app for checking phone-number metadata using the local
`phonenumbers` database.

## Features
- International number parsing and validation
- Region/country description where available
- Carrier metadata where available
- Time-zone metadata where available

## Privacy and limitations
- No live device tracking, GPS access, IP collection, or tracking links.
- Number metadata may be incomplete or outdated.
- This app cannot identify a person's current location.
- The app works offline and does not require an API key.

## Build
Use a supported Linux environment with Buildozer installed:

```bash
python3 -m pip install --user buildozer
buildozer android debug
```

The APK is normally created under `bin/`.
