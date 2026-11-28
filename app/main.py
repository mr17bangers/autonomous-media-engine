from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pathlib import Path
from app.db import init_db, rows, execute
from app.agents import discover, draft_script, list_stories
from app.settings import settings

app = FastAPI(title=settings.app_name, version='0.1.0')

@app.on_event('startup')
def startup(): init_db()

@app.get('/', response_class=HTMLResponse)
def dashboard(): return Path('app/static/index.html').read_text()

@app.get('/static/{name}')
def static_file(name: str):
    from fastapi.responses import FileResponse
    target = Path('app/static') / name
    if not target.exists() or target.parent.resolve() != Path('app/static').resolve(): raise HTTPException(404)
    return FileResponse(target)

@app.get('/api/health')
def health(): return {'ok':True,'service':settings.app_name,'publishing_enabled':settings.publishing_enabled}

@app.get('/api/overview')
def overview():
    count = lambda status=None: rows('SELECT COUNT(*) n FROM stories' + (' WHERE status=?' if status else ''), (status,) if status else ())[0]['n']
    return {'stories':count(),'drafts':count('draft'),'approved':count('approved'),'publishing_enabled':settings.publishing_enabled,'approval_required':settings.require_approval}

@app.get('/api/stories')
def stories(): return list_stories()

@app.post('/api/discover')
def run_discovery():
    result = discover()
    execute('INSERT INTO jobs(kind,status,detail) VALUES(?,?,?)',('discovery','completed',str(result)))
    return result

@app.post('/api/stories/{story_id}/draft')
def create_draft(story_id: int):
    found = rows('SELECT * FROM stories WHERE id=?',(story_id,))
    if not found: raise HTTPException(404,'Story not found')
    return {'id':story_id,'script':draft_script(found[0]),'status':'draft'}

@app.post('/api/stories/{story_id}/approve')
def approve_story(story_id: int):
    if not rows('SELECT id FROM stories WHERE id=?',(story_id,)): raise HTTPException(404,'Story not found')
    execute("UPDATE stories SET status='approved' WHERE id=?",(story_id,))
    return {'id':story_id,'status':'approved','note':'Approved for production stage; no platform upload occurred.'}
