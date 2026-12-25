
from pathlib import Path
import shutil

file = Path("index.html")

if not file.exists():
    raise SystemExit("index.html not found.")

backup = file.with_name("index.cyber4all-backup.html")
shutil.copy2(file, backup)

html = file.read_text(encoding="utf-8")

replacements = {
    "CyberShield by Cyber4All": "CyberSense",
    "CyberShield": "CyberSense",
    "Cyber4All": "CyberSense",
    "cyber4all@gmail.com": "YOUR_NEW_EMAIL",

    "Cyber4All × GRA Takoradi Branch":
        "CyberSense · GRA Takoradi outreach",

    "Why this event": "Why CyberSense",
    "Our partner": "Our outreach experience",
    "Partner": "Outreach",

    "CyberSense is a free cybersecurity awareness event by CyberSense, run with the Ghana Revenue Authority, Takoradi Branch.":
        "CyberSense is an independent cybersecurity awareness initiative. Our outreach programme was delivered at the Ghana Revenue Authority, Takoradi Branch. Explore practical security guidance and test your ability to recognize phishing attempts.",

    "December 2026": "Programme completed · 2026",
    "With GRA Takoradi Branch": "GRA Takoradi outreach",
    "Free to attend": "Free learning resource",

    "With GRA Takoradi Branch as our partner, tax-related scams get special attention in the test.":
        "Our outreach included examples of tax-related scams to help people recognize suspicious messages.",

    "The Takoradi branch of the Ghana Revenue Authority has accepted to partner with CyberSense on CyberSense.":
        "CyberSense delivered a cybersecurity awareness programme at the Ghana Revenue Authority, Takoradi Branch. The session covered phishing, social engineering and practical digital safety.",

    "CyberSense: two students, two defined roles.":
        "The people behind CyberSense.",

    "Questions about the event?": "Questions about CyberSense?",
    "Write to the CyberSense team and we will get back to you.":
        "Get in touch with the CyberSense team.",

    "In partnership with the Ghana Revenue Authority, Takoradi Branch":
        "Independent student-led cybersecurity awareness initiative",

    "Student-run awareness event, December 2026":
        "Learn · Recognize · Practise",
}

for old, new in replacements.items():
    if old in html:
        html = html.replace(old, new)
    else:
        print("Review manually, not found:", old)

file.write_text(html, encoding="utf-8")

print("Rebranding complete.")
print("Backup:", backup)
print("Remember to replace YOUR_NEW_EMAIL.")
