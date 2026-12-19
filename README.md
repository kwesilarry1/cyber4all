# CyberShield by Cyber4All

Static website for the CY381 Cybersecurity Lab Work 1 event. One file, no build step: `index.html`.

## Host on GitHub Pages

1. Create a new public repository on GitHub, for example `cybershield`.
2. Upload `index.html` and `README.md` to the repository root.
3. Go to Settings > Pages. Under "Build and deployment", choose "Deploy from a branch", select the `main` branch and the `/ (root)` folder, then Save.
4. After a minute or two the site is live at `https://YOUR-USERNAME.github.io/cybershield/`.

Submit that link on the LMS together with your LinkedIn profile links.

## Edit your details

Open `index.html` and search for these:

- `CONFIG` near the bottom: replace `[add group email]` and `[add group LinkedIn page]`.
- `TEAM` just below it: put each member's name in the first quotes, for example `["Ama Mensah", "Group leader", ...]`.
- `PROGRAMME`: adjust the session times and descriptions.
- The hero date line ("December 2026") if you have a fixed date.
- Sponsor logos: add them in the "Partner with us" section once a company confirms.

The phishing quiz messages are in the `S` array in the same script. Each one has `phish: true` or `false`, the message text, and the red flags shown after the answer.
