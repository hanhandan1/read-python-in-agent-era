"""Compile bilingual workshop notes and source excerpts without running user code."""
import ast
import re
from html import escape
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FILES = ['levels', 'deep', 'libs', 'stages']
NAMES = [('代码审查八级训练','Eight levels of code review'),
         ('原理拆解','Deep dives'), ('核心库精读','Reading libraries'),
         ('编程助手十八站','The coding assistant in 18 stages')]
PAGES = ['review-lab', 'deep-dive', 'library-guide', 'assistant']
QUICK = ['依次进入「实验室」和「学习路线」。点击符号查释义，点击行号设断点，方向键单步。切换原例和改动版后，先预测再查看结果。打开「我的学习」可以导出笔记、错题和掌握度。导入只合并学习数据，保留已有笔记。',
         'Open Studio and Paths. Select a token to inspect it, a line number to toggle a breakpoint or use arrow keys to step. Predict the outcome before switching examples. In My study, export notes, missed tasks and mastery. Import merges learning data and retains prior notes.']
LIMITS = ['115 个实验对应 115 章的 Python 主线程实录，其中 29 个另有可调原理模拟。原来的 16 个图解保留在对应实验下。编辑区仅模拟基础语法，完整版需保存为 .py 在本机运行。模型、服务与审批均使用本地样本。浏览器可能隔离不同文件路径的存储，请在移动阅读器前导出。',
          'The 115 labs use 115 chapters of recorded Python main-thread events. Of these, 29 also offer adjustable simulations. The original 16 walkthroughs remain in their labs. The editor simulates a small syntax subset. Save a .py file for full local Python. Models, services and approvals use fixtures. Export before moving the reader, since storage may depend on the path.']
CHANGES = [
    '统一中英文学习路线与阅读器目录，修正错题重练和笔记合并，校订边界测试讲解与实验图示。',
    'Aligned both roadmaps with the reader, corrected retries and note merging, and clarified boundary tests and diagrams.'
]


def roadmap(root):
    """Use the published chapter lists, including their order and checkpoints."""
    sections = read(root/'ROADMAP.md').split('\n## ')[1:-1]
    if len(sections) != 6:
        raise ValueError(f'Expected six paths in {root}')
    routes = []
    for section in sections:
        title, links, goal = section.strip().split('\n\n')
        ids = []
        for link in links.split(' → '):
            match = re.fullmatch(r'\[(\d{3}) .+?\]\(book/\1[^)]*\)', link)
            if not match or not 1 <= int(match[1]) <= 158:
                raise ValueError(f'Invalid chapter in {title}: {link}')
            ids.append(int(match[1]))
        if len(set(ids)) != len(ids):
            raise ValueError(f'Duplicate chapter in {title}')
        routes.append((title, ids, goal.replace('**', '')))
    return routes


def learning_paths():
    paths = []
    for zh, en in zip(roadmap(ROOT), roadmap(ROOT/'en'), strict=True):
        if zh[1] != en[1]:
            raise ValueError(f'Route mismatch: {zh[0]} / {en[0]}')
        paths.append([zh[0], en[0], zh[1]])
    return paths


def read(path):
    return path.read_text(encoding='utf-8')


def save(path, text):
    if not path.exists() or text != read(path):
        path.write_text(text, encoding='utf-8', newline='\n')


def load_course():
    sections = {'reviews': [line.split('|') for line in read(HERE/'reviews.txt').splitlines()],
                'paths': learning_paths(), 'pydantic': read(ROOT/'frameworks/validated_call.py')}
    assert len(sections['reviews']) == 158 and all(len(r)==2 for r in sections['reviews'])
    for line in read(HERE/'course.txt').splitlines():
        if line.startswith('#'):
            section = sections[line[1:]] = []
        elif line:
            a,b,refs,c,d = line.split('|')
            section.append([a,b,list(map(int,refs.split(','))),c,d])
    steps = read(ROOT/'projects/assistant/steps.py')
    sections['source'] = steps
    functions = {node.name:ast.get_source_segment(steps,node) for node in ast.parse(steps).body
                 if isinstance(node, ast.FunctionDef)}
    assert [len(sections[k]) for k in FILES]==[8,18,25,18]
    for i,row in enumerate(sections['stages'],1):
        source = functions[f'stage{i:02}']
        if i==17:
            source+='\n\n'+functions['desktop']
        row.append(source)
    return sections


def sync_guides(guides, editions):
    for lang,g in enumerate(guides):
        def insert(key, html):
            page = g[key]
            if html not in page[1]:
                page[1] = page[1].replace('</h1>', '</h1>\n'+html, 1)
        g['contents'][1] = g['contents'][1].replace(' · 1.1</h1>', ' · 1.2</h1>')
        insert('read-CHANGELOG-md','<h2>1.2</h2><p>'+CHANGES[lang]+'</p>')
        guide = g['read-ROADMAP-md']
        prefix = guide[1].split('<h2>', 1)[0]
        footer = guide[1][guide[1].rindex('<h2>'):]
        rows = []
        for title, ids, goal in roadmap(ROOT/'en' if lang else ROOT):
            links = ' → '.join(
                f'<a href="#{i}">{i:03} {escape(editions[lang]["book"][i-1]["title"])}</a>'
                for i in ids)
            rows.append(f'<h2>{escape(title)}</h2>\n<p>{links}</p>\n<p>{escape(goal)}</p>\n')
        guide[1] = prefix + ''.join(rows) + footer
    return guides


