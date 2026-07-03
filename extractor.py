import json
import re
import ollama

from cleaner import clean_email

MODEL = "qwen3:4b"

SYSTEM_PROMPT = """
You are an information extraction system.

Your ONLY task is to extract structured information from placement or hackathon emails.

Return ONLY valid JSON.

Schema:

{
    "company": "",
    "category": "placement",
    "title": "",
    "role": "",
    "deadline": null,
    "oa_date": null,
    "interview_date": null,
    "ctc": null,
    "location": null,
    "cgpa_cutoff": null,
    "eligible_branches": [],
    "registration_link": null,
    "summary": ""
}

Rules:

1. category must be either:
   - placement
   - hackathon

2. If information is missing, return null.

3. eligible_branches must always be a list.

4. company should ONLY contain the company name.

5. title should be the official title/program name.

6. summary should be 2-3 concise sentences.

7. Never invent information.

8. Never explain your reasoning.

9. Return ONLY valid JSON.
"""


def extract_information(subject, body):

    body = clean_email(body)

    prompt = f"""
Subject:
{subject}

Body:
{body}
"""

    response = ollama.chat(
        model=MODEL,
        think=False,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response["message"]["content"].strip()

    # Remove markdown code fences
    text = text.replace("```json", "")
    text = text.replace("```", "").strip()

    # Extract JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        raise ValueError("Model did not return valid JSON.")

    return json.loads(match.group())