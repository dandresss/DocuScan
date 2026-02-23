from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mongo_url:str
    mongo_db_name:str = "docuscan"
    redis_url:str

settings = Settings()