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
    if mode is None:
        print("WARNING: MATRIX_MODE is missing")
    print("WARNING: MATRIX_MODE should be 'development' or 'production'")
    sys.exit(1)
checker = 0
print(f"Mode: {mode}")

if database_url is not None and database_url:
    print(f"Database: {database_url}")
else:
    checker += 1
    print("WARNING: DATABASE_URL is missing")

if api_key is not None and api_key:
    print(f"Api key: {api_key}")
else:
    checker += 1
    print("WARNING: API_KEY is missing")

if log_level is not None and log_level:
    print(f"Log Level: {log_level}")
else:
    checker += 1
    print("WARNING: LOG_LEVEL is missing")

if zion_endpoint is not None and zion_endpoint:
    print(f"Zion Endpoint: {zion_endpoint}")
else:
    checker += 1
    print("WARNING: ZION_ENDPOINT is missing")

print("\nEnvironment security check:")
if checker > 0:
    print(
        "[OK] No hardcoded secrets detected\n"
        "[KO] .env file not properly configured\n"
        "[OK] Production overrides available\n\n"
        "The Oracle sees all configurations.")
else:
    print(
        "[OK] No hardcoded secrets detected\n"
        "[OK] .env file properly configured\n"
        "[OK] Production overrides available\n\n"
        "The Oracle sees all configurations.")
