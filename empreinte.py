"""Recalcule l'empreinte du script de index.html dans la règle de sécurité (Content-Security-Policy).
À lancer après chaque modification de index.html, sinon la page reste blanche. « --test » vérifie sans modifier."""
import base64, hashlib, re, sys

t = open("index.html", encoding="utf-8", newline="").read()
js = re.findall(r"<script>(.*?)</script>", t.replace("\r\n", "\n"), re.S)
assert len(js) == 1, "un seul script est attendu dans la page"
h = "'sha256-" + base64.b64encode(hashlib.sha256(js[0].encode()).digest()).decode() + "'"
n = re.sub(r"'sha256-[^']*'", lambda m: h, t, count=1)
if "--test" in sys.argv:
    sys.exit(0 if n == t else "EMPREINTE PÉRIMÉE : lancer python3 empreinte.py")
open("index.html", "w", encoding="utf-8", newline="").write(n)
print(h)
