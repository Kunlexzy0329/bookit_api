from pydantic_settings import BaseSettings
from pydantic import AnyUrl



class Settings(BaseSettings):
    PROJECT_NAME: str = 'BookIt API'
    DATABASE_URL: AnyUrl
    JWT_SECRET: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    BCRYPT_ROUNDS: int = 12
    LOG_LEVEL: str = 'INFO'
    class Config:
        env_file = '.env'
        
settings = Settings()
