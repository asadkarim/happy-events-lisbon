# Happy Events Photo Booth Lisboa

Second website (Lisbon, Portugal). Separate from the Atlanta site (asadkarim/happy-events-site), which it never touches.

- Portuguese at `/`, English at `/en/`. 34 pages: home, booths, weddings, corporate, FAQ, contact and 10 service-area pages (same areas as the Google Business Profile).
- Free hosting on GitHub Pages: https://asadkarim.github.io/happy-events-lisbon/ (no domain to buy).
- Edit text in `data/site.yaml` (business facts, booths, areas, FAQ) and `data/ui.yaml` (page text). Push to `main` and the site rebuilds itself.

    pip install -r requirements.txt
    python3 build.py   # -> dist/

To add a Portuguese phone/WhatsApp or euro prices: fill `phone`, `phone_e164` and `prices` in data/site.yaml.
To move to a custom domain later: change `url` in data/site.yaml and add the domain in Settings > Pages.
