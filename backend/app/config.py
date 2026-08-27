import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Genie-Powered Campus Intelligence"
    API_V1_STR: str = "/api/v1"
    
    # Databricks Config
    DATABRICKS_HOST: str = os.getenv("DATABRICKS_HOST", "https://community.cloud.databricks.com")
    DATABRICKS_TOKEN: str = os.getenv("DATABRICKS_TOKEN", "mock_token")
    DATABRICKS_SQL_HTTP_PATH: str = os.getenv("DATABRICKS_SQL_HTTP_PATH", "/sql/1.0/warehouses/default")
    DATABRICKS_GENIE_SPACE_ID: str = os.getenv("DATABRICKS_GENIE_SPACE_ID", "genie_campus_intel")

    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "bmsce_super_secret_key_2026")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    class Config:
        case_sensitive = True


settings = Settings()
