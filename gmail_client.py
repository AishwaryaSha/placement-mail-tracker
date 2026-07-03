from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config import PLACEMENT_QUERY
import os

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
        maxResults=100
    ).execute()

    return results.get("messages", [])

if __name__ == "__main__":
    messages = fetch_messages()

    print(f"Found {len(messages)} emails.")

    for message in messages:
        print(message["id"])