"""Build the company-wise revision sheets in data/co/.

Source: github.com/liquidslr/leetcode-company-wise-problems (LeetCode company tags with
how often each problem was asked in the last 30 days, 3 months, 6 months and earlier).

For each company the sheet takes up to CAP problems: first the ones asked in the last
six months, most frequent first, then the rest by all-time frequency. Every problem is
checked against LeetCode itself (title, difficulty, topics, premium flag); anything
LeetCode does not return is dropped and logged, and SQL/shell problems are skipped.
Premium problems that have a free copy elsewhere (FREE below) also get that link.

Usage: python3 scripts/build_companies.py [Company ...]   (default: every company below)
"""
import csv, io, json, os, sys, time, urllib.parse, urllib.request, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'co')
REPO = 'liquidslr/leetcode-company-wise-problems'
COMPANIES = ['Rubrik', 'Meta', 'Apple', 'Google', 'Uber', 'Stripe', 'Atlassian', 'Microsoft', 'Amazon']
WINDOWS = ['1. Thirty Days.csv', '2. Three Months.csv', '3. Six Months.csv', '4. More Than Six Months.csv', '5. All.csv']
CAP = 100
KEEP = {'Algorithms', 'Concurrency'}  # SQL, shell and pandas problems are left out of a DSA sheet
# Premium LeetCode problems with a free copy elsewhere, checked statement by statement.
FREE = {
    'group-shifted-strings': 'https://www.geeksforgeeks.org/problems/group-shifted-string/1',
    'meeting-rooms-ii': 'https://www.geeksforgeeks.org/problems/attend-all-meetings-ii/1',
    'alien-dictionary': 'https://www.geeksforgeeks.org/problems/alien-dictionary/1',
    'paint-fence': 'https://www.geeksforgeeks.org/problems/painting-the-fence3727/1',
}
UA = 'grind-tracker-builder'


def get(url, data=None, headers=None, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 * (i + 1))
        except Exception:
            time.sleep(2 * (i + 1))
    raise RuntimeError('failed: ' + url)


def slug_of(link):
    p = urllib.parse.urlparse(link.strip()).path.strip('/').split('/')
    return p[1] if len(p) >= 2 and p[0] == 'problems' else None


def windows(company):
    """Return {slug: {'t', 'f': [freq per window or None]}} from the five CSVs."""
    rows = {}
    for wi, name in enumerate(WINDOWS):
        url = f'https://raw.githubusercontent.com/{REPO}/main/{urllib.parse.quote(company)}/{urllib.parse.quote(name)}'
        body = get(url) or ''
        for r in csv.DictReader(io.StringIO(body)):
            s = slug_of(r.get('Link', ''))
            if not s:
                continue
            e = rows.setdefault(s, {'t': r['Title'].strip(), 'f': [None] * len(WINDOWS)})
            try:
                e['f'][wi] = float(r['Frequency'])
            except ValueError:
                e['f'][wi] = 0.0
    return rows


def pick(rows):
    """The windows are cumulative (30 days within 3 months within 6 months), so recent
    problems rank by their six-month frequency and the rest by all-time frequency."""
    recent = sorted((s for s, e in rows.items() if e['f'][2] is not None), key=lambda s: (-rows[s]['f'][2], s))
    seen = set(recent)
    rest = sorted((s for s in rows if s not in seen), key=lambda s: (-(rows[s]['f'][4] or rows[s]['f'][3] or 0), s))
    return recent + rest


def leetcode(slugs):
    """Look slugs up on LeetCode, 20 per request. Returns {slug: question or None}."""
    out = {}
    for i in range(0, len(slugs), 20):
        part = slugs[i:i + 20]
        fields = ' '.join(f'q{j}: question(titleSlug: {json.dumps(s)}) {{ questionFrontendId title titleSlug difficulty isPaidOnly categoryTitle topicTags {{ name }} }}' for j, s in enumerate(part))
        body = get('https://leetcode.com/graphql', json.dumps({'query': '{ ' + fields + ' }'}).encode(),
                   {'Content-Type': 'application/json', 'Referer': 'https://leetcode.com'})
        data = (json.loads(body) or {}).get('data') or {}
        for j, s in enumerate(part):
            out[s] = data.get(f'q{j}')
        time.sleep(0.4)
    return out


def build(company):
    rows = windows(company)
    order = pick(rows)
    info = {}
    items, dropped, skipped = [], [], []
    for k, s in enumerate(order):
        if s not in info:
            info.update(leetcode(order[k:k + 60]))
        q = info.get(s)
        if not q or q['titleSlug'] != s:
            dropped.append(s)
            continue
        if q['categoryTitle'] not in KEEP:
            skipped.append(s)
            continue
        f = rows[s]['f']
        r = next((i for i in range(3) if f[i] is not None), 3)  # 0: last 30 days, 1: 3 months, 2: 6 months, 3: earlier
        items.append({
            'id': int(q['questionFrontendId']) if q['questionFrontendId'].isdigit() else q['questionFrontendId'],
            't': q['title'], 's': s, 'd': q['difficulty'][0],
            'f': round((f[2] if r < 3 else (f[4] or f[3])) or 0, 1),
            'r': r, 'tp': [t['name'] for t in q['topicTags']][:4], 'pr': bool(q['isPaidOnly']),
        })
        if q['isPaidOnly'] and s in FREE:
            items[-1]['fu'] = FREE[s]
        if len(items) == CAP:
            break
    slug = company.lower()
    doc = {'name': company, 'slug': slug, 'built': dt.date.today().isoformat(), 'source': f'https://github.com/{REPO}',
           'tagged': len(rows), 'recent': sum(1 for e in rows.values() if e['f'][2] is not None), 'items': items}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, slug + '.json'), 'w') as fh:
        json.dump(doc, fh, ensure_ascii=False, separators=(',', ':'))
    print(f"{company:10} tagged {len(rows):4}  recent {doc['recent']:4}  kept {len(items):3}  premium {sum(i['pr'] for i in items):3}  not on LeetCode {dropped}  not DSA {skipped}")
    return doc


def index():
    docs = [json.load(open(os.path.join(OUT, c.lower() + '.json'))) for c in COMPANIES if os.path.exists(os.path.join(OUT, c.lower() + '.json'))]
    idx = [{'name': d['name'], 'slug': d['slug'], 'n': len(d['items']), 'tagged': d['tagged'], 'recent': d['recent'], 'built': d['built']} for d in docs]
    with open(os.path.join(OUT, 'index.json'), 'w') as fh:
        json.dump(idx, fh, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--index']:
        index(); sys.exit()
    for c in args or COMPANIES:
        if c not in COMPANIES:
            sys.exit('unknown company: ' + c)
        build(c)
    index()
