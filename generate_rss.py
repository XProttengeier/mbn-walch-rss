from datetime import datetime

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
<title>Actualités Collège Charles Walch</title>
<link>https://clg-walch.monbureaunumerique.fr/</link>
<description>Actualités du collège Charles Walch</description>

<item>
<title>Test Python</title>
<link>https://clg-walch.monbureaunumerique.fr/</link>
<description>Flux généré le {datetime.now()}</description>
</item>

</channel>
</rss>
"""

with open("rss.xml", "w", encoding="utf-8") as f:
    f.write(rss)
