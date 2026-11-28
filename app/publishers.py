from app.settings import settings

def publish_youtube(video_path, title, description):
    if not settings.publishing_enabled:
        return {'ok':False,'reason':'Publishing disabled. Configure and test OAuth first.'}
    return {'ok':False,'reason':'YouTube Data API upload adapter is not implemented yet.'}

def publish_facebook_reels(video_path, description):
    if not settings.publishing_enabled:
        return {'ok':False,'reason':'Publishing disabled. Configure Page permissions first.'}
    return {'ok':False,'reason':'Facebook Reels Graph API adapter is not implemented yet.'}
