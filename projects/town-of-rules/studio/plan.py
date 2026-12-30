"""Shared shot vocabulary, validation and frame ranges. Standard library only."""
import json, sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[2] / 'dau-tren-may-skills/.agents/skills'
for folder in ('action-library', 'dtm-camera-grammar'):
    sys.path.insert(0, str(SKILLS / folder / 'scripts'))
from motion_v2 import GAITS, KEYS, play
from camera_presets import SHOTS, shot, orbit

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8-sig'))

faces = read(HERE / 'reactions.json')
choices = dict(action=['idle', *GAITS, *KEYS], face=list(range(len(faces))),
               camera=['wide','medium','push','overhead','orbit',*SHOTS],
               bg=['market','night','room','studio'], actor=['Noah','Red'],
               npc=['none','idle','walk','panic','wave','startle'],
               prop=['none','candy','ledger'], fx=['none','pop','paper','scan'])

def timeline(rows, fps):
    if not isinstance(rows,list) or not rows:
        raise ValueError('Cần ít nhất một cảnh')
    start = 1
    for i,row in enumerate(rows,1):
        for key,allowed in choices.items():
            if row.get(key) not in allowed or type(row[key])!=type(allowed[0]):
                raise ValueError(f'Cảnh {i} · {key} phải thuộc {allowed}')
        if not all(isinstance(row.get(k),str) for k in ('name','line')):
            raise ValueError(f'Cảnh {i} thiếu name hoặc line')
        seconds=row.get('seconds')
        if type(seconds) not in (float,int) or not math.isfinite(seconds) or seconds*fps<2:
            raise ValueError(f'Cảnh {i} cần ít nhất hai hình')
        count=round(seconds*fps)
        yield start,count,row
        start+=count
