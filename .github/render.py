"""Build a Pages artifact. No task data is committed or printed."""
import datetime
import json
import os
from pathlib import Path
import re
import shutil
import time
import urllib.request

def read(url):
    with urllib.request.urlopen(url, timeout=25) as response:
        return json.loads(response.read(16384))

def project(payload):
    rows = payload['tasks']
    if not isinstance(rows, list) or len(rows)>3:
        raise ValueError('Unexpected task count')
    public = []
    for row in rows:
        title, due = row['title'], row['due']
        if not isinstance(title,str) or not 1 <= len(title) <= 60:
            raise ValueError('Invalid title')
        if re.search(r'https?:|www\.|@|[\x00-\x1f]',title,re.I):
            continue
        if not isinstance(due,str) or (due and datetime.date.fromisoformat(due).isoformat()!=due):
            raise ValueError('Invalid date')
        public.append({'title':title,'due':due})
    return public

def main():
    feed = os.environ['TV_FEED']
    if not re.fullmatch(r'https://script\.google\.com/macros/s/[\w-]+/exec',feed):
        raise ValueError('Expected Apps Script web app')
    data=json.loads(Path('dashboard.json').read_text())
    now=int(time.time())
    try:
        data['tasks']=project(read(feed))
    except Exception:
        print('::warning::Tasks unavailable. Removing stale items.')
        data['tasks']=[]
    data['checked']=now
    if os.environ['GITHUB_EVENT_NAME']=='schedule':
        try:
            old=read('https://sakettamrakar.github.io/dusk-clock/dashboard.json?t='+str(now))
            if old.get('tasks')==data['tasks'] and now-old['checked']<3600:
                return
        except Exception:
            pass
    dest=Path('site')
    dest.mkdir(exist_ok=True)
    shutil.copy('index.html',dest)
    (dest/'dashboard.json').write_text(json.dumps(data,ensure_ascii=False))
    with open(os.environ['GITHUB_OUTPUT'],'a') as out:
        print('changed=yes',file=out)

if __name__=='__main__':
    main()
