import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from oauthlib.oauth2.rfc6749.errors import AccessDeniedError

class GmailService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._create_service()
        return cls._instance

    def _create_service(self):
        SCOPES = [
            'https://www.googleapis.com/auth/gmail.send',
            'https://www.googleapis.com/auth/gmail.readonly',
            'https://www.googleapis.com/auth/gmail.compose',
            'https://www.googleapis.com/auth/gmail.modify',
            'https://www.googleapis.com/auth/gmail.labels'
        ]
        creds = None
        # Определение пути к папке MAIN
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        main_dir = os.path.join(base_dir, 'MAIN')
        token_path = os.path.join(main_dir, 'token.json')
        credentials_path = os.path.join(main_dir, 'credentials.json')

        if os.path.exists(token_path):
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                try:
                    flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
                    creds = flow.run_local_server(port=0)
                except (FileNotFoundError, ValueError, AccessDeniedError):
                    creds = None  # if access denied
                if creds:  # save credentials only if they are not None
                    with open(token_path, 'w') as token:
                        token.write(creds.to_json())
        if creds:
            self.service = build('gmail', 'v1', credentials=creds)
        else:
            self.service = None  # set service to None if creds are None

    def __getattr__(self, attr):
        if self.service is None:
            return None
        return getattr(self.service, attr)