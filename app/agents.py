import json
from pathlib import Path
import feedparser
from app.db import execute, rows
from app.settings import settings

def discover():
    path = Path('config/feeds.json')
    feeds = json.loads(path.read_text()) if path.exists() else []
    checked = added = 0
    for feed in feeds:
        parsed = feedparser.parse(feed['url'])
        for item in parsed.entries[:settings.max_stories_per_run]:
            title, url = item.get('title','').strip(), item.get('link','').strip()
            if not title or not url: continue
            checked += 1
            try:
                execute('INSERT INTO stories(title,url,summary,source,score) VALUES(?,?,?,?,?)',(title,url,item.get('summary','')[:2500],feed['name'],min(100,40+len(title))))
                added += 1
            except Exception:
                pass
    return {'feeds':len(feeds),'checked':checked,'added':added}

def draft_script(story):
    summary = story.get('summary') or 'Periksa sumber asli untuk melengkapi konteks.'
    script = 'HOOK: ' + story['title'] + '\n\nFAKTA AWAL: ' + summary + '\n\nKONTEKS: Bandingkan informasi ini dengan sumber primer dan laporan independen sebelum publikasi.\n\nPENUTUP: Periksa sumber yang kami cantumkan dan ikuti perkembangan berikutnya.'
    execute("UPDATE stories SET script=?,status='draft' WHERE id=?",(script,story['id']))
    return script

def list_stories(limit=50):
    return rows('SELECT * FROM stories ORDER BY score DESC,created_at DESC LIMIT ?',(limit,))
