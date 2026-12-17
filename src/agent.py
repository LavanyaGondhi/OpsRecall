import os
from dotenv import load_dotenv
from groq import Groq
from memory import search_incidents

# .env nunchi GROQ_API_KEY load chestundi
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY .env file lo ledu! Check cheyandi.")

groq_client = Groq(api_key=GROQ_API_KEY)


def diagnose_incident(user_query: str) -> str:
    """Hindsight nunchi past incidents teesukoni, Groq tho solution generate chestundi."""
    # Step 1: Memory nunchi related past incidents search cheyadam
    past_memories = search_incidents(user_query)

    # Step 2: Groq ki context tho prompt pampadam
    prompt = f"""You are OpsRecall, an expert Incident Response AI Assistant.
A new production incident was reported: "{user_query}"

Here are relevant past incidents recalled from memory:
{past_memories}

Based on the past incidents, provide:
1. Likely Root Cause
2. Step-by-Step Fix
3. Quick Verification Command/Check
Keep it concise, clear, and actionable."""

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    test_query = "Payment API is throwing 504 Gateway Timeout again"
    print("Analyzing incident with OpsRecall (Hindsight + Groq)...\n")
    answer = diagnose_incident(test_query)
    print(answer)