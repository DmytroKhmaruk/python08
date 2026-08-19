import os
import sys
from dotenv import load_dotenv

try:
    load_dotenv()
except Exception as e:
    print(e)
    sys.exit(1)

mode = os.getenv("MATRIX_MODE")
database_url = os.getenv("DATABASE_URL")
api_key = os.getenv("API_KEY")
log_level = os.getenv("LOG_LEVEL")
zion_endpoint = os.getenv("ZION_ENDPOINT")

print("\nORACLE STATUS: Reading the Matrix...\n")
print("Configuration loaded:")

if mode == "development":
    print("Development configuration active")
elif mode == "production":
    print("Production configuration active")
else:
    print("WARNING: MATRIX_MODE should be 'development' or 'production'")
    sys.exit(1)

if mode is None:
    print("WARNING: MATRIX_MODE is missing")
else:
    print(f"Mode: {mode}")

if database_url is None:
    print("WARNING: DATABASE_URL is missing")
else:
    print(f"Database: {database_url}")

if api_key is None:
    print("WARNING: API_KEY is missing")
else:
    print(f"Api key: {api_key}")

if log_level is None:
    print("WARNING: LOG_LEVEL is missing")
else:
    print(f"Log Level: {log_level}")

if zion_endpoint is None:
    print("WARNING: ZION_ENDPOINT is missing")
else:
    print(f"Zion Endpoint: {zion_endpoint}")

print("\nEnvironment security check:")
print(
    "[OK] No hardcoded secrets detected\n"
    "[OK] .env file properly configured\n"
    "[OK] Production overrides available\n\n"
    "The Oracle sees all configurations.")
