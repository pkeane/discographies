"""Writes musicians/index.html and studios/index.html from all discography pages, people.txt and studios.txt.
Run it again after any change to a discography: the links use the position of a session on its page."""
import json, os, re, collections
from combine import load, rank
from extract import ROOT, people

TOP_MUSICIANS, TOP_STUDIOS = 100, 25          # ties at the end are included
SINGERS = {'Gordon Stoker', 'Louis Nunley', 'Millie Kirkham', 'Neal Matthews', 'Hoyt Hawkins', 'Bill Wright', 'Ray Walker', 'Dottie Dillard',
           'Anita Kerr', 'Anna Patricia Williams', 'Bonnie Owens'}   # left out of the musicians (Peter); the groups are listed
ALSO = ['Zeke Turner', 'Zeb Turner']           # "also of interest": below the cutoff, chosen by Peter
ALSO_STUDIOS = ['E. T. Herzog Studio']

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower().replace("'", '')).strip('-')

def cut(order, count, limit):
    """the first `limit` names, and any more with the same count as the last one"""
    return [k for k in order if count(k) >= count(order[min(limit, len(order)) - 1])]

def short(place):
    """Printed name of the studio and town, without the street address."""
    if re.search(r' or | / |;', place): return place
    parts = place.split(', ')
    street = r"\d[\d /-]*[A-Z\d].*|.*(Ferry Road|Salem Road)$|[SN]\.?E\.?$"
    parts = [re.sub(r'(Hollywood) \d+$', r'\1', p) for i, p in enumerate(parts) if i == 0 or not re.match(street, p)]
    parts[-1] = re.sub(r'(California|CA) \d{5}$', 'California', parts[-1])
    parts[-1] = {'TN': 'Tennessee', 'CA': 'California', 'TX': 'Texas'}.get(parts[-1], parts[-1])
    return re.sub(r' 1525 McGavock Street', '', ', '.join(parts))

PLAYS = [('steel guitar', r'steel|dobro'), ('bass', r'bass(?! vocal)'), ('piano', r'piano|keyboard'), ('organ', 'organ'), ('drums', 'drum'),
         ('fiddle', 'fiddle|violin'), ('harmonica', 'harmonica'), ('banjo', 'banjo'), ('mandolin', 'mandolin'), ('percussion', 'percussion|bongo'),
         ('accordion', 'accordion'), ('vibes', 'vibes|vibraphone'), ('autoharp', 'autoharp'), ('vocal', 'vocal|chorus'), ('guitar', 'guitar')]

