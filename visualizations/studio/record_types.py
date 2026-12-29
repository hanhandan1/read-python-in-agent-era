"""Refresh frame types only for reviewed examples matching the bundled chapter text."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys

from build import HTML, ROOT, pack, read


def run_checked(path, source, expected, frames):
    if read(path).rstrip('\n') != source:
        raise ValueError(f'Unreviewed change: {path}')
    filename = str(path)
    records = []
    output = io.StringIO()

    def trace(frame, event, arg):
        if frame.f_code.co_filename != filename:
            return None
        final = event == 'return' and frame.f_code.co_name == '<module>'
        if event == 'line' or final:
            pos = len(records)
            row = 0 if final else frame.f_lineno
            if pos >= len(frames) or frames[pos][0] != row:
                raise ValueError(f'Unexpected event in {path}, frame {pos}, line {row}')
            scope = frame.f_locals
            keys = frames[pos][2]
            records.append({key:type(scope[key]).__name__ for key in keys if key in scope})
        return trace

    with contextlib.redirect_stdout(output):
        try:
            sys.settrace(trace)
            runpy.run_path(filename, run_name='__main__')
        finally:
            sys.settrace(None)
    if output.getvalue().rstrip('\n') != expected or len(records) != len(frames):
        raise ValueError(f'Execution differs in {path}')
    return records


def main():
    html = read(HTML)
    total = 0
    for lang in ('zh', 'en'):
        prefix = f'const {lang}='
        line = next(s for s in html.splitlines() if s.startswith(prefix))
        edition = json.loads(line[len(prefix):])
        for lesson in edition['book']:
            for key,folder in [('s','examples'),('v','exercises')]:
                path = ROOT / ('en' if lang=='en' else '') / folder / ('%03d.py' % lesson['n'])
                frames = lesson[key+'tr']
                types = run_checked(path, lesson[key], lesson[key+'out'], frames)
                for frame,snapshot in zip(frames,types,strict=True):
                    frame[5:] = [snapshot]
                    total+=len(snapshot)
        html = html.replace(line, prefix+pack(edition), 1)
    HTML.write_text(html,encoding='utf-8',newline='\n')
    print(f'{total} validated type observations')


if __name__ == '__main__':
    main()
