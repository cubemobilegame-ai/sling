"""Dostosowuje wygenerowany folder android/ do gry Slingshot.

Uruchamiany automatycznie przez GitHub Actions po `flutter create`.
Ustawia: podpis aplikacji, minimalny Android, uprawnienie do internetu,
identyfikator AdMob, nazwę aplikacji i czarne tło przy starcie.
"""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
app = root / "android" / "app"


def fail(msg):
    print("BŁĄD PRZY DOSTOSOWANIU ANDROIDA: " + msg)
    sys.exit(1)


def replace_once(text, old, new, what):
    if old not in text:
        fail("nie znaleziono: " + what)
    return text.replace(old, new, 1)


MA_KLUCZ = (app / "upload-keystore.jks").exists()
PODPIS = 'signingConfigs.getByName("release")' if MA_KLUCZ else 'signingConfigs.getByName("debug")'

# ---------- build.gradle.kts ----------
gradle = app / "build.gradle.kts"
if not gradle.exists():
    fail("brak android/app/build.gradle.kts (nieoczekiwana wersja Fluttera)")
g = gradle.read_text(encoding="utf-8")

_apl = json.loads((root / "config" / "aplikacja.json").read_text(encoding="utf-8"))
pakiet, NAZWA = _apl["pakiet"].strip(), _apl["nazwa"]
g, n = re.subn(r'applicationId\s*=\s*"[^"]+"', 'applicationId = "' + pakiet + '"', g)
if n != 1:
    fail("nazwa pakietu (applicationId)")

g, n = re.subn(r"minSdk\s*=\s*flutter\.minSdkVersion", "minSdk = maxOf(23, flutter.minSdkVersion)", g)
if n != 1:
    fail("ustawienie minSdk")

signing = '''    signingConfigs {
        create("release") {
            storeFile = file("upload-keystore.jks")
            storePassword = System.getenv("KEYSTORE_PASSWORD")
            keyAlias = System.getenv("KEY_ALIAS")
            keyPassword = System.getenv("KEY_PASSWORD")
        }
    }

'''
if not MA_KLUCZ:
    signing = ""
g, n = re.subn(r"(\n)(\s*buildTypes\s*\{)", lambda m: m.group(1) + signing + m.group(2), g, count=1)
if n != 1:
    fail("blok buildTypes")

g, n = re.subn(r'signingConfig\s*=\s*signingConfigs\.getByName\("debug"\)',
               'signingConfig = ' + PODPIS, g)
if n != 1:
    fail("podpis wersji release")

# Wyłącz „odchudzanie” kodu (R8). Wycina ono bazę WorkManagera używaną przez reklamy Google
# i aplikacja zamyka się zaraz po starcie (Failed to create an instance of WorkDatabase).
# Optymalizacja R8 (zalecana przez Play Console). Reguły „keep” chronią bazę WorkManagera/Room
# używaną przez reklamy Google – bez nich aplikacja zamykała się po starcie (WorkDatabase).
g = g.replace('signingConfig = ' + PODPIS,
              'signingConfig = ' + PODPIS + '\n            isMinifyEnabled = true\n            isShrinkResources = true\n'
              '            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")', 1)
gradle.write_text(g, encoding="utf-8")
(app / "proguard-rules.pro").write_text('''# Slingshot – reguły R8
-keep class io.flutter.** { *; }
-keep class io.flutter.plugins.** { *; }
-keep class androidx.work.** { *; }
-keep class androidx.room.** { *; }
-keep class * extends androidx.room.RoomDatabase { *; }
-keep class * extends androidx.work.ListenableWorker { *; }
-keep class com.google.android.gms.ads.** { *; }
-keep class com.google.android.ump.** { *; }
-keep class com.google.android.play.core.** { *; }
-keep class io.flutter.plugins.googlemobileads.** { *; }
-keep class io.flutter.plugins.webviewflutter.** { *; }
-dontwarn com.google.android.play.core.**
-dontwarn io.flutter.embedding.**
''', encoding="utf-8")

# ---------- MainActivity: wyświetlanie bez ramki (edge-to-edge, Android 15) ----------
acts = list((app / "src" / "main").rglob("MainActivity.kt"))
if len(acts) != 1:
    fail("MainActivity.kt")
