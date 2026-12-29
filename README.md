# Slingshot (Cube Mobile Games)

- Pakiet Android i iOS: `com.cubemobilegames.sling` (`config/aplikacja.json`)
- Gra: `assets/web/index.html`, reklamy: `config/reklamy.json`, ikona: `assets/icon/`
- **Android:** po każdej zmianie GitHub buduje APK i AAB (zakładka Releases) i uruchamia grę na wirtualnym telefonie.
  Sekrety: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`
- **iOS:** akcja „iOS – App Store” wysyła build do TestFlight. Sekrety: `ASC_ISSUER_ID`, `ASC_KEY_ID`, `ASC_KEY_P8`
