import requests
from datetime import datetime

URL = "https://clg-walch.monbureaunumerique.fr/l-etablissement/actualites/blog.do"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    r = requests.get(URL, headers=headers, timeout=20)

    status = r.status_code
    taille = len(r.text)

except Exception as e:
    status = f"ERREUR {e}"
    taille = 0

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>

<title>Test MBN Actualités</title>

<item>
<title>Résultat connexion</title>
<description>Code={status} Taille={taille}</description>
</item>

</channel>
</rss>
"""

with open("rss.xml", "w", encoding="utf-8") as f:
    f.write(rss)
