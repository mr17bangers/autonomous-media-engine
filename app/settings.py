from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
    app_name: str = 'Autonomous Media Engine'
    app_env: str = 'development'
    database_path: str = 'data/engine.db'
    publishing_enabled: bool = False
    require_approval: bool = True
    max_stories_per_run: int = 20
    openai_api_key: str = ''

settings = Settings()
