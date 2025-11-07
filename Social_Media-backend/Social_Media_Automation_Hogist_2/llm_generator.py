import os
import re
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ✅ Constant Hogist Footer
HOGIST_FOOTER = """
<div style="background-color:#000000; color:#ffffff; text-align:center; padding:30px 10px; font-family:Arial, sans-serif; font-size:13px;">
  <p style="font-size:16px; margin:0 0 15px 0;">Follow Us</p>
  <a href="https://www.facebook.com/hogisttechnologies/" target="_blank" style="margin:0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/733/733547.png" alt="Facebook" width="28" height="28" style="vertical-align:middle;">
  </a>
  <a href="https://www.instagram.com/hogistindia/" target="_blank" style="margin:0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/2111/2111463.png" alt="Instagram" width="28" height="28" style="vertical-align:middle;">
  </a>
  <a href="https://www.linkedin.com/company/hogist/" target="_blank" style="margin:0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/145/145807.png" alt="LinkedIn" width="28" height="28" style="vertical-align:middle;">
  </a>
  <p style="margin:25px 0 10px; color:#cccccc; line-height:1.6;">
    © 2025 <strong>Hogist.com</strong>. All Rights Reserved.<br>
    Hogist — Online Bulk Food Ordering & Delivery Platform<br>
    📍 Nungambakkam, Chennai, Tamilnadu, India | 🌐 <a href="https://www.hogist.com" style="color:#ffffff; text-decoration:underline;">www.hogist.com</a>
  </p>
  <p style="color:#aaaaaa; font-size:12px; line-height:1.5; margin-top:20px;">
    You’re receiving this email because you subscribed to updates from Hogist.<br>
    <a href="#" style="color:#aaaaaa; text-decoration:underline;">Unsubscribe</a> |
    <a href="#" style="color:#aaaaaa; text-decoration:underline;">Forward to a friend</a>
  </p>
</div>
"""

# ✅ Default Hero Image (always on top)
DEFAULT_BANNER = """
<div style="text-align:center;margin:20px 0;">
  <img src="https://res.cloudinary.com/dmynjsfu9/image/upload/v1720190134/dessert_nbkgdo.jpg"
       alt="Hogist Banner"
       style="width:100%;max-width:600px;border-radius:10px;display:block;margin:auto;">
</div>
"""

def clean_html_output(raw_output: str) -> str:
    """Clean model output to ensure valid HTML."""
    cleaned = re.sub(r"```(?:html)?", "", raw_output, flags=re.IGNORECASE)
    cleaned = re.sub(r"```", "", cleaned)
    match = re.search(r"(<html[\s\S]*|<table[\s\S]*)", cleaned, re.IGNORECASE)
    if match:
        cleaned = match.group(1)
    if "<html" not in cleaned.lower():
        cleaned = f"<html><body>{cleaned}</body></html>"
    return cleaned.strip()

def fix_image_urls(html: str) -> str:
    """Ensure image links are absolute HTTPS URLs."""
    # Convert relative or empty URLs → Cloudinary absolute paths
    html = re.sub(
        r'src=[\'"](?:\/|static\/)?([^\'"]+)[\'"]',
        r'src="https://res.cloudinary.com/dmynjsfu9/image/upload/\1"',
        html
    )
    # Add inline style if missing
    html = re.sub(
        r'<img(?![^>]*style=)',
        '<img style="display:block;width:100%;max-width:600px;margin:auto;border-radius:8px;"',
        html
    )
    return html

def ensure_footer_and_banner(html: str) -> str:
    """Ensure banner at top and footer at bottom."""
    # Inject banner at top if not present
    if "<img" not in html.lower():
        html = DEFAULT_BANNER + html
    else:
        html = DEFAULT_BANNER + html  # Always keep banner for brand consistency
    # Add footer
    if "</body>" in html.lower():
        html = re.sub(r"</body>", HOGIST_FOOTER + "</body>", html, flags=re.IGNORECASE)
    else:
        html += HOGIST_FOOTER
    return html

def generate_email_content(prompt: str, tone: str = "friendly", language: str = "english"):
    """Generate clean, visual HTML email with image + footer."""
    system_prompt = (
        "You are a professional HTML email designer for Hogist. "
        "Generate full HTML email templates (no markdown, no code blocks). "
        "Include a clear header, main offer section, and call-to-action. "
        "Use tables and inline CSS suitable for Gmail and Outlook."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.85,
        )

        raw_output = response.choices[0].message.content.strip()
        html = clean_html_output(raw_output)
        html = fix_image_urls(html)
        html = ensure_footer_and_banner(html)

        # ⚠️ Do NOT use premailer for preview — keeps images safe
        return {"subject": "Generated Email Template", "html_body": html}

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"subject": "Error", "html_body": f"<h3 style='color:red;'>Error generating email: {e}</h3>"}
