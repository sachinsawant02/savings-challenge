import json, subprocess, urllib.request, sys

PROJECT = "savings-challenge-2a8c6"
RAW = "https://raw.githubusercontent.com/sachinsawant02/savings-challenge/main/firestore.rules"

def token():
    return subprocess.check_output(["gcloud", "auth", "print-access-token"]).decode().strip()

def post(url, body, tok, method="POST"):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method=method,
                                 headers={"Authorization": "Bearer " + tok,
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

rules = urllib.request.urlopen(RAW, timeout=30).read().decode()
tok = token()
base = "https://firebaserules.googleapis.com/v1/projects/" + PROJECT
rs = post(base + "/rulesets", {"source": {"files": [{"name": "firestore.rules", "content": rules}]}}, tok)
name = rs["name"]
print("ruleset", name)
rel = post(base + "/releases/cloud.firestore", {"release": {"name": "projects/" + PROJECT + "/releases/cloud.firestore",
                                                             "rulesetName": name}}, tok, method="PATCH")
print("release updated:", rel.get("rulesetName", rel))
