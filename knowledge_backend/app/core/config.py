from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    NEO4J_URI: str
    NEO4J_USERNAME: str
    NEO4J_PASSWORD: str
    neo4j_database: str
    aura_instanceid: str
    aura_instancename: str
    
    class Config:
        env_file = ".env"

settings = Settings()