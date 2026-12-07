from datetime import datetime

articles = [
    {
        "title": "Assemblée Générale de l'AS",
        "url": "https://clg-walch.monbureaunumerique.fr/activites-sportives/assemblee-generale-de-l-as-67004.htm"
    }
]

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>

<title>Actualités Collège Charles Walch</title>
<link>https://clg-walch.monbureaunumerique.fr/</link>
<description>Actualités du collège Charles Walch</description>
<lastBuildDate>{datetime.now()}</lastBuildDate>

"""

for article in articles:
    rss += f"""
<item>
<title>{article['title']}</title>
<link>{article['url']}</link>
<description>{article['title']}</description>
</item>
"""

rss += """
</channel>
</rss>
"""

with open("rss.xml", "w", encoding="utf-8") as f:
    f.write(rss)
