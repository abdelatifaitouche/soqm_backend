from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DEBUG: bool

    DATABASE_URL: str

    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432

    SUPER_USER_NAME: str
    SUPER_USER_LAST: str
    SUPER_USER_PWD: str
    SUPER_USER_EMAIL: str

    JWT_SECRET_KEY: str
    JWT_ALGO: str
    ACCESS_TOKEN_TIME: int  # hours
    REFRESH_TOKEN_TIME: int  # days

    MS_APP_ID: str
    MS_TENANT_ID: str
    MS_SECRET_KEY: str
    SOQM_SHAREPOINT_ID: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
