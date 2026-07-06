from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "Project Falcon"
    app_version: str = "0.1.0"

    debug: bool = False

    database_host: str
    database_port: int = 5432
    database_name: str

    database_user: str
    database_password: str


settings = Settings()