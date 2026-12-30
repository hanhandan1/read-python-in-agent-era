"""Repack the offline reader from its existing editions and the Studio sources."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HTML = HERE.parent / 'index.html'


def read(path):
    return path.read_text(encoding='utf-8')


def pack(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def catalog(edition):
    old = [row[1] for row in edition['labs'][:16]]
    groups, data = [], []
    for line in read(HERE / 'labs.txt').splitlines():
        if not line or line.startswith('#'):
            continue
        row = line.split('|')
        if len(row) == 2:
            groups.append(row)
        else:
            data.append([len(groups)-1, int(row[0]), row[1], row[2], *row[3:]])
    assert len({item[1] for item in data}) == len(data) == 115
    assert [sum(x[0] == j for x in data) for j in range(12)] == [10,10,12,10,8,8,10,8,6,10,15,8]
    data.sort(key=lambda x: old.index(x[1]) if x[1] in old else 16)
    assert [x[1] for x in data[:16]] == old
    return groups, data


def slot(html, key, anchor, value):
    left, right = f'/* {key} begin */', f'/* {key} end */'
    if left in html:
        before, tail = html.split(left, 1)
        after = tail.split(right, 1)[1]
    else:
        before, after = html.split(anchor, 1)
        after = '\n' + anchor + after
    return before + left + '\n' + value.strip() + '\n' + right + after


def main():
    html = read(HTML)
    edition = json.loads(html.split('const zh=', 1)[1].splitlines()[0])
    groups, records = catalog(edition)
    from course import load_course, sync_guides, apply_docs
    course = load_course()
    english = json.loads(html.split('const en=', 1)[1].splitlines()[0])
    assets = {'groups': groups, 'records': records, 'course': course}
    guide_row = next(s for s in html.splitlines() if s.startswith('const guides='))
    guides = sync_guides(json.loads(guide_row.split('=',1)[1]), [edition, english])
    html = html.replace(guide_row, 'const guides=' + pack(guides), 1)
    apply_docs([edition, english], records, course)
    html = slot(html, 'studio style', '</style>', read(HERE / 'studio.css'))
    script = 'const curriculum=' + pack(assets) + '\n'
    for name in ('simulations', 'workshop', 'studio'):
        script += read(HERE / (name+'.js')) + '\n'
    html = slot(html, 'studio code', 'window.onhashchange=()=>render();render()', script + "\nupdateHeader();$('language').onclick=switchLanguage;")
    HTML.write_text(html, encoding='utf-8', newline='\n')
    print(len(records), 'experiments,', sum(len(x)>4 for x in records), 'simulators,', len(html), 'characters')


if __name__ == '__main__':
    main()
