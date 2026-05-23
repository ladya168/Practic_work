from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    API_KEY: str
    DB_SQLITE_NAME: str


    @property
    def db_url_postgres(self):
        return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def db_url_sqlite(self):
        return f"sqlite+aiosqlite:///{self.DB_SQLITE_NAME}.db"

    @property
    def api_key(self):
        return f"{self.API_KEY}"

    model_config = SettingsConfigDict(env_file=".env")
settings = Settings()