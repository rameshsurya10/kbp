# Haul Pass — Free Practice-Quiz Funnel

The series **demand engine**. A static, zero-backend website of free CDL practice tests that competes with the free-quiz sites on Google, captures emails, and funnels readers to the paid Haul Pass books. Owned property = **zero KDP account risk**, and it **compounds across all 6 endorsement books**.

See `GROWTH-STRATEGY.md` (Growth Hacker output) for the SEO keyword map, on-page checklist, the 6-email nurture sequence, funnel math, and the value-first distribution loop.

---

## What's here

| File | Purpose |
|---|---|
| `index.html` | Hub landing page (links to each endorsement quiz; SEO for "free CDL practice tests") |
| `air-brakes-practice-test.html` | The Air Brakes quiz page — the traffic anchor + email-capture moment |
| `data/air-brakes.json` | The 20-question Air Brakes quiz bank (original, owned questions from Book 2) |
| `assets/quiz.js` | Vanilla-JS quiz engine (no dependencies) |
| `assets/styles.css` | One stylesheet for the whole site (blue series theme) |
| `robots.txt`, `sitemap.xml` | SEO basics |
| `GROWTH-STRATEGY.md` | The full growth plan |

## Before you publish — replace 3 placeholders

1. **`PLACEHOLDER_AMAZON_LINK`** (in `air-brakes-practice-test.html`) → your book's Amazon URL (or an Author Central / affiliate link).
2. **`PLACEHOLDER_EMAIL_ENDPOINT`** (the `data-endpoint` on the capture `<form>`) → your email tool's form-action URL. Any of these work with the existing plain `<form method="POST">`:
   - **Formspree** (`https://formspree.io/f/xxxx`) — easiest, free tier.
   - **ConvertKit / MailerLite / Beehiiv** — paste their form action URL, or swap in their embed snippet.
   - Until you set this, the form shows a friendly "connect your email tool" message instead of failing.
3. **`https://example.com`** (in the canonical/og tags, `robots.txt`, `sitemap.xml`) → your real domain.

Also create the lead magnet the opt-in promises: a one-page **"Air Brakes Pressure Numbers & Seven-Step Check" cheat sheet PDF** (pull straight from the book's back-matter reference pages). Your email tool delivers it on confirm.

## Deploy (pick one — all free)

It's plain static files, so any static host works:

- **Cloudflare Pages / Netlify / Vercel:** drag-and-drop the `funnel/` folder, or connect the repo. Auto HTTPS + custom domain.
- **GitHub Pages:** push `funnel/` to a repo, enable Pages.
- **Local preview:** `cd funnel && python3 -m http.server 8000` → open `http://localhost:8000`.

No build step. No server. No database.

## Adding the next endorsement (the compounding part)

When Book 1 (Hazmat) or a future book ships:
1. Copy `data/air-brakes.json` → `data/hazmat.json`, swap in ~20 Hazmat questions.
2. Copy `air-brakes-practice-test.html` → `hazmat-practice-test.html`, update the title/description/JSON-LD/copy and the `data-quiz="hazmat"` attribute on `#quiz`.
3. Un-grey the Hazmat tile in `index.html`; add the page to `sitemap.xml`.

Same engine, same styles, same email capture. Each new page adds an SEO entry point and feeds the same list.

## A note on the quiz data and security

The quiz renders questions from the JSON files in `data/`. Those files are **authored and controlled by you** — there is no user-generated content and no server, so the `innerHTML` rendering in `quiz.js` is not an XSS vector here. If you ever let third parties submit questions, sanitize that input first (e.g., DOMPurify) before rendering.

## Compliance (inherited from the series)

- The site may say "free" (it's literally a free quiz) — but **never copy that wording into the KDP book listing**, where "free" is a banned promotional term. Keep website copy and Amazon metadata separate.
- No DMV/FMCSA/AAMVA affiliation claims. The non-affiliation disclaimer is in the footer of every page — keep it.
- Questions are original. Don't paste state-manual text verbatim.
