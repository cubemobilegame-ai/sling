#!/usr/bin/env python3
"""Slingshot – App Store Connect API.
  asc.py KEY.p8 bundle        -> wypisuje bundle ID aplikacji (Apple ID 6853876357), sprząta stare certyfikaty CI
  asc.py KEY.p8 sklep BUILD   -> opisy we wszystkich językach, kategoria, wiek, zrzuty ekranu, podpięcie buildu do wersji
"""
import os, sys, json, time, base64, hashlib, subprocess, urllib.request, urllib.error, pathlib

ISS, KID, P8, MODE = os.environ["ASC_ISSUER_ID"], os.environ["ASC_KEY_ID"], sys.argv[1], sys.argv[2]
APP = os.environ.get("APP_APPLE_ID", "6853876357")
VERSION = os.environ.get("MARKETING_VERSION", "1.0.0")
HERE = pathlib.Path(__file__).resolve().parent
SHOTS = HERE.parent / "sklep" / "ios"
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=")

def der_to_raw(sig):
    i = 2 if sig[1] < 0x80 else 2 + (sig[1] & 0x7f); out = b""
    for _ in range(2):
        ln = sig[i + 1]; v = sig[i + 2:i + 2 + ln]; i += 2 + ln; out += v.lstrip(b"\x00").rjust(32, b"\x00")
    return out

_tok = [None, 0]
def jwt():
    if _tok[0] and time.time() < _tok[1] - 60: return _tok[0]
    h = b64(json.dumps({"alg": "ES256", "kid": KID, "typ": "JWT"}).encode()); n = int(time.time())
    p = b64(json.dumps({"iss": ISS, "iat": n, "exp": n + 1100, "aud": "appstoreconnect-v1"}).encode())
    sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", P8], input=h + b"." + p, capture_output=True, check=True).stdout
    _tok[0] = (h + b"." + p + b"." + b64(der_to_raw(sig))).decode(); _tok[1] = n + 1100
    return _tok[0]

