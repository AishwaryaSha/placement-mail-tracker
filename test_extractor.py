from gmail_client import (
    authenticate,
    fetch_messages,
    get_email_details
)

from extractor import extract_information
from normalizer import normalize_json

service = authenticate()

messages = fetch_messages()

email = get_email_details(
    service,
    messages[0]["id"]
)

print("=" * 100)
print(email["subject"])
print("=" * 100)

print(f"Email Length : {len(email['body'])}")
print(f"Has Attachment : {email['has_attachment']}")
print(f"Attachment Types : {email['attachment_types']}")
print()

result = extract_information(
    email["subject"],
    email["body"]
)

normalized = normalize_json(result)

print("\nRaw Output\n")
print(result)

print("\nNormalized Output\n")
print(normalized)