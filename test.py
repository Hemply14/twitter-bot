import tweepy
import os
from dotenv import load_dotenv

# Load .env file explicitly
dotenv_path = r"D:\MY STUFF\Programs\python\twitter-bot\.env"
load_dotenv(dotenv_path=dotenv_path)

# Environment variable names
KEY_NAMES = ["API_KEY", "API_SECRET", "ACCESS_TOKEN", "ACCESS_SECRET", "BEARER_TOKEN"]

# Load and clean keys
keys = {}
missing_keys = []
for name in KEY_NAMES:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        missing_keys.append(name)
    else:
        keys[name] = value.strip()

# Report missing keys
if missing_keys:
    print("❌ Missing or empty environment variables:")
    for k in missing_keys:
        print(f"  - {k}")
    print("\nPlease check your .env file and restart the script.")
    exit(1)

# Print keys (safe preview, hide most characters for security)
print("🔑 Keys loaded successfully:")
for k, v in keys.items():
    print(f"{k}: {v[:4]}{'*'*(len(v)-8)}{v[-4:]}")

# Test authentication
try:
    client = tweepy.Client(
        bearer_token=keys["BEARER_TOKEN"],
        consumer_key=keys["API_KEY"],
        consumer_secret=keys["API_SECRET"],
        access_token=keys["ACCESS_TOKEN"],
        access_token_secret=keys["ACCESS_SECRET"]
    )

    user = client.get_me()
    print(f"\n✅ Success! Connected as @{user.data.username}")
    print("Your API keys are working correctly!")

except Exception as e:
    print(f"\n❌ Error: {e}")
    print("Please double-check your keys and ensure your app has the right permissions.")