def api(method, path, body=None):
    url = path if path.startswith("http") else "https://api.appstoreconnect.apple.com" + path
    r = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                               headers={"Authorization": "Bearer " + jwt(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=120) as f:
            t = f.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e:
        return {"_err": e.code, "_body": e.read().decode()[:700]}

def ok(r): return "ok" if "_err" not in r else f"BŁĄD {r['_err']}: {r['_body'][:300]}"

app = api("GET", f"/v1/apps/{APP}")
if "_err" in app: print("Nie widzę aplikacji", APP, app); sys.exit(1)
BID = app["data"]["attributes"]["bundleId"]

if MODE == "bundle":
    print(BID)
    r = api("GET", f"/v1/bundleIds?filter[identifier]={BID}&filter[platform]=IOS")
    if not [x for x in r.get("data", []) if x["attributes"]["identifier"] == BID]:
        api("POST", "/v1/bundleIds", {"data": {"type": "bundleIds", "attributes": {"identifier": BID, "name": "Slingshot", "platform": "IOS"}}})
    r = api("GET", "/v1/devices?filter[platform]=IOS&limit=5")
    if "_err" not in r and not r.get("data"):
        api("POST", "/v1/devices", {"data": {"type": "devices", "attributes": {"name": "CI", "platform": "IOS", "udid": "00008110-001A2B3C4D5E6F70"}}})
    r = api("GET", "/v1/certificates?limit=200")
    for c in r.get("data", []):
        at = c["attributes"]
        if at.get("certificateType") == "DEVELOPMENT" and (at.get("displayName") or "") == "Created via API":
            api("DELETE", "/v1/certificates/" + c["id"])
    sys.exit(0)

# ---------- tryb "sklep" ----------
sys.path.insert(0, str(HERE)); from opisy import T
BUILD = sys.argv[3]
print("Aplikacja:", app["data"]["attributes"]["name"], BID, "| primary locale:", app["data"]["attributes"].get("primaryLocale"))
PRIVACY = "https://cube-mobile-games.web.app/"

# 1) wersja w przygotowaniu
vs = api("GET", f"/v1/apps/{APP}/appStoreVersions?filter[platform]=IOS&limit=20")
ver = None
for v in vs.get("data", []):
    if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"):
        ver = v; break
if not ver:
    r = api("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions", "attributes": {"platform": "IOS", "versionString": VERSION},
            "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})
    print("nowa wersja", VERSION, ok(r)); ver = r.get("data")
if not ver: sys.exit(1)
VID = ver["id"]
print("Wersja:", ver["attributes"]["versionString"], ver["attributes"]["appStoreState"])
r = api("PATCH", f"/v1/appStoreVersions/{VID}", {"data": {"type": "appStoreVersions", "id": VID,
        "attributes": {"copyright": f"{time.gmtime().tm_year} Cube Mobile Games", "releaseType": "MANUAL"}}})
print("copyright:", ok(r))

# 2) appInfo: kategoria + nazwy/podtytuły
infos = api("GET", f"/v1/apps/{APP}/appInfos")
info = next((i for i in infos.get("data", []) if i["attributes"].get("appStoreState") not in ("READY_FOR_SALE", "REPLACED_WITH_NEW_INFO")), (infos.get("data") or [None])[0])
IID = info["id"]
r = api("PATCH", f"/v1/appInfos/{IID}", {"data": {"type": "appInfos", "id": IID, "relationships": {
    "primaryCategory": {"data": {"type": "appCategories", "id": "GAMES"}},
    "primarySubcategoryOne": {"data": {"type": "appCategories", "id": "GAMES_CASUAL"}},
    "primarySubcategoryTwo": {"data": {"type": "appCategories", "id": "GAMES_ACTION"}},
    "secondaryCategory": {"data": {"type": "appCategories", "id": "ENTERTAINMENT"}}}}})
print("kategoria Gry/Casual+Action:", ok(r))

il = api("GET", f"/v1/appInfos/{IID}/appInfoLocalizations?limit=50")
have_i = {x["attributes"]["locale"]: x for x in il.get("data", [])}
NAME = next(iter(have_i.values()))["attributes"].get("name") if have_i else "Slingshot: Oops!"
NAME = NAME or "Slingshot: Oops!"
print("Nazwa w sklepie:", NAME)
for loc, t in T.items():
    attrs = {"subtitle": t["subtitle"], "privacyPolicyUrl": PRIVACY}
    if loc in have_i:
        r = api("PATCH", f"/v1/appInfoLocalizations/{have_i[loc]['id']}", {"data": {"type": "appInfoLocalizations", "id": have_i[loc]["id"], "attributes": attrs}})
    else:
        r = api("POST", "/v1/appInfoLocalizations", {"data": {"type": "appInfoLocalizations", "attributes": dict(attrs, locale=loc, name=NAME),
                "relationships": {"appInfo": {"data": {"type": "appInfos", "id": IID}}}}})
    print(f"  info {loc}:", ok(r))

# 3) wiek – wszystko „brak” (gra bez przemocy, bez czatu, bez zakupów)
ad = api("GET", f"/v1/appInfos/{IID}/ageRatingDeclaration")
if "_err" not in ad and ad.get("data"):
    AID = ad["data"]["id"]; cur = ad["data"]["attributes"]; print("   pola wieku:", {k: v for k, v in cur.items()})
    att = {k: "NONE" for k in ["alcoholTobaccoOrDrugUseOrReferences", "contests", "gamblingSimulated", "gunsOrOtherWeapons",
           "medicalOrTreatmentInformation", "profanityOrCrudeHumor", "sexualContentGraphicAndNudity", "sexualContentOrNudity",
           "horrorOrFearThemes", "matureOrSuggestiveThemes", "violenceCartoonOrFantasy", "violenceRealistic",
           "violenceRealisticProlongedGraphicOrSadistic"]}
    att.update({k: False for k in ["gambling", "unrestrictedWebAccess", "lootBox", "messagingAndChat", "userGeneratedContent",
                "parentalControls", "ageAssurance", "healthOrWellnessTopics"]})
    att.update({k: "INFREQUENT_OR_MILD" for k in ["violenceCartoonOrFantasy", "alcoholTobaccoOrDrugUseOrReferences", "horrorOrFearThemes"]})
    att["advertising"] = True
    att = {k: v for k, v in att.items() if k in cur}
    r = api("PATCH", f"/v1/ageRatingDeclarations/{AID}", {"data": {"type": "ageRatingDeclarations", "id": AID, "attributes": att}})
    if "_err" in r: print("   wiek (całość):", " ".join(r["_body"].split())[:600])
    if "_err" in r:  # inna wersja pól formularza: pole po polu, z nowszymi nazwami odpowiedzi
        bad = []
        for k, v in att.items():
            for vv in ([v, "INFREQUENT"] if v == "INFREQUENT_OR_MILD" else [v]):
                q = api("PATCH", f"/v1/ageRatingDeclarations/{AID}", {"data": {"type": "ageRatingDeclarations", "id": AID, "attributes": {k: vv}}})
                if "_err" not in q: break
            else: bad.append(k); print("   wiek", k, "→", " ".join(q["_body"].split())[-260:])
        r = {} if not bad else {"_err": "pola do ręcznego uzupełnienia", "_body": ", ".join(bad)}
    print("kategoria wiekowa:", ok(r))

# 4) opisy wersji
vl = api("GET", f"/v1/appStoreVersions/{VID}/appStoreVersionLocalizations?limit=50")
have_v = {x["attributes"]["locale"]: x for x in vl.get("data", [])}
for loc, t in T.items():
    attrs = {"description": t["desc"], "keywords": t["keywords"], "promotionalText": t["promo"],
             "supportUrl": PRIVACY, "marketingUrl": PRIVACY}
    if loc in have_v:
        r = api("PATCH", f"/v1/appStoreVersionLocalizations/{have_v[loc]['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": have_v[loc]["id"], "attributes": attrs}})
    else:
        r = api("POST", "/v1/appStoreVersionLocalizations", {"data": {"type": "appStoreVersionLocalizations", "attributes": dict(attrs, locale=loc),
                "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": VID}}}}})
        if "_err" not in r: have_v[loc] = r["data"]
    print(f"  opis {loc}:", ok(r))

