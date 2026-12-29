"""Compile bilingual workshop notes and source excerpts without running user code."""
import ast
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
CHANGES = ['新增 115 个实验入口、29 个可调模拟、七种练习和双语对照。158 章补充独立审查题，并加入六条路线、原理专题、库精读及分阶段编程助手。保留旧图解与阅读进度。', 'Introduces 115 lab entries, 29 adjustable models, seven practice modes and parallel reading. Adds a review prompt to every lesson, six paths, deep dives, library readings and a staged coding assistant. Retains old walkthroughs and reading progress.']
PATHS = [
 ('零基础入门','First steps',[1,2,3,4,8,12,14,15,17,19,22,23,27,29,32,36,43,127,128,129,130]),
 ('快速读懂 Python','Read Python quickly',[3,12,19,26,29,30,33,39,44,57,64,66,73,79,113]),
 ('追踪底层原理','Runtime internals',[7,21,31,34,35,45,46,50,51,53,55,70,85,87,88,89,91,132,133]),
 ('从模型调用到 Agent','Build agents',[73,79,80,89,92,93,95,96,97,99,101,103,104,106,110,136,138,141,144,146,148]),
 ('开源项目精读','Read repositories',[5,64,65,66,67,69,70,113,115,126,130,133,134,135,150,156]),
 ('AI 软件工程','AI software engineering',[112,114,115,116,117,119,126,147,150,151,152,153,154,155,157,158])
]


def read(path):
    return path.read_text(encoding='utf-8')


def save(path, text):
    if not path.exists() or text != read(path):
        path.write_text(text, encoding='utf-8', newline='\n')


def load_course():
    sections = {'reviews': [line.split('|') for line in read(HERE/'reviews.txt').splitlines()],
                'paths': PATHS, 'pydantic': read(ROOT/'frameworks/validated_call.py')}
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


def sync_guides(guides):
    for lang,g in enumerate(guides):
        def insert(key, html):
            page = g[key]
            if html not in page[1]:
                page[1] = page[1].replace('</h1>', '</h1>\n'+html, 1)
        for key in ('contents','read-ROADMAP-md','read-visualizations','read-projects-assistant','read-appendix-toolkit-md'):
            page = g[key]
            for old,new in [(' · 1.0</h1>',' · 1.1</h1>'),('五条路线','六条路线'),('Five study paths','Six study paths'),
                            ('Five ways through','Six ways through'),('The reader never runs edited source.','The replay itself is recorded.')]:
                for pos in (0,1):
                    page[pos] = page[pos].replace(old,new)
        insert('read-CHANGELOG-md','<h2>1.1</h2><p>'+CHANGES[lang]+'</p>')
        insert('read-visualizations','<p>'+QUICK[lang]+'</p><p>'+LIMITS[lang]+'</p>')
        insert('read-projects-assistant',f'<p><a href="#assistant">{NAMES[3][lang]} →</a></p>')
        insert('read-appendix-toolkit-md',f'<p><a href="#library-guide">{NAMES[2][lang]} →</a></p>')
        insert('contents','<p><a href="#studio">Studio · 115</a> · '+' · '.join(
            f'<a href="#{page}">{name[lang]}</a>' for page,name in zip(PAGES,NAMES))+'</p>')
        insert('read-ROADMAP-md','<p><a href="#paths">'+['查看六条学习路线','Open all six paths'][lang]+'</a></p><h2>'+
               PATHS[1][lang]+'</h2><p>'+' → '.join(f'<a href="#{j}">{j:03}</a>' for j in PATHS[1][2])+'</p>')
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
                '# '+('Workshop · 1.1' if en else '动手读代码 · 1.1'),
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
        title = 'Workshop · 1.1' if en else '动手读代码 · 1.1'
        for path in [root/'SUMMARY.md',ROOT/('README.en.md' if en else 'README.md'),root/'visualizations/README.md',
                     root/'projects/assistant/README.md',root/'appendix/toolkit.md',root/'ROADMAP.md',root/'CHANGELOG.md']:
            md = read(path)
            if path.name=='CHANGELOG.md':
                if '## 1.1' not in md:
                    save(path,md.replace('## 1.0','## 1.1\n\n'+CHANGES[lang]+'\n\n## 1.0',1))
                continue
            for a,b in [('五条路线','六条路线'),('五条学习路线','六条学习路线'),('Five ways through','Six ways through'),
                        ('Five study paths','Six study paths'),(' · 1.0\n',' · 1.1\n'),('正式版 1.0','正式版 1.1'),
                        ('**Version 1.0**','**Version 1.1**'),('附 16 个交互实验','附 115 个交互实验'),
                        ('16 interactive labs','115 interactive labs'),('上方在线入口及离线阅读器提供相同教材。','在线和离线阅读器均支持中英文切换。'),
                        ('The reader never runs edited source.','Replay itself uses pre-recorded events.'),
                        ('It does not execute code or contact a model.','Edited code uses a limited local simulator. No model is contacted.')]:
                md=md.replace(a,b)
            if path.name=='ROADMAP.md':
                if PATHS[1][lang] not in md:
                    at = md.index('\n## ',md.index('\n## ')+4)
                    md = md[:at]+'\n## '+PATHS[1][lang]+'\n\n'+' → '.join(ref(i,'') for i in PATHS[1][2])+'\n\n'+(
                        'Trace one value from the call site to the final output.' if en else '找一个参数，从调用处一直追到最终输出。')+'\n'+md[at:]
            rel = ('en/' if path.parent==ROOT and en else '../'*(len(path.parent.relative_to(root).parts)))
            link = f'[{title}]({rel}appendix/studio.md)'
            if link not in md:
                if path.parent == ROOT and path.name.startswith('README'):
                    link += ' · '+('[Download v1.1](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip) · [All 115 labs](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#studio)' if en else '[下载 1.1 离线版](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip) · [直达 115 个实验](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#studio)')
                if path.parent.name=='visualizations':
                    link+='\n\n'+QUICK[lang]+'\n\n'+LIMITS[lang]
                if path.parent.name=='assistant':
                    prefix='../../../projects/assistant/' if en else ''
                    link+=' · [steps.py]('+prefix+'steps.py)\n\n```powershell\npython projects/assistant/steps.py 16\n```'
                    link=link.replace('\n\n```powershell',('\n\nFrom the repository root' if en else '\n\n在仓库根目录运行')+'\n\n```powershell')
                pos = md.index('\n',md.index('\n# ')+3)
                md=md[:pos]+'\n\n'+link+md[pos:]
            save(path,md)
