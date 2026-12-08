import requests
from datetime import datetime

URL = "https://clg-walch.monbureaunumerique.fr/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

r = requests.get(
    URL,
    headers=headers,
    timeout=20
)

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>

<title>Actualités Collège Charles Walch</title>
<link>{URL}</link>
<description>Test accès MBN</description>

<item>
<title>Test connexion</title>
<link>{URL}</link>
<description>Code HTTP : {r.status_code}</description>
</item>

</channel>
</rss>
"""

with open("rss.xml", "w", encoding="utf-8") as f:
    f.write(rss)