def main():
    S, own, group, studios, left, form, pairs = load()
    R = rank(S, own)
    order = sorted((k for k in R if R[k][1] >= 3 and k not in SINGERS), key=lambda k: (-R[k][0], k))
    musicians = cut([k for k in order if k not in group], lambda k: R[k][0], TOP_MUSICIANS)
    groups = [k for k in order if k in group and R[k][0] >= R[musicians[-1]][0]]

    also = sorted((k for k in ALSO if k not in musicians), key=lambda k: -R[k][0])

    members = collections.defaultdict(list)                       # one session, on one or more pages
    for s in S: members[id(s['same'])].append(s)
    by_studio = collections.defaultdict(list)
    for m in members.values():
        if m[0]['studio']: by_studio[m[0]['studio']].append(m)
    sure = lambda k: sum(any(s['studio_sure'] for s in m) for m in by_studio[k])
    top_studios = cut(sorted(by_studio, key=lambda k: (-sure(k), k)), sure, TOP_STUDIOS)
    also_studios = [k for k in ALSO_STUDIOS if k not in top_studios]

    when = lambda m: (m[0]['sort'], m[0]['folder'], int(m[0]['id'][1:]))
    def years(ms):
        y = [m[0]['day'][0] for m in ms if m[0]['day'][0] < 9999]
        return f'{min(y)}–{max(y)}' if min(y) < max(y) else str(y[0])
    def session(m, main):
        pages = [main] + [s for s in m if s is not main]
        return [[[s['folder'], s['artist'], s['id']] for s in pages], main['date'], main['day'][0] if main['day'][0] < 9999 else 0]

    def person(name):
        rows, plays, n = [], collections.Counter(), 0
        ms = [m for m in members.values() if any(name in s['people'] and s['folder'] not in own[name] for s in m)]
        named = lambda credits: [r for c, r in credits if any(form.get(p) == name and pl for p, _, pl in people(c, r))]
        for m in sorted(ms, key=when):
            mine = [s for s in m if name in s['people'] and s['folder'] not in own[name]]
            certain = [s for s in mine if s['people'][name]]
            s = (certain or mine)[0]; n += bool(certain)
            over = any(named(x['over']) for x in mine) and not any(named(x['credits']) for x in mine)
            for role in named(s['credits'] + s['over']) if certain else []:
                for r in role.split('/'):
                    k = next((k for k, pat in PLAYS if re.search(pat, r, re.I)), None)
                    if k: plays[k] += 1
            rows.append(session(m, s) + [short(s['place']), slug(s['studio']) if s['studio'] in top_studios + also_studios else '',
                                         (0 if certain else 1) + (2 if over else 0)])
        assert n == R[name][0], (name, n, R[name])
        most = [k for k, c in plays.most_common(3) if c >= .1 * sum(plays.values())]
        return dict(id=slug(name), name=name, sub='group' if name in group else ', '.join(most), n=n, poss=len(rows) - n, years=years(ms),
                    rows=rows, group=name in group, also=name in also, forms=[f for f in form if form[f] == name and f != name],
                    own=[[f, next(s['artist'] for s in S if s['folder'] == f)] for f in sorted(own[name])])

    def studio(name):
        ms = sorted(by_studio[name], key=when); n = sure(name)
        rows = [session(m, m[0]) + [m[0]['place'], '', 0 if any(s['studio_sure'] for s in m) else 1] for m in ms]
        return dict(id=slug(name), name=name, sub=next(p for k, p, _ in studios if k == name), n=n, poss=len(ms) - n, years=years(ms),
                    rows=rows, forms=[], own=[], group=False, also=name in also_studios)

    facts = dict(SESSIONS=f'{len(members):,}', PAGES=str(len({s['folder'] for s in S})), LAST=str(R[musicians[-1]][0]), NMUS=str(len(musicians)),
                 NSTU=str(len(top_studios)), LASTSTU=str(sure(top_studios[-1])), SAME=str(len(S) - len(members)),
                 NOPLACE=f"{sum(m[0]['studio'] not in top_studios + also_studios for m in members.values()):,}")
    template = open(f'{ROOT}/tools/combined.html', encoding='utf-8').read()
    for folder, data in (('musicians', [person(k) for k in musicians + groups + also]), ('studios', [studio(k) for k in top_studios + also_studios])):
        html = template
        for part in ('musicians', 'studios'):                      # keep only the parts for this page
            html = re.sub(rf'<!--{part}-->(.*?)<!--/{part}-->\n?', (lambda m: m[1]) if part == folder else '', html, flags=re.S)
        for k, v in facts.items(): html = html.replace('{{' + k + '}}', v)
        put = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
        rows = {}                                                  # each session once; entries refer to it by its place in the list
        for d in data: d['rows'] = [[rows.setdefault(put(r[:5]), len(rows)), r[5]] for r in d['rows']]
        text = '{"sessions":[\n' + ',\n'.join(rows) + '\n],"entries":[\n' + ',\n'.join(map(put, data)) + '\n]}'
        assert '</' not in text and len({d['id'] for d in data}) == len(data)
        html = html.replace('{{DATA}}', text)
        assert '{{' not in html
        os.makedirs(f'{ROOT}/{folder}', exist_ok=True)
        open(f'{ROOT}/{folder}/index.html', 'w', encoding='utf-8').write(html)
        print(folder, len(data), 'entries', sum(len(d['rows']) for d in data), 'rows', len(html) // 1024, 'KB')

if __name__ == '__main__': main()
