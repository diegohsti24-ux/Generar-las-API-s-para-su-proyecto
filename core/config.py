# pip install py
#pip istall Listing
#pip install pydantic_setting
#python app/
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Config(BaseSettings):
    firebase_api_key: str = Field(default="", env="FIREBASE_API_KEY")
    firebase_auth_domain: str = Field(default="", env="FIREBASE_AUTH_DOMAIN")
    firebase_project_id: str = Field(default="", env="FIREBASE_PROJECT_ID")
    firebase_storage_bucket: str = Field(default="", env="FIREBASE_STORAGE_BUCKET")
    firebase_messaging_sender_id: str = Field(default="", env="FIREBASE_MESSAGING_SENDER_ID")
    firebase_app_id: str = Field(default="", env="FIREBASE_APP_ID")
    firebase_measurement_id: str = Field(default="", env="FIREBASE_MEASUREMENT_ID")

    # Configuración de red
    allowed_origins: list[str] = Field(default=["http://localhost:3000"], env="ALLOWED_ORIGINS")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
config= Config()