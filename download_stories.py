import instaloader

# 1. Initialize Instaloader
L = instaloader.Instaloader()

USER = "USER"  # Your Instagram username
TARGET_PROFILE = "TARGET_PROFILE"

try:
    print(f"Loading saved session file for {USER}...")
    # This loads the file you just created with create_session.py
    L.load_session_from_file(USER)
    print("Session loaded successfully.")

    # 2. Fetch the target private profile
    print(f"Accessing private profile: '{TARGET_PROFILE}'...")
    profile = instaloader.Profile.from_username(L.context, TARGET_PROFILE)
    
    # 3. Download active stories
    print("Checking for active stories...")
    stories = L.get_stories(userids=[profile.userid])
    downloaded_any = False
    
    for story in stories:
        for item in story.get_items():
            print("Downloading active story element...")
            L.download_storyitem(item, target=f"{TARGET_PROFILE}_stories")
            downloaded_any = True
            
    if not downloaded_any:
        print(f"No active stories posted by {TARGET_PROFILE} in the last 24 hours.")
    else:
        print(f"Done! Files saved inside the folder: '{TARGET_PROFILE}_stories'")
        
except instaloader.exceptions.PrivateProfileNotFollowedException:
    print(f"Access Denied: Your account '{USER}' does not follow '{TARGET_PROFILE}'.")
except Exception as e:
    print(f"An error occurred: {e}")