act = acts[0]
pkg_line = next(l for l in act.read_text(encoding="utf-8").splitlines() if l.startswith("package "))
act.write_text(pkg_line + '''

import android.os.Build
import android.os.Bundle
import android.view.WindowManager
import io.flutter.embedding.android.FlutterActivity

class MainActivity : FlutterActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        // Gra rysuje się pod paskami systemu i wycięciem aparatu; marginesy dostaje z WindowInsets.
        if (Build.VERSION.SDK_INT >= 30) {
            window.setDecorFitsSystemWindows(false)
            window.attributes.layoutInDisplayCutoutMode =
                WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_ALWAYS
        }
        super.onCreate(savedInstanceState)
    }
}
''', encoding="utf-8")

# Lint przy budowie wersji release wywraca się na wtyczce webview (błąd samego narzędzia lint) – wyłączamy go
root_gradle = root / "android" / "build.gradle.kts"
if not root_gradle.exists():
    fail("brak android/build.gradle.kts")
root_gradle.write_text(root_gradle.read_text(encoding="utf-8") + '''

// Slingshot: bez lintVital przy wersji release (błąd lint w webview_flutter_android)
subprojects {
    tasks.configureEach {
        if (name.startsWith("lintVital")) enabled = false
    }
}
''', encoding="utf-8")

# ---------- AndroidManifest.xml ----------
cfg = json.loads((root / "config" / "reklamy.json").read_text(encoding="utf-8"))
app_id = cfg["android"]["admob_app_id"].strip()
if "~" not in app_id:
    app_id = cfg["test_android"]["admob_app_id"]
    print("::warning::Brak numeru aplikacji AdMob dla Androida, wchodza reklamy TESTOWE")
if "~" not in app_id:
    fail("admob_app_id w config/reklamy.json musi wyglądać jak ca-app-pub-XXXX~YYYY (z tyldą ~)")

manifest = app / "src" / "main" / "AndroidManifest.xml"
m = manifest.read_text(encoding="utf-8")
m, n = re.subn(r"(<manifest[^>]*>)",
               r'\1\n    <uses-permission android:name="android.permission.INTERNET"/>\n    <uses-permission android:name="android.permission.VIBRATE"/>', m, count=1)
if n != 1:
    fail("znacznik <manifest>")
m, n = re.subn(r'android:label="[^"]*"', 'android:label="' + NAZWA + '"', m, count=1)
if n != 1:
    fail("nazwa aplikacji (android:label)")
m = replace_once(
    m, "</application>",
    '        <meta-data\n'
    '            android:name="com.google.android.gms.ads.APPLICATION_ID"\n'
    '            android:value="' + app_id + '"/>\n'
    '    </application>',
    "znacznik </application>")
manifest.write_text(m, encoding="utf-8")

# ---------- czarne tło przy uruchamianiu (potem intro CUBE MOBILE GAMES) ----------
splash = '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item><color android:color="#FF000000"/></item>
</layer-list>
'''
for folder in ("drawable", "drawable-v21"):
    f = app / "src" / "main" / "res" / folder / "launch_background.xml"
    if f.exists():
        f.write_text(splash, encoding="utf-8")

# Android 12+: systemowy ekran startowy (ikona aplikacji) też na czarnym tle
styles_v31 = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="LaunchTheme" parent="@android:style/Theme.Black.NoTitleBar">
        <item name="android:windowBackground">@drawable/launch_background</item>
        <item name="android:windowSplashScreenBackground">#FF000000</item>
        <item name="android:windowLayoutInDisplayCutoutMode">always</item>
    </style>
    <style name="NormalTheme" parent="@android:style/Theme.Black.NoTitleBar">
        <item name="android:windowBackground">@android:color/black</item>
        <item name="android:windowLayoutInDisplayCutoutMode">always</item>
    </style>
</resources>
'''
for folder in ("values-v31", "values-night-v31"):
    d = app / "src" / "main" / "res" / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "styles.xml").write_text(styles_v31, encoding="utf-8")

# Android 9-11: gra także pod wycięciem aparatu (bez czarnych pasów u góry i u dołu)
styles_v28 = styles_v31.replace('        <item name="android:windowSplashScreenBackground">#FF000000</item>\n', '').replace('>always<', '>shortEdges<')
for folder in ("values-v28", "values-night-v28"):
    d = app / "src" / "main" / "res" / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "styles.xml").write_text(styles_v28, encoding="utf-8")

print("Android dostosowany. Pakiet: " + pakiet + ", AdMob App ID: " + app_id)
