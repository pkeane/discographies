"""Writes <artist>/<artist>.json, a plain copy of the page's data block with named fields. Values stay as printed; empty fields are left out.
python3 tools/export_json.py [artist ...]    Each file is turned back into the data block and compared, so nothing can be lost."""
import collections, glob, html, json, os, re, sys
from extract import ROOT
URL = 'https://pkeane.github.io/discographies/'
TRACK = ['number', 'masters', 'title', 'writers', 'singles', 'albums', 'cds']
EXTRA = dict(bill_monroe='vocal_parts', flatt_and_scruggs='vocal_parts', bob_wills='vocal', bob_dylan_nashville='take', sons_of_the_pioneers='lead_singer',
             tennessee_ernie_ford='printed_in_red', uncle_dave_macon='artist_credit')
RICH = ['number', 'side', 'control_numbers', 'title', 'codes', 'writers', 'singles', 'cds']        # the label page has its own layout
SPLIT = dict(masters='; ', control_numbers='; ', writers=' - ', singles='; ', albums='; ', cds='; ')
SESSION = ['date', 'details', 'place', 'producer']
RECORD = ['record', 'artist', 'year', 'pressing_plant_date', 'billboard_dates', 'note', 'artist_on_page']
ABOUT = ('Session discography. Every value is as printed in the sources. "details" holds the session number, hours or artist credit. In "personnel", signs such as * # -1 '
         'tie a role to the tracks whose title has the same sign. Notes from "source" are in the discography used; notes from "editor" were added for this site. '
         '"singles" can also say "unissued". CDs are written set, disc/track. "labels" says what the start of a release number '
         'stands for; "20/47-1234" means both 20-1234 and 47-1234. What is covered, the outside sources and other abbreviations are in the Notes view of the page.')

def named(names, values):
    return {n: v.split(SPLIT[n]) if n in SPLIT else v for n, v in zip(names, values) if v}
def plain(names, d):
    return [SPLIT[n].join(d.get(n, [])) if n in SPLIT else d.get(n, '') for n in names]
def people(text):
    return [dict(zip(('name', 'role'), p.split(': ', 1))) for p in text.split('; ')] if text else []
def people_text(ps):
    return '; '.join(': '.join(p.values()) for p in ps)

def layout(folder, size):
    return RICH if folder == 'rich_r_tone' else (TRACK + [EXTRA.get(folder, '?')])[:size]

def to_json(folder, lines):
    sess = ['date', 'place', 'artist_credit'] if folder == 'rich_r_tone' else SESSION
    d, s, t, part, show = dict(labels={}, sessions=[], albums={}), None, None, '', ''
    for line in lines:
        k, *f = line.split('|')
        if k == 'H': part = f[0]; d.setdefault('parts', []).append(dict(zip(('heading', 'short'), f)))
        elif k == 'S': s = {**({'part': part} if part else {}), **named(sess, f), 'personnel': [], 'tracks': []}; d['sessions'].append(s); t = None; show = ''
        elif k == 'P': s['personnel'] = people(f[0])
        elif k == 'O' and len(f) == 2: s.setdefault('overdubs', []).append(dict(heading=f[0], personnel=people(f[1])))
        elif k == 'B' and folder == 'hank_williams': show = f[0]; s.setdefault('shows', []).append(dict(heading=f[0], name=f[1]))
        elif k == 'B': s.setdefault('hours', []).append(dict(hours=f[0], recorded=f[1]))
        elif k == 'T': t = {**named(layout(folder, len(f)), f), **({'show': show} if show else {})}; s['tracks'].append(t)
        elif k in 'NE': (t if t else s).setdefault('notes', []).append({'from': 'source' if k == 'N' else 'editor', 'text': f[0]})
        elif k == 'A': d['albums'][f[0]] = f[1]
        elif k == 'L': d['labels'].update({x: f[1] for x in f[0].split(', ')})
        elif k == 'G': d.setdefault('releases', []).append(dict(series=f[0], records=[]))
        elif k == 'R': d['releases'][-1]['records'].append(named(RECORD, f))
        elif k == 'O': d.setdefault('signed_no_record_known', []).append(named(['artist', 'billboard_date', 'label'], f))
        else: raise ValueError(line)
    return d

