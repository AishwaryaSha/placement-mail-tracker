import os
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from config import PLACEMENT_QUERY

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

TOKEN_PATH = "credentials/token.json"
CREDENTIALS_PATH = "credentials/credentials.json"


def authenticate():
    creds = None

    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(
            TOKEN_PATH,
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_PATH,
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def fetch_messages():
    service = authenticate()

    results = service.users().messages().list(
        userId="me",
        q=PLACEMENT_QUERY,
        maxResults=200
    ).execute()

    return results.get("messages", [])


def get_email_details(service, message_id):

    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    payload = message["payload"]

    details = {
        "id": message["id"],
        "thread_id": message["threadId"],
        "gmail_link": f"https://mail.google.com/mail/u/0/#inbox/{message['id']}",
        "subject": "",
        "from": "",
        "date": "",
        "body": "",
        "has_attachment": False,
        "attachment_count": 0,
        "attachment_types": []
    }

    headers = payload.get("headers", [])

    for header in headers:

        name = header["name"]

        if name == "Subject":
            details["subject"] = header["value"]

        elif name == "From":
            details["from"] = header["value"]

        elif name == "Date":
            details["date"] = header["value"]

    def extract_text(part):

        data = part.get("body", {}).get("data")

        if data:

            try:
                return base64.urlsafe_b64decode(
                    data
                ).decode("utf-8", errors="ignore")

            except Exception:
                return ""

        return ""

    def walk_parts(parts):

        body = ""

        for part in parts:

            filename = part.get("filename", "")
            mime = part.get("mimeType", "")

            if filename:

                details["has_attachment"] = True
                details["attachment_count"] += 1

                if mime == "application/pdf":
                    details["attachment_types"].append("pdf")

                elif mime.startswith("image/"):
                    details["attachment_types"].append("image")

                else:
                    details["attachment_types"].append("other")

            if mime == "text/plain":

                body += extract_text(part)

            if "parts" in part:

                body += walk_parts(part["parts"])

        return body

    if "parts" in payload:

        details["body"] = walk_parts(payload["parts"])

    else:

        details["body"] = extract_text(payload)

    details["attachment_types"] = list(
        set(details["attachment_types"])
    )

    return details


if __name__ == "__main__":

    service = authenticate()

    messages = fetch_messages()

    print(f"\nFound {len(messages)} emails\n")

    for msg in messages[:3]:

        email = get_email_details(service, msg["id"])

        print("=" * 80)

        print("Subject :", email["subject"])
        print("From :", email["from"])
        print("Date :", email["date"])
        print("Thread :", email["thread_id"])

        print("Has Attachment :", email["has_attachment"])
        print("Attachment Count :", email["attachment_count"])
        print("Attachment Types :", email["attachment_types"])

        print("Gmail Link :", email["gmail_link"])

        print("\nBody Preview\n")

        print(email["body"][:600])

        print()