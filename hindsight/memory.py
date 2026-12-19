import os
from pathlib import Path
from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load the .env file located in this folder
load_dotenv(Path(__file__).with_name(".env"))

# Hindsight configuration
BANK_ID = "strategic-intelligence"

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)


def store_memory(content):
    """Store competitor events and strategic decisions."""
    return client.retain(
        bank_id=BANK_ID,
        content=content
    )


def retrieve_memory(query):
    """Retrieve relevant historical memories."""
    result = client.recall(
        bank_id=BANK_ID,
        query=query
    )
    return [memory.text for memory in result.results]


def reflect_memory(query):
    """Generate insights using stored memories."""
    result = client.reflect(
        bank_id=BANK_ID,
        query=query
    )
    return result.text
