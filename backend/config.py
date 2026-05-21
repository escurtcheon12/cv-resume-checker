import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    HF_TOKEN: str = os.getenv("HF_TOKEN", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "meta-llama/Meta-Llama-3.1-8B-Instruct")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    @classmethod
    def validate(cls):
        """Pastikan semua key wajib tersedia"""
        required = ["HF_TOKEN", "MODEL_NAME"]
        missing = [key for key in required if not getattr(cls, key)]
        if missing:
            raise ValueError(f"Missing env variables: {', '.join(missing)}")