# 5) zrzuty ekranu (iPhone 6,9" i iPad 13") – PL dla polskiego, angielskie dla reszty
def upload_set(loc_id, dtype, files):
    sets = api("GET", f"/v1/appStoreVersionLocalizations/{loc_id}/appScreenshotSets")
    s = next((x for x in sets.get("data", []) if x["attributes"]["screenshotDisplayType"] == dtype), None)
    if s:
        old = api("GET", f"/v1/appScreenshotSets/{s['id']}/appScreenshots")
        for o in old.get("data", []): api("DELETE", f"/v1/appScreenshots/{o['id']}")
    else:
        s = api("POST", "/v1/appScreenshotSets", {"data": {"type": "appScreenshotSets", "attributes": {"screenshotDisplayType": dtype},
                "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": loc_id}}}}})
        if "_err" in s: return ok(s)
        s = s["data"]
    n = 0
    for f in files:
        b = f.read_bytes()
        r = api("POST", "/v1/appScreenshots", {"data": {"type": "appScreenshots", "attributes": {"fileName": f.name, "fileSize": len(b)},
                "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": s["id"]}}}}})
        if "_err" in r: return ok(r)
        sid = r["data"]["id"]
        for op in r["data"]["attributes"]["uploadOperations"]:
            chunk = b[op["offset"]:op["offset"] + op["length"]]
            req = urllib.request.Request(op["url"], data=chunk, method=op["method"], headers={h["name"]: h["value"] for h in op["requestHeaders"]})
            urllib.request.urlopen(req, timeout=120).read()
        r = api("PATCH", f"/v1/appScreenshots/{sid}", {"data": {"type": "appScreenshots", "id": sid,
                "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(b).hexdigest()}}})
        if "_err" in r: return ok(r)
        n += 1
    return f"{n} zrzutów"

for loc, lz in have_v.items():
    src = SHOTS / ("pl" if loc == "pl" else "en-US")
    for dtype, pref in [("APP_IPHONE_67", "iphone"), ("APP_IPAD_PRO_3GEN_129", "ipad")]:
        files = sorted(src.glob(f"{pref}_*.jpg"))
        if files: print(f"  zrzuty {loc} {pref}:", upload_set(lz["id"], dtype, files))

# 5b) język główny: angielski (kraje bez własnego tłumaczenia zobaczą wersję angielską)
if app["data"]["attributes"].get("primaryLocale") != "en-US":
    print("język główny → angielski:", ok(api("PATCH", f"/v1/apps/{APP}", {"data": {"type": "apps", "id": APP, "attributes": {"primaryLocale": "en-US"}}})))

# 6) dane do recenzji Apple
rd = api("GET", f"/v1/appStoreVersions/{VID}/appStoreReviewDetail")
attrs = {"contactFirstName": "Cube", "contactLastName": "Mobile Games", "contactEmail": "cubemobilegame@gmail.com",
         "demoAccountRequired": False,
         "notes": "Offline casual game. No login, no purchases. Ads by Google AdMob (UMP consent + ATT)."}
if os.environ.get("REVIEW_PHONE"): attrs["contactPhone"] = os.environ["REVIEW_PHONE"]
if "_err" not in rd and rd.get("data"):
    r = api("PATCH", f"/v1/appStoreReviewDetails/{rd['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": rd["data"]["id"], "attributes": attrs}})
else:
    r = api("POST", "/v1/appStoreReviewDetails", {"data": {"type": "appStoreReviewDetails", "attributes": attrs,
            "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": VID}}}}})
print("dane do recenzji:", ok(r))

