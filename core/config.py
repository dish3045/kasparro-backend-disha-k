from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Central configuration for the application.

    All values are loaded from environment variables or .env file.
    """

    # Database
    DATABASE_URL: str

    # Security
    API_KEY: str
    API_SOURCE_URL: str = ""

    # Rate limiting
    RATE_LIMIT_PER_MIN: int = 60

    # Failure injection (used only for testing / evaluation)
    FAIL_ETL: bool = False

    class Config:
        env_file = ".env"
        env_ignore_empty = True
        extra = "ignore"


def get_settings() -> Settings:
    """
    Lazily load settings.

    This ensures:
    - Environment variables are read fresh
    - Tests can modify env safely
    - No global import-time failures
    """
    return Settings()
