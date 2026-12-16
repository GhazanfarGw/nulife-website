# NuLife Fitness Camp – website frontend

New frontend for nulifefitnesscamp.com, built by SiteSwitch. It replaces only the public website. Everything else keeps running where it runs today:

| What | Where it runs |
| --- | --- |
| Public pages, programs, pricing, coaches, challenges, events, FAQ, blog, campaign pages | **This project** (Astro on Vercel) |
| Member login and account, NuLife TV, shop and checkout, 3D scan booking, challenge photo uploads, Wix CRM, Wix emails | **Existing Wix site**, moved to `members.nulifefitnesscamp.com` at launch |
| Gym memberships, billing, class booking, member portal, door access | **GymMaster** (unchanged) |

## Run locally

```bash
npm install
npm run dev        # http://localhost:4321  ·  CMS at http://localhost:4321/keystatic
npm run build
```

## Content management (Keystatic)

Editors use `/keystatic`: homepage, pricing, programs, coaches, stories, challenges, events, shop highlights, FAQ, blog and news, campaign pages and SEO. Each save is a commit; Vercel republishes in about a minute.

* **Locally** the CMS writes files in `src/content/`.
* **On the live site** it commits to GitHub. One-time setup: set `PUBLIC_KEYSTATIC_REPO=<org>/<repo>` in Vercel, run the site, open `/keystatic` and follow the "Create GitHub App" wizard. It creates `KEYSTATIC_GITHUB_CLIENT_ID`, `KEYSTATIC_GITHUB_CLIENT_SECRET` and `KEYSTATIC_SECRET`; add those to Vercel and redeploy. Editors then sign in with GitHub.
* New pages: **Pages & campaigns** → the URL you type becomes `nulifefitnesscamp.com/<url>`.
* Program URLs are the existing Google-ranked URLs (e.g. `bootcamp-classes-cleveland`). Do not rename them.

## Environment variables (Vercel)

| Variable | Value | Needed for |
| --- | --- | --- |
| `PUBLIC_WIX_BASE` | `https://www.nulifefitnesscamp.com` before launch, `https://members.nulifefitnesscamp.com` from launch | Links to login, NuLife TV, shop, booking, uploads |
| `WIX_CLIENT_ID` | Wix → Settings → Headless settings → client ID | Contact form → Wix CRM |
| `WIX_CONTACT_FORM_ID` | ID of the Wix form that receives website enquiries | Contact form |
| `WIX_CONTACT_FIELD_MAP` | JSON, our field → Wix field key, e.g. `{"firstName":"first_name_1a2b","lastName":"last_name_3c4d","email":"email_5e6f","phone":"phone_7g8h","message":"long_answer_9i0j"}` | Contact form |
| `RESEND_API_KEY`, `CONTACT_TO`, `CONTACT_FROM` | optional | Email fallback if Wix is unreachable |
| `PUBLIC_GA_ID` | GA4 measurement ID | Analytics |
| `PUBLIC_KEYSTATIC_REPO` + Keystatic GitHub app vars | see above | CMS on the live site |

## URLs and redirects

* `docs/url-map.csv` lists every URL found on the live site on 16 Dec 2026 (98 sitemap URLs, 39 Wix redirects, linked extras) and what happens to it.
* Pages we redesign keep their exact URL. Wix-only paths (`/account/*`, `/product-page/*`, `/nulifetv`, `/28-day-upload` …) 301 to the same path on the members subdomain. Retired pages 301 in one hop.
* Regenerate with `python3 scripts/build_redirects.py` (writes `vercel.json`).
* After launch: `npm run check:links` verifies every row against the live domain.

## Scripts

* `scripts/fetch_images.py` – pulled NuLife's own photos from the Wix media CDN into `public/img`.
* `scripts/scrape_seo.py` – copied live titles, descriptions and structured data (`scripts/live_pages.json`).
* `scripts/seed_content.py` – initial CMS content (prices and links verified against GymMaster on 16 Dec 2026).
