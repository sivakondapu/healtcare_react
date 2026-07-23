from dotenv import load_dotenv
import os

load_dotenv()  # 👈 this loads .env file

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

settings = Settings()