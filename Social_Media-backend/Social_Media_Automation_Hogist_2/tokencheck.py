import os, requests, cloudinary, cloudinary.uploader, pymongo
from dotenv import load_dotenv
from cloudinary import api

load_dotenv()

print("\n🔍 Checking environment credentials...\n")

def check_instagram():
    token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    biz_id = os.getenv("INSTAGRAM_BUSINESS_ACCOUNT_ID")
    if not token or not biz_id:
        return "❌ Missing token or business ID"

    url = f"https://graph.facebook.com/v19.0/{biz_id}"
    r = requests.get(url, params={"access_token": token, "fields": "username,name"})
    if r.ok:
        data = r.json()
        return f"✅ Instagram OK — Connected as @{data.get('username', 'unknown')}"
    else:
        return f"❌ Instagram failed — {r.json().get('error', {}).get('message', 'Unknown error')}"

def check_facebook():
    token = os.getenv("FACEBOOK_PAGE_ACCESS_TOKEN")
    page_id = os.getenv("FACEBOOK_PAGE_ID")
    if not token or not page_id:
        return "❌ Missing page token or ID"

    url = f"https://graph.facebook.com/v19.0/{page_id}"
    r = requests.get(url, params={"access_token": token, "fields": "name,id"})
    if r.ok:
        name = r.json().get("name")
        return f"✅ Facebook OK — Page: {name}"
    else:
        return f"❌ Facebook failed — {r.json().get('error', {}).get('message', 'Unknown error')}"

def check_cloudinary():
    try:
        cloudinary.config(
            cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
            api_key=os.getenv("CLOUDINARY_API_KEY"),
            api_secret=os.getenv("CLOUDINARY_API_SECRET"),
            secure=True
        )
        # Try listing resources (limit=1)
        res = cloudinary.api.resources(max_results=1)
        return "✅ Cloudinary OK — API reachable"
    except Exception as e:
        return f"❌ Cloudinary failed — {e}"

def check_mongodb():
    mongo_url = os.getenv("MONGODB_URL")
    if not mongo_url:
        return "❌ Missing MongoDB URL"
    try:
        client = pymongo.MongoClient(mongo_url, serverSelectionTimeoutMS=2000)
        client.server_info()
        return "✅ MongoDB OK — Connected successfully"
    except Exception as e:
        return f"❌ MongoDB failed — {e}"

def check_brevo():
    api_key = os.getenv("BREVO_API_KEY")
    if not api_key:
        return "❌ Missing Brevo API key"
    try:
        r = requests.get(
            "https://api.brevo.com/v3/account",
            headers={"api-key": api_key}
        )
        if r.ok:
            org = r.json().get("companyName", "Unknown")
            return f"✅ Brevo OK — Account: {org}"
        else:
            return f"❌ Brevo failed — {r.json().get('message', 'Invalid API key')}"
    except Exception as e:
        return f"❌ Brevo failed — {e}"

# Run all checks
results = {
    "Instagram": check_instagram(),
    "Facebook": check_facebook(),
    "Cloudinary": check_cloudinary(),
    "MongoDB": check_mongodb(),
    "Brevo": check_brevo(),
}

print("🔎 Environment Validation Results:\n")
for k, v in results.items():
    print(f"{k}: {v}")

print("\n✅ Check completed.\n")