#!/usr/bin/env python3
"""App Store Connect: zaklada Bundle ID gry, jesli go nie ma, i sprawdza, czy istnieje aplikacja.  asc.py KEY.p8"""
import os, sys, json, time, base64, hashlib, subprocess, urllib.request, urllib.error, pathlib

ISS, KID, P8 = os.environ["ASC_ISSUER_ID"], os.environ["ASC_KEY_ID"], sys.argv[1]
BID, NAME = "com.cubemobilegames.sling", "Slingshot"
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

r = api("GET", f"/v1/bundleIds?filter[identifier]={BID}")
if "_err" in r: print("::error::App Store Connect odrzuca klucz:", r); sys.exit(1)
if not [x for x in r.get("data", []) if x["attributes"]["identifier"] == BID]:
    r = api("POST", "/v1/bundleIds", {"data": {"type": "bundleIds", "attributes": {"identifier": BID, "name": NAME, "platform": "IOS"}}})
    print("Bundle ID:", "zalozony" if "_err" not in r else r)
r = api("GET", f"/v1/apps?filter[bundleId]={BID}")
if [x for x in r.get("data", []) if x["attributes"]["bundleId"] == BID]: print("APLIKACJA=TAK")
else: print("APLIKACJA=NIE"); sys.exit(0)
# certyfikaty deweloperskie tworzone przez poprzednie budowy (Apple ma ich limit), tak samo jak w Tape It
r = api("GET", "/v1/certificates?limit=200")
for c in r.get("data", []):
    at = c["attributes"]
    if at.get("certificateType") == "DEVELOPMENT" and (at.get("displayName") or "") == "Created via API": api("DELETE", "/v1/certificates/" + c["id"])
