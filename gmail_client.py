import os
import base64
import json
import google.auth
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly', 'https://www.googleapis.com/auth/gmail.send']

class GmailClient:
    def __init__(self):
        self.service = self.authenticate()

    def authenticate(self):
        creds = None
        if os.path.exists('credentials/credentials.json'):
            with open('credentials/credentials.json', 'r') as token:
                creds = json.load(token)
        if not creds or 'expiry' not in creds or creds['expiry'] < datetime.datetime.utcnow():
            flow = InstalledAppFlow.from_client_secrets_file('credentials/credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
            with open('credentials/credentials.json', 'w') as token:
                json.dump(creds, token)
        return build('gmail', 'v1', credentials=creds)

    def send_email(self, to, subject, message_text):
        message = self.create_message(to, subject, message_text)
        self.service.users().messages().send(userId='me', body=message).execute()

    def create_message(self, to, subject, message_text):
        message = {
            'raw': base64.urlsafe_b64encode(f'To: {to}\nSubject: {subject}\n\n{message_text}'.encode('utf-8')).decode('utf-8')
        }
        return message

    def list_messages(self):
        results = self.service.users().messages().list(userId='me').execute()
        messages = results.get('messages', [])
        return messages