import instaloader
import requests

# Set your username and target
USER = "machirimarodi"

# 1. Initialize Instaloader
L = instaloader.Instaloader()
L.context._session.cookies.set("ig_cb", "1", domain=".instagram.com")

print("--- RECOVERY COOKIE INPUT ---")
print("Please open Chrome, go to Instagram, press F12 -> Application -> Cookies.")
print("Copy and paste the values for the following keys below:\n")

# Prompt for the 3 critical session keys
sessionid = input("Paste your 'sessionid' value: ").strip()
ds_user_id = input("Paste your 'ds_user_id' value: ").strip()
csrftoken = input("Paste your 'csrftoken' value: ").strip()

# 2. Inject the cookies manually into Instaloader
L.context._session.cookies.set("sessionid", sessionid, domain=".instagram.com")
L.context._session.cookies.set("ds_user_id", ds_user_id, domain=".instagram.com")
L.context._session.cookies.set("csrftoken", csrftoken, domain=".instagram.com")

# 3. Save it to your Windows User data directory
try:
    L.context.username = USER
    L.save_session_to_file()
    print(f"\n✓ Success! Session file generated locally for '{USER}'.")
    print("You can now safely run your download_stories.py script.")
except Exception as e:
    print(f"Failed to write session file: {e}")