def to_lines(folder, d):
    """The data block again, without the order of the lines inside a session."""
    sess = ['date', 'place', 'artist_credit'] if folder == 'rich_r_tone' else SESSION
    out = ['|'.join(['H', *p.values()]) for p in d.get('parts', [])]
    notes = lambda x: [('N|' if n['from'] == 'source' else 'E|') + n['text'] for n in x.get('notes', [])]
    for s in d['sessions']:
        out += ['|'.join(['S', *plain(sess, s)]), 'P|' + people_text(s['personnel'])]
        out += ['O|' + o['heading'] + '|' + people_text(o['personnel']) for o in s.get('overdubs', [])]
        out += ['B|' + '|'.join(b.values()) for b in s.get('hours', []) + s.get('shows', [])] + notes(s)
        for t in s['tracks']: out += ['|'.join(['T', *plain(layout(folder, 9), t)]).rstrip('|')] + notes(t)
    for g in d.get('releases', []): out += ['G|' + g['series']] + ['|'.join(['R', *plain(RECORD, r)]) for r in g['records']]
    out += ['|'.join(['O', *plain(['artist', 'billboard_date', 'label'], x)]) for x in d.get('signed_no_record_known', [])]
    return out + [f'A|{k}|{v}' for k, v in d['albums'].items()] + [f'L|{k}|{v}' for k, v in d['labels'].items()]

def one_each(lines):
    """L|DL, DXS|Decca LP -> two lines"""
    return [x for l in lines for x in ([f"L|{k}|{l.split('|')[2]}" for k in l.split('|')[1].split(', ')] if l[:2] == 'L|' else [l])]

def sources():
    """folder -> sources, from the credits page"""
    out, a = collections.defaultdict(list), None
    for line in block('credits'):
        k, *f = line.split('|')
        if k == 'A': a = f[0]
        else: out[a].append({**dict(zip(('title', 'number', 'period'), f)), 'compilers': f[3].split('; ') if f[3] else [], **({'other_credits': f[4:]} if f[4:] else {})})
    return out

def block(folder):
    text = open(f'{ROOT}/{folder}/index.html', encoding='utf-8').read()
    m = re.search(r'<script type="text/plain" id="data">\n?(.*?)</script>', text, re.S)
    return [l for l in m[1].split('\n') if l] if m else None

if __name__ == '__main__':
    src, size = sources(), 0
    for path in sorted(glob.glob(ROOT + '/*/index.html')):
        folder = os.path.basename(os.path.dirname(path)); lines = block(folder)
        if folder in ('credits', 'musicians', 'studios') or not lines or sys.argv[1:] and folder not in sys.argv[1:]: continue
        title = html.unescape(re.search(r'<h1>(.*?)</h1>', open(path, encoding='utf-8').read())[1])
        d = to_json(folder, lines)
        a, b = (collections.Counter(l.rstrip('|') for l in x if l != 'P|') for x in (one_each(lines), to_lines(folder, d)))       # an empty P line says nothing
        if a != b: print('NOT THE SAME', folder, sum((a - b).values()), list((a - b))[:3], list((b - a))[:3])
        d = {'title': title, 'page': f'{URL}{folder}/', 'about': ABOUT, 'sources': src[folder], **d}
        text = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
        open(f'{ROOT}/{folder}/{folder}.json', 'w', encoding='utf-8').write(text); size += len(text.encode())
        print(folder, len(d['sessions']), sum(len(s['tracks']) for s in d['sessions']), len(text) // 1024, 'KB')
    print('total', size // 1024, 'KB')
