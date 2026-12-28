"""Read the data blocks of all discography pages. Used by the pages that combine them."""
import re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def credits(text):
    """'Name: role/role; Name: role' -> [(name, roles)]"""
    out = []
    for part in text.split(';'):
        if part.strip():
            *group, name, role = part.split(': ') if ': ' in part else (part.strip().rstrip(':'), '')
            out += [(g.strip(), '') for g in group] + [(name.strip(), role.strip())]     # 'Group: Name: role'
    return out

def sessions():
    """One dict per S record. id is the anchor the page itself uses: s1, s2, ... in order of the S records."""
    for path in sorted(glob.glob(ROOT + '/*/index.html')):
        folder = os.path.basename(os.path.dirname(path))
        html = open(path, encoding='utf-8').read()
        block = re.search(r'<script type="text/plain" id="data">\n?(.*?)</script>', html, re.S)
        if folder in ('credits', 'musicians', 'studios') or not block: continue
        title = re.search(r'<h1>(.*?)</h1>', html)[1].replace('&amp;', '&')
        n, s, head = 0, None, ''
        for line in block[1].split('\n'):
            kind, *f = line.split('|')
            if kind == 'H': head = f[0]
            elif kind == 'S':
                if s: yield s
                n += 1
                label = folder == 'rich_r_tone'
                s = dict(folder=folder, artist=head if label else title, id=f's{n}', date=f[0],
                         num='' if label else f[1], place=f[1] if label else f[2], credits=[], over=[], titles=[], masters=[])
            elif kind == 'T' and s and len(f) > 2: s['masters'].append(f[1]); s['titles'].append(f[2])
            elif kind == 'P' and s: s['credits'] += credits(f[-1])
            elif kind == 'O' and s and not label: s['over'] += credits(f[-1])
        if s: yield s

NOT_PLAYING = re.compile(r'^(associate |executive |co-)?(engineers?|contractor|leader|bandleader|(string )?arrang\w+|supervisor|producer|conductor|a&r.*|interview\w*|technician)$', re.I)
UNSURE = re.compile(r'\b(poss|prob)(\.|ibly|ably)|\?', re.I)

def people(name, role):
    """One credit -> [(printed name, sure, plays)]. Splits lists of names, 'A or B', and members in brackets."""
    roles = [re.sub(r'\(.*?\)|[*#†‡¹²³]+|-\d$', '', r).strip() for r in role.split('/')]
    plays = not role or any(r and not NOT_PLAYING.match(r) for r in roles)
    unsure = bool(UNSURE.search(name) or UNSURE.search(role) or re.search(r' or | and/or |/', name))
    name = re.sub(r'"?(Cedric Rainwater),?"? aka Howard Watts', 'Howard Watts', name).replace(' (doubling)', '')
    inner = re.findall(r'\(([^()]*?(?:,|&| and )[^()]*)\)', name)
    outer = re.sub(r'\([^()]*(?:,|&| and )[^()]*\)', '', name)
    out = []
    for text in [outer] + inner:
        for n in re.split(r',(?! ?(?:Jr|Sr|jr|sr|I{2,3}|IV)\b)| and/or | or | & |/', text):
            n = re.sub(r'^\W*((poss|prob)(\.|ibly|ably)|with|and|plus) ', '', n.strip(), flags=re.I)
            n = re.sub(r'\s*[?*#†‡¹²³]+$', '', n).strip().replace('“', "'").replace('”', "'").replace('"', "'").replace('’', "'").replace('‘', "'")
            if n: out.append((n, not unsure, plays))
    return out