def apply_docs(editions, records, course):
    for lang,edition in enumerate(editions):
        root = ROOT / ('en' if lang else '')
        en = bool(lang)
        chapters = sorted((root/'book').glob('*.md'))
        assert len(chapters)==len(course['reviews'])
        entries = {r[1]:i for i,r in enumerate(records,1)}

        def ref(num, parent='../'):
            path = quote(chapters[num-1].name)
            title = edition['book'][num-1]['title']
            return f'[{num:03} {title}]({parent}book/{path})'

        companion = root/'appendix/studio.md'
        reader = '../../visualizations/index.html' if en else '../visualizations/index.html'
        switch = '[简体中文](../../appendix/studio.md)' if en else '[English](../en/appendix/studio.md)'
        text = [switch+' · '+('[Contents](../SUMMARY.md)' if en else '[全书目录](../SUMMARY.md)'),
                '# '+('Workshop · 1.2' if en else '动手读代码 · 1.2'),
                ('[Open the local reader]' if en else '[打开本地阅读器]')+'('+reader+')', QUICK[lang], LIMITS[lang]]
        text.append('## '+('Four starting points' if en else '先做四个实验'))
        for j in [19,45,136,158]:
            i=entries[j]
            text.append(f'**{i:03}** · '+ref(j)+'　'+records[i-1][2+lang])
        for idx,key in enumerate(FILES):
            text.append('## '+NAMES[idx][lang])
            if key=='stages':
                path='../../projects/assistant/' if en else '../projects/assistant/'
                text.append(f'[steps.py]({path}steps.py) · [settings.json]({path}settings.json) · [main.py]({path}main.py)')
                text.append(('From the repository root run a stage by number. Each can run independently with its shared modules. Replace 1 with any number through 18. Step 17 also accepts --gui. The examples use fixtures. Step 18 approves one fixed candidate only in a temporary copy.' if en else '从仓库根目录运行，末尾的 1 可替换成 1 到 18。每站可单独运行，共用同一份模块。第 17 站可加 --gui。默认使用固定样本，第 18 站只批准临时副本上的指定候选。'))
                text.append('```powershell\npython projects/assistant/steps.py 1\npython projects/assistant/steps.py 17 --gui\n```')
            if key=='libs':
                path='../../frameworks/' if en else '../frameworks/'
                text.append(('The first eleven units use Pydantic v2. Follow the complete local example in ' if en else '前 11 单元精读 Pydantic v2，共用完整的本地示例 ')+f'[validated_call.py]({path}validated_call.py)')
            for i,row in enumerate(course[key],1):
                label = (f'{i:02} · ' if key=='stages' else '')+row[lang]
                text.extend(['### '+label,row[3+lang],' · '.join(ref(j) for j in row[2])])
                if key=='stages':
                    text.append('```python\n'+row[5]+'\n```')
                if key=='libs' and i==11:
                    text.append('```python\n'+course['pydantic'].rstrip()+'\n```')
        text.append('## '+('Lab directory' if en else '实验索引'))
        text.append('\n'.join(f'- **{i:03}**　{ref(row[1])} · {row[2+lang]}'+
                              ((' · Adjustable' if en else ' · 可调') if len(row)>4 else '')
                              for i,row in enumerate(records,1)))
        save(companion,'\n\n'.join(text)+'\n')

        for i,file in enumerate(chapters,1):
            md = read(file)
            tag = '## Independent review' if en else '## 独立审查'
            if tag in md:
                head, tail = md.split(tag+'\n\n',1)
                _, links = tail.split('\n\n',1)
                save(file, head+tag+'\n\n'+course['reviews'][i-1][lang]+'\n\n'+links)
                continue
            lab = entries.get(i)
            link = ('[Workshop](../appendix/studio.md)' if en else '[动手实验](../appendix/studio.md)')
            if lab:
                link += f' · {lab:03} ' + records[lab-1][2+lang]
            else:
                link += ' · '+('Open the stack and variable animation in this lesson.' if en else '在本章展开调用栈与变量动画。')
            insert = f"{tag}\n\n{course['reviews'][i-1][lang]}\n\n{link}\n\n"
            head,sep,tail = md.rpartition('\n---\n')
            save(file, head.rstrip()+'\n\n'+insert+'---\n'+tail if sep else md.rstrip()+'\n\n'+insert.rstrip()+'\n')
        changelog = root/'CHANGELOG.md'
        md = read(changelog)
        if '## 1.2' not in md:
            save(changelog, md.replace('## 1.1', '## 1.2\n\n'+CHANGES[lang]+'\n\n## 1.1', 1))
