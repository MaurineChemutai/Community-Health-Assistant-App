import os
from openai import OpenAI

# Initialize the client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_openai_for_diagnosis(symptoms_text):
    """
    Returns a dict: { 'conditions': ['cond1','cond2','cond3'], 'prescription': 'text' }
    Uses OpenAI's Chat Completions API.
    """
    prompt = (
        f"A patient reports the following symptoms: {symptoms_text}\n"
        "List the top 3 possible conditions (comma separated) and a short general prescription/next steps."
    )
    try:
        resp = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a medical assistant providing general advice."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.2
        )

        text = resp.choices[0].message.content.strip()

        # Simple parser (improve later for production)
        parts = text.split("\n")
        conditions = parts[0] if parts else ""
        prescription = " ".join(parts[1:]) if len(parts) > 1 else ""

        return {
            "conditions": [c.strip() for c in conditions.replace("Top 3:", "").split(",")][:3],
            "prescription": prescription
        }

    except Exception as e:
        # Fallback for demo
        return {
            "conditions": ["Common cold", "Flu", "Allergic reaction"],
            "prescription": "Rest, hydrate, paracetamol. Seek in-person care if severe."
        }
