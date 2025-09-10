# Shared utility tools for the system
import os
import logging
from pathlib import Path
from dotenv import load_dotenv
import openai


def load_env():
    """Load environment variables from .env file"""
    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(dotenv_path=env_path)


def setup_logging():
    """Set up the logging system and save logs to file"""
    logs_dir = Path(__file__).parent.parent / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    log_file = logs_dir / "system.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    logger = logging.getLogger("MultiAgentSystem")
    logger.info("Logging system initialized successfully")
    return logger


def ensure_dirs():
    """Create required system directories if they do not exist"""
    base = Path(__file__).parent.parent
    dirs = [
        base / "outputs" / "reports",
        base / "logs"
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    print("Directories verified and created successfully")


def get_openai_client():
    """Create an OpenAI-compatible client pointing to local Ollama"""
    return openai.OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",
    )
