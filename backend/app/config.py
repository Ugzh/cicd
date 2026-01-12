from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
from typing import List, Any, Union

class Settings(BaseSettings):
    DATABASE_URL: str
    CORS_ORIGINS: Any

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Any) -> List[str]:
        # ... (votre code de validation précédent) ...
        if isinstance(v, str):
            return [i.strip() for i in v.split(",") if i.strip()]
        return v

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

# ATTENTION : Cette ligne doit être collée au bord gauche (pas d'espaces avant)
settings = Settings()

print(f"DEBUG: DATABASE_URL chargée -> '{settings.DATABASE_URL}'")
