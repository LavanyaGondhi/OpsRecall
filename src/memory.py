import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

# .env file lo unna HINDSIGHT_API_KEY ni load chestundi
load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BANK_ID = "opsrecall-incidents"

if not API_KEY:
    raise ValueError("HINDSIGHT_API_KEY .env file lo ledu! Check cheyandi.")

# Hindsight Cloud tho connect avvadaniki client
client = Hindsight(
    base_url="https://api.hindsight.vectorize.io",
    api_key=API_KEY,
)


def save_incident(content: str) -> dict:
    """Kotha incident report ni Hindsight memory lo save chestundi."""
    return client.retain(
        bank_id=BANK_ID,
        content=content,
    )


def search_incidents(query: str) -> list:
    """Error/query ki sambandhinchina past incidents ni Hindsight nunchi teesukostundi."""
    results = client.recall(
        bank_id=BANK_ID,
        query=query,
    )
    return results


if __name__ == "__main__":
    print("Testing Hindsight connection...")
    save_incident(
        "Incident #101: Payment API returned 504 Gateway Timeout due to DB connection pool exhaustion. "
        "Fix: Increased max pool size from 10 to 50 and restarted payment-service."
    )
    print("Saved incident!")

    matches = search_incidents("504 timeout database pool")
    print("Recalled memories:", matches)