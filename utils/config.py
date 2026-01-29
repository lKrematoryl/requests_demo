from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    admin_login: Optional[str] = Field(default=None, alias="ADMIN_LOGIN")
    admin_password: Optional[str] = Field(default=None, alias="ADMIN_PASSWORD")

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

config = Settings()
