"""The app version the site describes. On every release change VERSION and UPDATED, then rebuild (see README).
Texts about a newer version are already written and wait: `since('1.0.17')` is false until VERSION says so."""
VERSION = '1.0.16'
UPDATED = '2026-12-29'  # set to the day of publishing: the day the texts changed; also the date in sitemap.xml
V = '12'  # bump when style.css or pictures change: makes browsers load the new ones
RELEASED = {'move'}  # features already in Google Play that guides wait for: 'move' = moving from another app (app PR 34)

def since(v):
    """Is app version `v` already out, as far as this site is concerned?"""
    return tuple(map(int, VERSION.split('.'))) >= tuple(map(int, v.split('.')))

MONTH = ('January February March April May June July August September October November December'.split())[int(UPDATED[5:7]) - 1] + ' ' + UPDATED[:4]
