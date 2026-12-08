import requests
from datetime import datetime

URL = "https://clg-walch.monbureaunumerique.fr/"

r = requests.get(URL, timeout=20)

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
<title>Actualités Collège Charles Walch</title>
<link>{URL}</link>
<description>Test accès MBN</description>
<lastBuildDate>{datetime.now()}</lastBuildDate>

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
