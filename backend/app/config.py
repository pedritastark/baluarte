from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://baluarte:baluarte@localhost:5432/baluarte"
    redis_url: str = "redis://localhost:6379/0"
    anthropic_api_key: str = ""
    s3_bucket: str = ""
    s3_endpoint_url: str = ""
    secret_key: str = "change-me-in-production"
    debug: bool = False

    model_config = {"env_prefix": "BALUARTE_"}


settings = Settings()
