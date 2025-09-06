from pydantic import BaseSettings


class Settings(BaseSettings):
MONGO_URI: str = "mongodb://mongodb:27017"
DB_NAME: str = "incidents_db"
OPENAI_API_KEY: str = ""
NOTIFICATION_SENDER_EMAIL: str = "noreply@example.com"


class Config:
env_file = "../.env"


settings = Settings()