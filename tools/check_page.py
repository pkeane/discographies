# Checks the .dom files from render.sh: "undefined"/NaN, broken internal links; prints status lines, people, grouped songs.
import re, html, glob, os, sys
ids, links, D = set(), set(), {}
for f in sorted(glob.glob(sys.argv[1] + '/*.dom')):
    t = open(f).read(); m = t[t.index('<main'):t.index('</main>')]; v = os.path.basename(f)[:-4]; D[v] = m
    ids |= set(re.findall(r'id="([^"]+)"', m)); links |= set(re.findall(r'href="#([^"]+)"', m))
    print(v, len(m), 'UNDEFINED' if 'undefined' in m else '', 'NAN' if 'NaN' in m else '')
print('links', len(links), 'broken', sorted(l for l in links if l not in ids and l not in D))
for s in re.findall(r'<p class="status">(.*?)</p>', ''.join(D.values())): print('-', html.unescape(s))
ppl = re.findall(r'<summary><b>(.*?)</b> <span class="w">(.*?)</span>', D.get('people', ''))
print('PEOPLE', len(ppl)); print(' | '.join(html.unescape(f'{a} [{b}]') for a, b in ppl))
songs = re.findall(r'<div><b>([^<]*)</b>(.*?)</div>', D.get('songs', ''), re.S)
print('SONGS WITH SEVERAL ENTRIES'); print(' | '.join(html.unescape(t) for t, rest in songs if rest.count('href="#sessions/') > 1))
