import cloudinary
from cloudinary import api

cloudinary.config(
    cloud_name="datwmpays",
    api_key="668117995951157",
    api_secret="w0I44WYkdiRsmzHijZuwQqX4b90",
    secure=True
)

try:
    res = api.resources(max_results=1)
    print("✅ Cloudinary connected! Found resources:", len(res.get("resources", [])))
except Exception as e:
    print("❌ Cloudinary error:", e)