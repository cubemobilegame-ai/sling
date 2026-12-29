"""Dostosowuje wygenerowany folder ios/ do gry Slingshot (uruchamiane przez GitHub Actions po `flutter create`).
Ustawia: AdMob (iOS), pion, pełny ekran bez paska stanu, nazwę, języki, ATT, SKAdNetwork, szyfrowanie, iOS 13+."""
import json, pathlib, plistlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
ios = root / "ios"
cfg = json.loads((root / "config" / "reklamy.json").read_text(encoding="utf-8"))["ios"]
app_id = cfg["admob_app_id"].strip()
if "~" not in app_id:
    app_id = json.loads((root / "config" / "reklamy.json").read_text(encoding="utf-8"))["test_ios"]["admob_app_id"]
    print("::warning::Brak numeru aplikacji AdMob dla iOS, wchodza reklamy TESTOWE")

# lista sieci SKAdNetwork zalecana przez Google AdMob
SKAN = """cstr6suwn9 4fzdc2evr5 2fnua5tdw4 ydx93a7ass p78axxw29g v72qych5uu ludvb6z3bs cp8zw746q7 3sh42y64q3 c6k4g5qg8m
s39g8k73mm wg4vff78zm 3qy4746246 f38h382jlk hs6bdukanm mlmmfzh3r3 v4nxqhlyqp wzmmz9fp6w su67r6k2v3 yclnxrl5pm t38b2kh725
7ug5zh24hu gta9lk7p23 vutu7akeur y5ghdn5j9k v9wttpbfk9 n38lu8286q 47vhws6wlr kbd757ywx3 9t245vhmpl a2p9lx4jpn 22mmun2rn5
44jx6755aq k674qkevps 4468km3ulz 2u9pt9hc89 8s468mfl3y klf5c3l5u5 ppxm28t8ap kbmxgpxpgc uw77j35x4d 578prtvx9j 4dzt52r2t5
tl55sbb4fm c3frkrj4fj e5fvkxwrpn 8c4e2ghe7u 3rd42ekr43 97r2b46745 3qcr597p9d""".split()

plist_path = ios / "Runner" / "Info.plist"
d = plistlib.loads(plist_path.read_bytes())
d.update({
    "CFBundleDisplayName": "Slingshot",
    "CFBundleName": "Slingshot",
    "CFBundleDevelopmentRegion": "en",
    "CFBundleLocalizations": ["en", "pl", "de", "es", "hi", "fr", "ar", "uk"],
    "GADApplicationIdentifier": app_id,
    "SKAdNetworkItems": [{"SKAdNetworkIdentifier": k + ".skadnetwork"} for k in SKAN],
    "NSUserTrackingUsageDescription": "Your data will be used to show you more relevant ads and keep the game free.",
    "ITSAppUsesNonExemptEncryption": False,
    "UIStatusBarHidden": True,
    "UIViewControllerBasedStatusBarAppearance": False,
    "UIRequiresFullScreen": True,
    "UISupportedInterfaceOrientations": ["UIInterfaceOrientationPortrait"],
    "UISupportedInterfaceOrientations~ipad": ["UIInterfaceOrientationPortrait"],
    "LSApplicationQueriesSchemes": ["itms-apps"],
})
plist_path.write_bytes(plistlib.dumps(d))

# polskie tłumaczenie pytania ATT i nazwy
for lang, text in [("en", "Your data will be used to show you more relevant ads and keep the game free."),
                   ("pl", "Dane posłużą do wyświetlania lepiej dopasowanych reklam, dzięki którym gra pozostaje darmowa."),
                   ("de", "Mit deinen Daten zeigen wir passendere Werbung und halten das Spiel kostenlos."),
                   ("es", "Usaremos tus datos para mostrarte anuncios más relevantes y mantener el juego gratis."),
                   ("hi", "आपके डेटा से ज़्यादा उपयोगी विज्ञापन दिखाए जाएँगे और गेम मुफ़्त रहेगा।"),
                   ("fr", "Tes données servent à afficher des pubs plus pertinentes et à garder le jeu gratuit."),
                   ("ar", "ستُستخدم بياناتك لعرض إعلانات أنسب ولإبقاء اللعبة مجانية."),
                   ("uk", "Твої дані допоможуть показувати доречнішу рекламу та зберегти гру безкоштовною.")]:
    lp = ios / "Runner" / f"{lang}.lproj"
    lp.mkdir(exist_ok=True)
    (lp / "InfoPlist.strings").write_text(
        f'"NSUserTrackingUsageDescription" = "{text}";\n"CFBundleDisplayName" = "Slingshot";\n', encoding="utf-8")

# minimalny iOS 13 (wymóg Google Mobile Ads) w Podfile
pod = ios / "Podfile"
if not pod.exists():  # Flutter tworzy Podfile dopiero przy budowie – wtedy domyślnie iOS 13
    print("iOS dostosowany. AdMob iOS:", app_id); sys.exit(0)
t = pod.read_text(encoding="utf-8")
t = re.sub(r"^#?\s*platform :ios.*$", "platform :ios, '13.0'", t, count=1, flags=re.M)
if "platform :ios" not in t:
    t = "platform :ios, '13.0'\n" + t
# ATT w permission_handler nie jest potrzebny; ustaw cel wdrożenia wszystkim podom
t = t.replace("flutter_additional_ios_build_settings(target)",
              "flutter_additional_ios_build_settings(target)\n    target.build_configurations.each { |c| c.build_settings['IPHONEOS_DEPLOYMENT_TARGET'] = '13.0' }")
pod.write_text(t, encoding="utf-8")

# pliki .lproj muszą być w projekcie Xcode – dodaje je skrypt Ruby (xcodeproj)
print("iOS dostosowany. AdMob iOS:", app_id)
