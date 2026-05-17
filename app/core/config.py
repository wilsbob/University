from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    APP_NAME: str = "Restaurante API"
    APP_VERSION: str = "1.0.0"
    FIREBASE_CREDENTIAL_PATH: str = "serviceAccountKey.json"
    JWT_SECRET_KEY: str = Field(
        default="CHANGE_ME_set_JWT_SECRET_KEY_in_dotenv_for_production_min_32_chars",
    )
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 120

    model_config = SettingsConfigDict(
        env_file=str(_PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
    )

    @field_validator("FIREBASE_CREDENTIAL_PATH", mode="after")
    @classmethod
    def resolve_firebase_credential_path(cls, v: str) -> str:
        p = Path(v)
        if not p.is_absolute():
            p = (_PROJECT_ROOT / p).resolve()
        else:
            p = p.resolve()
        return str(p)


settings = Settings()
