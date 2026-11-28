# Autonomous Media Engine

Self-hosted control center for researching stories and preparing vertical short-form videos for YouTube Shorts and Facebook Reels.

## MVP included
- FastAPI dashboard and JSON API
- RSS discovery and URL deduplication
- Story scoring and source references
- Script drafts and human approval gate
- SQLite persistence
- Docker deployment for VPS

This is an MVP foundation. It does not claim live AI fact-checking, generated voice/video, or platform uploads yet. Publisher adapters explicitly report that OAuth/upload integration remains to be completed. Publishing is disabled by default.

## Run with Docker

    cp .env.example .env
    docker compose up -d --build

Open http://YOUR_SERVER_IP:8000. Protect it behind HTTPS and authentication before exposing it publicly.

## Run locally (Python 3.11+)

    pip install -r requirements.txt
    uvicorn app.main:app --reload

## Workflow
1. Discover stories from config/feeds.json.
2. Review source links and summaries.
3. Generate a draft script.
4. Approve it for the next production stage.
5. Connect and test official media-generation and publishing providers.

Never commit API keys or OAuth tokens. See .env.example. YouTube and Facebook publishing require platform-specific OAuth, permissions, and tested adapters. Human review is required by default.