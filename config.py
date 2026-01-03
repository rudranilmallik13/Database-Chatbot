from azure.core.credentials import AzureKeyCredential
import os

# Do NOT hardcode secrets. Read from environment variables.
AZURE_OPENAI_KEY = os.environ.get("AZURE_OPENAI_KEY", "")
AZURE_OPENAI_ENDPOINT = os.environ.get("AZURE_OPENAI_ENDPOINT", "https://your-endpoint.cognitiveservices.azure.com/")
AZURE_OPENAI_DEPLOYMENT = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4")
AZURE_OPENAI_VERSION = os.environ.get("AZURE_OPENAI_VERSION", "2024-12-01-preview")

DB_PATH = os.environ.get("DB_PATH", "example.db")  # Use full connection string if Azure SQL