# 7) cena: darmowa (jeśli jeszcze nie ustawiona)
pp = api("GET", f"/v1/apps/{APP}/appPricePoints?filter[territory]=USA&limit=1")
if "_err" not in pp and pp.get("data"):
    free = pp["data"][0]["id"]
    r = api("POST", "/v1/appPriceSchedules", {"data": {"type": "appPriceSchedules", "relationships": {
        "app": {"data": {"type": "apps", "id": APP}}, "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
        "manualPrices": {"data": [{"type": "appPrices", "id": "${p}"}]}}},
        "included": [{"type": "appPrices", "id": "${p}", "attributes": {"startDate": None},
                      "relationships": {"appPricePoint": {"data": {"type": "appPricePoints", "id": free}}}}]})
    print("cena: darmowa –", ok(r))

# 8) czekaj na przetworzenie buildu i podepnij go do wersji
bid = None
for i in range(60):
    b = api("GET", f"/v1/builds?filter[app]={APP}&filter[version]={BUILD}&limit=1")
    d = b.get("data") or []
    if d:
        st = d[0]["attributes"]["processingState"]; print(f"  build {BUILD}: {st}")
        if st == "VALID": bid = d[0]["id"]; break
        if st in ("FAILED", "INVALID"): break
    else:
        print(f"  build {BUILD}: jeszcze go nie widać…")
    time.sleep(30)
if bid:
    api("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})
    r = api("PATCH", f"/v1/appStoreVersions/{VID}/relationships/build", {"data": {"type": "builds", "id": bid}})
    print(f"build {BUILD} podpięty do wersji {ver['attributes']['versionString']}:", ok(r))
else:
    print("::warning::Build jeszcze się przetwarza – podepnij go ręcznie w App Store Connect albo uruchom ponownie krok sklepu.")

# 9) TestFlight: opis dla testerów i grupa wewnętrzna z dostępem do każdej budowy
bl = api("GET", f"/v1/apps/{APP}/betaAppLocalizations?limit=50")
have_b = {x["attributes"]["locale"]: x for x in bl.get("data", [])}
for loc in ("en-US", "pl"):
    at = {"description": T[loc]["promo"], "feedbackEmail": "cubemobilegame@gmail.com", "marketingUrl": PRIVACY, "privacyPolicyUrl": PRIVACY}
    if loc in have_b: r = api("PATCH", f"/v1/betaAppLocalizations/{have_b[loc]['id']}", {"data": {"type": "betaAppLocalizations", "id": have_b[loc]["id"], "attributes": at}})
    else: r = api("POST", "/v1/betaAppLocalizations", {"data": {"type": "betaAppLocalizations", "attributes": dict(at, locale=loc), "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})
    print(f"  TestFlight opis {loc}:", ok(r))
g = api("GET", f"/v1/apps/{APP}/betaGroups?limit=50")
inner = [x for x in g.get("data", []) if x["attributes"].get("isInternalGroup")]
if inner: print("TestFlight: grupa wewnętrzna już jest")
elif "_err" not in g:
    r = api("POST", "/v1/betaGroups", {"data": {"type": "betaGroups", "attributes": {"name": "Cube", "isInternalGroup": True, "hasAccessToAllBuilds": True}, "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})
    print("TestFlight: nowa grupa wewnętrzna:", ok(r))
    if "_err" not in r: inner = [r["data"]]
if inner:
    t = api("GET", f"/v1/betaGroups/{inner[0]['id']}/betaTesters?limit=50")
    print("TestFlight: testerów w grupie:", len(t.get("data", [])))
    if "_err" not in t and not t.get("data"):  # właściciel konta jako pierwszy tester
        us = api("GET", "/v1/users?limit=200"); own = [u for u in us.get("data", []) if "ACCOUNT_HOLDER" in (u["attributes"].get("roles") or [])]
        if own:
            a = own[0]["attributes"]
            q = api("POST", "/v1/betaTesters", {"data": {"type": "betaTesters", "attributes": {"email": a["username"], "firstName": a.get("firstName"), "lastName": a.get("lastName")}, "relationships": {"betaGroups": {"data": [{"type": "betaGroups", "id": inner[0]["id"]}]}}}})
            print("TestFlight: właściciel konta dodany:", "ok" if "_err" not in q else f"BŁĄD {q['_err']}")
        else: print("TestFlight: nie mogę odczytać listy osób", us.get("_err", ""))
    if bid and not inner[0]["attributes"].get("hasAccessToAllBuilds"):
        print("TestFlight: build dodany do grupy:", ok(api("POST", f"/v1/betaGroups/{inner[0]['id']}/relationships/builds", {"data": [{"type": "builds", "id": bid}]})))
