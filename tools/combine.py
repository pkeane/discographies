"""Musicians and studios across all discographies. python3 tools/combine.py : ranked lists and checks."""
import re, os, collections, difflib
from extract import sessions, people, UNSURE
HERE = os.path.dirname(os.path.abspath(__file__))
MONTH = {m: i for i, m in enumerate('january february march april may june july august september october november december'.split(), 1)}

def lines(name):
    return [l.rstrip('\n').split('|') for l in open(f'{HERE}/{name}', encoding='utf-8') if l.strip() and l[0] != '#']

def day(text):
    """(year, month, day, full date?) for sorting; 0 where the printed date does not say."""
    y = re.search(r'\b(1[89]\d\d|20\d\d)\b', text)
    m = re.search('(?i)' + '|'.join(MONTH), text)
    d = re.search(r'[a-z] (\d{1,2})\b(?!\d)', text)
    m = MONTH[m[0].lower()] if m else 0
    return int(y[1]) if y else 9999, m, int(d[1]) if d and m else 0

def order(text):
    """Sort key: as day(), with an approximate month for seasons and for early, mid and late."""
    y, m, d = day(text)
    if y < 9999 and not m:
        w = re.search('(?i)early|spring|mid|summer|fall|autumn|late|winter', text)
        m = dict(early=1, spring=3, mid=5, summer=6, fall=9, autumn=9, late=11, winter=12)[w[0].lower()] if w else 0
    return y, m, d

def load():
    S = list(sessions())
    form, own, group, out, every = {}, {}, set(), set(), []
    for name, pages, forms in lines('people.txt'):
        if name[0] == '!': out.add((name[1:], pages, int(forms))); continue
        if name[0] == '+': every.append((name[1:], pages)); continue
        if name[0] == '=': name = name[1:]; group.add(name)
        own[name] = set(pages.split())
        for f in forms.split('; '):
            assert f not in form, f'{f}: listed twice'
            form[f] = name
    given = {(f[1], f[2]): (f[0][1:], f[3] == 'sure') for f in lines('studios.txt') if f[0][0] == '+'}
    studios = [(f[0], f[1], f[2].split('; ')) for f in lines('studios.txt') if f[0][0] != '+']
    left = collections.defaultdict(list)
    for s in S:
        s['day'] = day(s['date']); s['sort'] = order(s['date']); s['people'] = {}
        for name, role in s['credits'] + s['over']:
            for printed, sure, plays in people(name, role):
                if printed not in form: left[printed].append(s['folder'])
                elif plays and (form[printed], s['folder'], s['day'][0]) not in out: s['people'][form[printed]] = sure or s['people'].get(form[printed], False)
        for name, page in every:
            if s['folder'] == page: s['people'][name] = True
        s['studio'] = None
        ym = '%d-%02d' % s['day'][:2]
        for n, p, parts in studios:
            for part in parts:
                t = re.match(r'(\d{4}-\d\d)\.\.(\d{4}-\d\d): (.*)', part)
                if (t and t[1] <= ym <= t[2] and t[3] in s['place']) or (not t and part in s['place']): s['studio'] = n; break
            if s['studio']: break
        s['studio_sure'] = not UNSURE.search(s['place']) and ' or ' not in s['place']
        for k in (s['date'], s['num']):
            if (s['folder'], k) in given: s['studio'], s['studio_sure'] = given.pop((s['folder'], k))
    assert not given, given
    # the same session on two pages: same full date, same studio and a title in common
    key = lambda t: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)|\[.*?\]', '', t.lower()))
    by = collections.defaultdict(list)
    for s in S:
        if all(s['day']): by[s['day']].append(s)
    for s in S: s['same'] = s
    pairs = []
    for group_ in by.values():
        for i, a in enumerate(group_):
            for b in group_[i+1:]:
                common = {key(t) for t in a['titles']} & {key(t) for t in b['titles']} - {''}
                if a['folder'] != b['folder'] and a['studio'] == b['studio'] and common: b['same'] = a['same']; pairs.append((a, b, common))
    return S, own, group, studios, left, form, pairs

def rank(S, own):
    """name -> (sessions counted once, pages), sure credits only, own pages left out"""
    n, pages, poss = collections.defaultdict(set), collections.defaultdict(set), collections.Counter()
    for s in S:
        for name, sure in s['people'].items():
            if s['folder'] in own[name]: continue
            if sure: n[name].add(id(s['same'])); pages[name].add(s['folder'])
            else: poss[name] += 1
    return {k: (len(v), len(pages[k]), poss[k]) for k, v in n.items()}

if __name__ == '__main__':
    S, own, group, studios, left, form, pairs = load()
    R = rank(S, own)
    order = sorted(R, key=lambda k: -R[k][0])
    print('MUSICIANS on 3 or more pages: sessions, pages, possible')
    i = 0
    for k in order:
        if R[k][1] >= 3 and k not in group: i += 1; print(i, k, *R[k])
    print('GROUPS', [(k, *R[k]) for k in order if k in group])
    print('LEFT OUT, fewer than 3 pages', [(k, *R[k]) for k in order if R[k][1] < 3 and k not in group])
    print('STUDIOS: sessions, possible, pages, years')
    c = collections.defaultdict(lambda: [set(), 0, set(), []])
    for s in S:
        if s['studio']:
            x = c[s['studio']]
            if s['studio_sure']: x[0].add(id(s['same']))
            else: x[1] += 1
            x[2].add(s['folder']); x[3].append(s['day'][0])
    for i, (k, x) in enumerate(sorted(c.items(), key=lambda z: -len(z[1][0])), 1): print(i, k, len(x[0]), x[1], len(x[2]), min(x[3]), max(y for y in x[3] if y < 9999) )
    print('SAME SESSION', len(pairs))
    for a, b, t in pairs: print(' ', a['date'], a['folder'], a['id'], b['folder'], b['id'], sorted(t)[:3], '|', a['place'][:30], '|', b['place'][:30])
    print('PLACES not used, 5 or more', [x for x in collections.Counter(s['place'] for s in S if not s['studio']).most_common(60) if x[1] > 4])
