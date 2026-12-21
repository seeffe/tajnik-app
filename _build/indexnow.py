"""Tells Bing (and the other IndexNow engines) that the pages changed. Run AFTER the merge is live:
python3 _build/indexnow.py. The key file in the site root proves the site is ours; it is public by design."""
import json, os, re, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://seeffe.github.io/tajnik-app/'
KEY = '43a1f27a620bf4b6b3f31e8d6048081c'
urls = re.findall(r'<loc>(.*?)</loc>', open(os.path.join(ROOT, 'sitemap.xml')).read())
body = {'host': 'seeffe.github.io', 'key': KEY, 'keyLocation': BASE + KEY + '.txt', 'urlList': urls}
req = urllib.request.Request('https://api.indexnow.org/indexnow', json.dumps(body).encode(), {'Content-Type': 'application/json; charset=utf-8'})
print(urllib.request.urlopen(req).status, len(urls), 'urls sent')
