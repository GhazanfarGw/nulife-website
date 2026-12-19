"""Builds vercel.json redirects + docs/url-map.csv from the URL inventory taken on 16 Dec 2026.
Rule: a page we rebuild keeps its exact path (no redirect). Wix-only functions move to the
members subdomain with the same path. Retired pages go one hop to their closest live page."""
import csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEMBERS = 'https://members.nulifefitnesscamp.com'

# Paths served by the new frontend (same URL as today)
KEEP = ['/', '/about-us', '/contact-us', '/faq', '/membership-options', '/schedules', '/fitness-classes-cleveland',
        '/bootcamp-classes-cleveland', '/indoor-cycling-cleveland', '/strength-training-cleveland', '/24-hour-gym-cleveland',
        '/online-fitness-classes', '/challenges', '/28-day-transformation-challenge', '/60-day-transformation-challenge',
        '/burn-zone', '/3d-body-scan', '/join-nulife', '/personal-training', '/free-day-pass', '/gym-rules', '/special-events',
        '/shop', '/blog']
NEW = ['/programs', '/coaches', '/blog/:slug', '/keystatic', '/api/contact']

# Wix functions that stay on Wix (same path on the members subdomain)
WIX = ['/account/:path*', '/members-area/:path*', '/profile/:path*', '/product-page/:path*', '/category/:path*', '/cart',
       '/checkout/:path*', '/thank-you-page/:path*', '/book-online', '/service-page/:path*', '/booking-calendar/:path*', '/booking-form/:path*',
       '/nulifetv', '/nulife-monthly-tv', '/nulifetv-f-a-q', '/the-body-collection', '/28-day-upload', '/60-day-upload', '/28-day-uploads',
       '/ebooks', '/post/:path*', '/meal-sheet', '/privacy-policy', '/website-terms-conditions', '/_files/:path*', '/challenge-page/:path*',
       '/pricing-plans/:path*', '/event-details/:slug/form', '/event-info/:path*']

# Retired / duplicate pages -> closest live page (one hop)
RETIRE = {
    '/old-join-nulife': '/join-nulife', '/joinold': '/join-nulife', '/old-membership-options': '/membership-options', '/old-home': '/',
    '/old-28-day-challenge': '/28-day-transformation-challenge', '/247-gym-access': '/24-hour-gym-cleveland', '/24-7-access': '/24-hour-gym-cleveland',
    '/testing-code-for-class-calendar': '/schedules', '/reference-page': '/', '/challenges-1': '/challenges', '/loyalty': '/',
    '/nulife-covid-19': '/faq', '/instagram': '/', '/app-download': '/join-nulife', '/cruisedetails': '/special-events',
    '/fundraiser-details': '/special-events', '/step-101-challenge': '/challenges', '/inquiry-services-page': '/contact-us',
    '/events-calendar': '/special-events', '/nulife-fit-gear': '/shop', '/event-details/:slug': '/special-events',
    # 404 on Wix's members address after launch (19 Dec 2026), so sent to working pages instead
    '/cart-page': MEMBERS + '/cart', '/plans-pricing': '/membership-options',
}
# The 39 redirects set up in Wix today (old -> final destination, as Wix resolves them)
WIX_EXISTING = {
    '/28-day-challenge': '/28-day-transformation-challenge', '/28-day-challenge-new': '/28-day-transformation-challenge', '/28-day-upload-new': '/28-day-upload',
    '/60-day-challene-uploads': '/60-day-upload', '/60-day-challenge-uploads': '/60-day-upload', '/60-day-upload-new': '/60-day-upload',
    '/60daychallenge': '/60-day-transformation-challenge', '/about-us-new': '/about-us', '/blank': '/testing-code-for-class-calendar', '/challenges-new': '/challenges',
    '/coming-soon-03': '/burn-zone', '/contact-us-new': '/contact-us', '/copy-of-28-day-challenge': '/28-day-transformation-challenge',
    '/copy-of-28-day-challenge-rebuild': '/60-day-transformation-challenge', '/copy-of-28-day-upload-challenge-photo': '/28-day-upload',
    '/copy-of-28-day-upload-challenge-photo-1': '/60-day-upload', '/copy-of-about-rebuild': '/fitness-classes-cleveland', '/copy-of-about-rebuild-1': '/24-hour-gym-cleveland',
    '/copy-of-all-classes-rebuild': '/bootcamp-classes-cleveland', '/copy-of-bootcamp-rebuild': '/indoor-cycling-cleveland', '/copy-of-bootcamp-rebuild-1': '/online-fitness-classes',
    '/copy-of-challenges': '/challenges', '/copy-of-contact-us': '/contact-us', '/copy-of-cyclying-rebuild': '/strength-training-cleveland', '/copy-of-events-calendar': '/reference-page',
    '/copy-of-f-a-q': '/faq', '/copy-of-home': '/', '/copy-of-home-rebuild': '/about-us', '/copy-of-january-2022-challenge-media': '/60-day-upload', '/copy-of-join': '/join-nulife',
    '/copy-of-pricing': '/membership-options', '/faq-new': '/faq', '/home': '/', '/jan-23-challenge-media': '/60-day-upload', '/join': '/join-nulife',
    '/sept-22-challenge-media': '/60-day-upload', '/sept-23-challenge-media': '/60-day-upload', '/team-4': '/events-calendar', '/upload-challenge-photos': '/28-day-upload',
}
WIX_PLAIN = {w for w in WIX if ':' not in w}


def final(dest):
    """Resolve any destination to its final location in one hop."""
    seen = 0
    while dest in RETIRE and seen < 5:
        dest, seen = RETIRE[dest], seen + 1
    if dest in WIX_PLAIN:
        return MEMBERS + dest
    return dest


redirects = []
rows = []
for src, dst in WIX_EXISTING.items():
    d = final(dst)
    redirects.append({'source': src, 'destination': d, 'statusCode': 301})
    rows.append((src, d, 'Existing Wix redirect, flattened to one hop'))
for src, dst in RETIRE.items():
    d = final(dst)
    redirects.append({'source': src, 'destination': d, 'statusCode': 301})
    rows.append((src, d, 'Retired or duplicate page'))
for src in WIX:
    dest = MEMBERS + src
    redirects.append({'source': src, 'destination': dest, 'statusCode': 301})
    rows.append((src, dest, 'Stays on Wix (members subdomain, same path)'))
for p in KEEP:
    rows.append((p, p, 'Same URL, new design (no redirect)'))
for p in NEW:
    rows.append((p, p, 'New page'))

# Order matters on Vercel: the specific /event-details/:slug/form rule must come before /event-details/:slug
redirects.sort(key=lambda r: (0 if r['source'].endswith('/form') else 1))

vercel = {
    '$schema': 'https://openapi.vercel.sh/vercel.json',
    'cleanUrls': True,
    'trailingSlash': False,
    'redirects': redirects,
    'rewrites': [{'source': '/sitemap.xml', 'destination': '/sitemap-index.xml'}],
    'headers': [
        {'source': '/img/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=2592000, stale-while-revalidate=86400'}]},
        {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
                                         {'key': 'X-Frame-Options', 'value': 'SAMEORIGIN'}]},
    ],
}
json.dump(vercel, open(os.path.join(ROOT, 'vercel.json'), 'w'), indent=2)
os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
with open(os.path.join(ROOT, 'docs', 'url-map.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Old URL (www.nulifefitnesscamp.com)', 'After launch', 'Rule'])
    w.writerows(rows)
print(len(redirects), 'redirects;', len(rows), 'rows in url-map.csv')
