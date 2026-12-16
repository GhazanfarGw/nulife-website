"""Seed CMS content from the redesign demo, with prices and links checked against
GymMaster and the live site on 16 Dec 2026. Run once; afterwards edit in /keystatic."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'src', 'content')
LIVE = json.load(open(os.path.join(ROOT, 'scripts', 'live_pages.json')))
GM = 'https://nulifefitness.gymmasteronline.com/portal'
WIX = '{wix}'  # replaced at render time with PUBLIC_WIX_BASE (members subdomain after launch)


def w(rel, data):
    p = os.path.join(C, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def seo_for(path, title=None, desc=None):
    lp = LIVE.get(path, {})
    ld = lp.get('jsonld') or []
    return {
        'title': title or lp.get('title', ''),
        'description': desc or lp.get('description', ''),
        'jsonld': json.dumps(ld if len(ld) != 1 else ld[0], ensure_ascii=False, indent=1) if ld else '',
    }


# ---------- site ----------
w('site.json', {
    'phone': '(844) 685-4331', 'phoneHref': '+18446854331', 'email': 'info@nulifefitnesscamp.com',
    'address1': '15430 Waterloo Rd', 'address2': 'Cleveland, OH 44110',
    'mapsUrl': 'https://maps.app.goo.gl/bKMKHbvBkQnaEd8MA',
    'hours': 'Mon – Fri: 11:30 AM – 8 PM\nSaturday: 7:30 – 10:30 AM\nSunday: 8:15 – 10:30 AM',
    'instagram': 'https://www.instagram.com/nulifefitnesscamp/',
    'facebook': 'https://www.facebook.com/nulifefitness/',
    'youtube': 'https://www.youtube.com/@nulifefitnesscamp',
    'promo': {'enabled': False, 'text': '', 'linkLabel': '', 'url': ''},
    'firstClass': 'Try your first class for just $10. No pressure. Just results.',
    'memberLogin': WIX + '/account/my-account',
    'gymLogin': GM + '/login',
    'cta': {'heading': 'Start your NuLife today!',
            'text': 'Take the first step toward real results with a community that keeps you accountable. Try your first class for just $10. No pressure. Just results.',
            'button': {'label': 'Start now', 'url': '/membership-options'}},
})

# ---------- home ----------
w('home.json', {
    'heroLines': ['Train Hard.', 'Stay Strong.', 'Live NuLife.'],
    'heroNote': 'Classes 7 days a week, from 5 AM.\nTraining Cleveland since 2006.',
    'heroImage': '/img/hero-poster.webp', 'heroVideo': '',
    'heroAvatars': ['/img/c-miesha.webp', '/img/c-jarrett.webp', '/img/c-kianna.webp', '/img/c-arvell.webp'],
    'heroButton': {'label': 'Start now', 'url': '/membership-options'},
    'heroLink': {'label': 'Meet our coaches', 'url': '/coaches'},
    'badge': {'show': False, 'rating': '', 'text': 'Google rating'},
    'intro': "NuLife Fitness Camp is more than a gym. It's a transformation experience built right here in Cleveland, helping members lose weight, build strength and change their lifestyle.",
    'introBody': 'Located on Waterloo Road since 2006, NuLife offers high-energy group training, strength conditioning and cardio-focused workouts, all built around accountability and a community that keeps you showing up.',
    'introImages': ['/img/nulife2169.webp', '/img/trainers2.webp'],
    'stats': [{'value': '2006', 'label': 'Serving Cleveland since'}, {'value': '200,000+', 'label': 'Pounds lost by members'},
              {'value': '7 days', 'label': 'Classes every week'}, {'value': '24/7', 'label': 'Gym access available'}],
    'definition': "A mental, physical or spiritual transformation of being. The beginning of a new era in one's journey, the end of an old chapter. Emergence from the past, start of a new. A disconnection from the old to create a new experience.",
    'lookVideo': '', 'lookPoster': '/img/look-poster.webp',
    'discoverImages': ['/img/dsc0396.webp', '/img/strength3.webp', '/img/c-miesha.webp', '/img/cycling.webp', '/img/nulife6.webp',
                       '/img/dsc0518.webp', '/img/livestream.webp', '/img/cyc-3.webp', '/img/square-trainer.webp', '/img/why.webp'],
    'social': [{'image': '/img/ch-team.webp', 'url': 'https://www.instagram.com/nulifefitnesscamp/', 'alt': '28 Day team challenge'},
               {'image': '/img/ch-sept.webp', 'url': 'https://www.instagram.com/nulifefitnesscamp/', 'alt': '60 Day challenge'},
               {'image': '/img/nulife2.webp', 'url': 'https://www.instagram.com/nulifefitnesscamp/', 'alt': 'Members training'},
               {'image': '/img/cyc-2.webp', 'url': 'https://www.instagram.com/nulifefitnesscamp/', 'alt': 'Hip hop cycling'}],
    'results': [{'image': '/img/r-kc.webp', 'caption': 'KC · Real progress'}, {'image': '/img/r-titi.webp', 'caption': 'Titi · Real progress'},
                {'image': '/img/r-joi.webp', 'caption': 'Joi · Real progress'}, {'image': '/img/r-frank.webp', 'caption': 'Frank · Real progress'}],
})

# ---------- pricing (verified on GymMaster 16 Dec 2026) ----------
w('pricing.json', {
    'heading': 'Flexible Pricing For You',
    'tabs': [
        {'label': 'Memberships', 'plans': [
            {'name': 'NuYou Special', 'price': '$70', 'unit': '/mo', 'badge': 'Most popular',
             'features': ['Unlimited NuLife group classes', 'Bootcamp + strength training', 'Weekly body composition tracking', 'Infrared sauna access', 'Smoothie & juice bar access', 'Locker rooms & showers'],
             'note': 'Renews monthly until cancelled · excludes Live and Cycling', 'ctaLabel': 'Join now', 'ctaUrl': GM + '/membership/475972215723dff9064a331749b0f061'},
            {'name': 'Unlimited Pay-as-you-go', 'price': '$89', 'unit': '/mo', 'badge': '',
             'features': ['Unlimited classes (excluding cycling)', 'Same full access as membership', 'No recurring payments'],
             'note': 'Pay as you go · no auto-renew', 'ctaLabel': 'Join now', 'ctaUrl': GM + '/membership/1a6809c911d50b2ed13e2be362a80aa3'},
            {'name': 'Single Class', 'price': '$10', 'unit': '/class', 'badge': '',
             'features': ['Access to any group class', 'Full gym experience', 'Sauna & amenities included'],
             'note': 'Great for your first visit', 'ctaLabel': 'Book a class', 'ctaUrl': '/schedules'},
            {'name': 'Free Day Pass', 'price': '$0', 'unit': '/day', 'badge': '',
             'features': ['Try multiple group classes in one day', 'Meet the coaches', 'No commitment'],
             'note': 'New members only', 'ctaLabel': 'Get my free pass', 'ctaUrl': GM + '/signup/details/22a568d5bbafd4c02668d4231ea0f4c4'},
        ]},
        {'label': 'Cycling', 'plans': [
            {'name': 'Unlimited Cycling', 'price': '$70', 'unit': '/mo', 'badge': '',
             'features': ['Unlimited Hip Hop Cycling classes', 'Infrared sauna access', 'Locker rooms & showers'],
             'note': 'Auto-renews monthly · 1-month minimum', 'ctaLabel': "Let's ride", 'ctaUrl': GM + '/signup/details/81c6e51d1847146e317a160320eb14e5'},
            {'name': 'Single Ride', 'price': '$15', 'unit': '/ride', 'badge': '',
             'features': ['One Hip Hop Cycling class', 'Infrared sauna', 'Showers'],
             'note': 'No commitment', 'ctaLabel': "Let's ride", 'ctaUrl': GM + '/signup/details/0bf28c7d6e4ffd82c81cd267a7e12814'},
        ]},
        {'label': 'Burn Zone', 'plans': [
            {'name': 'Single Session', 'price': '$20', 'unit': '/session', 'badge': '', 'features': ['One Burn Zone session', 'Small group, max 10', 'Strength + HIIT programming'], 'note': 'Not ready to commit? Start here', 'ctaLabel': 'Apply now', 'ctaUrl': 'https://form.jotform.com/nulifeadmin/burn-zone-wave-application'},
            {'name': '8 Sessions', 'price': '$160', 'unit': '/mo', 'badge': '', 'features': ['8 monthly sessions', 'Monthly 3D Body Scan', 'Progressive programming', 'Daily accountability checks'], 'note': '8-week waves · apply to join', 'ctaLabel': 'Apply now', 'ctaUrl': 'https://form.jotform.com/nulifeadmin/burn-zone-wave-application'},
            {'name': 'Unlimited', 'price': '$220', 'unit': '/mo', 'badge': 'Best value', 'features': ['Unlimited sessions', 'Free Burn Zone T-shirt', 'Monthly 3D Body Scan', 'Custom nutritional strategy'], 'note': '8-week waves · apply to join', 'ctaLabel': 'Apply now', 'ctaUrl': 'https://form.jotform.com/nulifeadmin/burn-zone-wave-application'},
        ]},
        {'label': 'Livestream', 'plans': [
            {'name': 'NuLife Live', 'price': '$39.99', 'unit': '/mo', 'badge': '$19.99 first 60 days',
             'features': ['Live group fitness classes', 'Live Hip Hop Cycling (bike at home)', 'Cancel anytime'],
             'note': 'Billed monthly through the NuLife member portal', 'ctaLabel': 'Start streaming', 'ctaUrl': GM + '/membership/07b1a4b877a16ffeac521d0b38a0e33b'},
            {'name': 'NuLife TV', 'price': '$19.99', 'unit': '/mo', 'badge': 'On demand',
             'features': ['Unlimited 24/7 access to NuLife TV workouts', 'Train anywhere'],
             'note': 'Recurring auto pay', 'ctaLabel': 'Subscribe', 'ctaUrl': WIX + '/nulifetv'},
        ]},
    ],
    'footnotes': ['✔ 24/7 gym access available', 'No contracts. No excuses. Just real results.'],
})

w('schedule.json', {
    'intro': 'Reserve your spot, stay consistent and keep moving toward your goals. View the live class schedule below and book the session that fits your routine.',
    'calendarUrl': GM + '/classcalendar',
    'bookUrl': GM + '/account/book/class/schedule',
})

# ---------- programs ----------
P = [
 ('bootcamp-classes-cleveland', 'Bootcamp', 'nucamp-home', 'dsc0396', 'High-energy group training designed to burn fat and build strength.', 'Cleveland fitness bootcamp built for real results',
  ['Bootcamp (NuCamp) is our signature program, designed to help you lose weight, build strength and stay consistent through structured, coach-led sessions.', "NuCamp is a high-energy group fitness program built around structured workouts and real coaching. Every session is designed to challenge you, improve your fitness and keep you progressing week after week. You're not guessing what to do. You're following a system that works."],
  ['Structured, coach-led sessions', 'Weekly weigh-ins & body fat tracking', 'Scalable for every fitness level'],
  'This is for you if', ["You've struggled to stay consistent on your own", 'You need structure and accountability', 'You want real results, not quick fixes', "You're ready to push yourself in a supportive environment"],
  'What is bootcamp?', "Each session combines strength, cardio and conditioning to give you a complete workout. You'll train in a group setting that keeps energy high and motivation strong, while coaches guide you through every movement.",
  'Included in the NuYou Special ($70/mo) and Unlimited Pay-as-you-go ($89/mo). Drop in for $10 a class.', ['NuCamp', 'NuCamp Hip Hop Cardio', 'Total Body Burn', 'Row Burn'], {'label': 'See pricing', 'url': '/membership-options'}),
 ('strength-training-cleveland', 'Strength Training', 'strength3', 'nulife6', 'Lift heavier. Get stronger. See results.', 'Cleveland strength training that builds real results',
  ['Strength training at NuLife is built around structure, progression and real accountability. Every session is designed to help you build muscle, improve performance and stay consistent.', "We offer both group and personal training. Most people don't see results because they don't follow a plan. At NuLife, every session is structured with purpose."],
  ['Guided workouts focused on proper form', 'Compound lifts + functional movements', 'Personal training available'],
  'What to expect', ['Guided strength workouts focused on proper form and steady progression', 'A mix of compound lifts and functional movements', 'Hands-on coaching to keep you moving safely', 'Scalable workouts that meet you at your level'],
  "Who it's for", "Strength training at NuLife isn't just for experienced lifters. It's for anyone who wants to get stronger, feel better and build a body that holds up in real life.",
  'Strength training is included in the NuYou Special ($70/mo). Ask about personal training.', ['Weight Works', 'Burn Zone Training'], {'label': 'See pricing', 'url': '/membership-options'}),
 ('indoor-cycling-cleveland', 'Hip Hop Cycling', 'cycling', 'cyc-2', 'Turn it up. Ride it out. High-energy cycling driven by hip hop.', 'Hip hop cycling in the NuLife Cycling Studio',
  ["Turn it up. Ride it out. NuLife's cycling classes are high-energy rides driven by hip hop and nonstop intensity.", "Drop in or join us at the NuLife Cycling Studio. Can't make it in? Live virtual cycling classes run alongside the studio rides."],
  ['Unlimited cycling membership', 'Infrared sauna access', 'Live virtual rides too'],
  'Cycling membership includes', ['Unlimited Hip Hop Cycling classes', 'Infrared sauna access', 'Locker rooms & showers', 'Live virtual cycling options'],
  'Who teaches it', 'Rides are led by NuLife coaches including Jarrett Davis, Kianna Coggins and Miesha Wilson, with early-morning, weekend and evening rides through the week.',
  'Unlimited cycling: $70/mo (auto-renew). Single ride: $15. Cycling is not included in the NuYou Special.', ['Hip Hop Cycling - Waterloo', 'Virtual Cycling Waterloo'], {'label': "Let's ride", 'url': GM + '/signup/details/81c6e51d1847146e317a160320eb14e5'}),
 ('burn-zone', 'Burn Zone', 'livestream2', 'bz-person', 'Small group strength. Progressive training blocks. Heavy lifting.', 'Burn Zone: strength by design',
  ["Burn Zone is NuLife's small-group strength track: progressive training blocks, serious strength work, high intensity and heavy lifting.", "Waves are capped at 10 members for maximum accountability. It's a next-level track for committed lifters."],
  ['Small groups capped at 10 members', 'Structured strength + HIIT programming', 'Monthly 3D Body Scan'],
  'The 8-week package', ['Monthly 3D Body Scan', 'Progressive metabolic programming', 'Daily accountability checks', 'Custom nutritional strategy'],
  'What makes it different', 'Commitment-based: no mid-wave admissions, and entry closes once waves fill. Registration is limited and every application is reviewed.',
  '$20 per session · $160/month for 8 sessions · $220/month unlimited + free Burn Zone T-shirt.', ['Burn Zone Training'], {'label': 'Apply now', 'url': 'https://form.jotform.com/nulifeadmin/burn-zone-wave-application'}),
 ('online-fitness-classes', 'Livestream', 'livestream', 'livestream1', 'No gym? No problem. Train live from home with real coaching.', 'Train live from home. Real work. Real results.',
  ['Train with NuLife coaches in real time from home, the gym or on the go. Stay consistent, stay accountable and keep making progress, no matter where you are.', "You log in, follow along in real time and get guided through a full workout. Even from home, you're part of something."],
  ['Live, coach-led workouts anywhere', 'Minimal equipment options', 'NuLife TV on demand too'],
  'What you get', ['Live, coach-led workouts you can follow anywhere', 'Structured programming (no guesswork)', 'Workouts for all fitness levels', 'Flexible access when you can\'t make it in person'],
  'Why it works', 'Most people fall off because life gets in the way. Livestream removes the barrier of getting to the gym but keeps the structure, coaching and accountability that drive results.',
  'NuLife Live: $39.99/mo ($19.99 for the first 60 days). NuLife TV on demand: $19.99/mo.', ['Virtual Class', 'Virtual Cycling Waterloo'], {'label': 'Start streaming', 'url': GM + '/membership/07b1a4b877a16ffeac521d0b38a0e33b'}),
 ('3d-body-scan', '3D Body Scan', 'scan', 'dsc0518', "See changes the scale can't show.", '3D body scanning in Cleveland',
  ['Get a complete 360° view of your body with advanced 3D scanning technology, so you can see real changes over time, not just weight.', 'Track your progress with precise measurements, body fat analysis and real visual results, and use the data to guide your fitness decisions.'],
  ['Full body composition analysis', 'Track fat loss, muscle gain & measurements', 'Visual progress tracking over time'],
  'What you get', ['Full body composition analysis', 'Track fat loss, muscle gain and measurements', 'Visual progress tracking over time', 'Data to guide your fitness decisions'],
  "Who it's for", 'Anyone who wants proof of progress. Burn Zone members get a 3D Body Scan every month, and it pairs perfectly with a 28 or 60 Day Challenge.',
  'From $69. A monthly scan is included with Burn Zone.', [], {'label': 'Book a scan', 'url': WIX + '/book-online'}),
 ('24-hour-gym-cleveland', '24/7 Access', 'strength-svc', 'square-trainer', "Train on your time, not someone else's schedule.", '24 hour gym access in Cleveland',
  ["Whether you're an early riser, a late-night grinder or fitting workouts in between a busy day, NuLife gives you full access to the gym whenever it works for you.", 'Everything at NuLife is built around one goal: helping you stay consistent and make progress. 24/7 access removes the last excuse.'],
  ['Unlimited access to the facility', 'Full use of equipment and space', 'Follow your own routine or add classes'],
  'What you get', ['Unlimited access to the facility', 'Train anytime, day or night', 'Full use of equipment and training space', 'Freedom to follow your own routine or add classes'],
  'Amenities', 'Members also get infrared sauna access, locker rooms and showers, and the smoothie & juice bar.',
  '24/7 gym access is available with membership. See the Pricing page or call (844) 685-4331.', [], {'label': 'See pricing', 'url': '/membership-options'}),
]
for i, (sl, t, ci, si, sh, h, intro, hi, ft, fl, wt, wtx, pn, cls, cta) in enumerate(P, 1):
    desc = None
    if sl == 'burn-zone':
        desc = 'Burn Zone at NuLife Fitness Camp in Cleveland: small-group strength training in 8-week waves, capped at 10 members, with monthly 3D body scans.'
    w(f'programs/{sl}.json', {'title': t, 'order': i, 'cardImage': f'/img/{ci}.webp', 'sideImage': f'/img/{si}.webp', 'short': sh, 'headline': h,
                             'intro': intro, 'highlights': hi, 'forTitle': ft, 'forList': fl, 'whatTitle': wt, 'whatText': wtx, 'priceNote': pn,
                             'classes': cls, 'cta': cta, 'seo': seo_for('/' + sl, desc=desc)})

# ---------- coaches ----------
CO = [('Miesha Wilson', 'Founder & Master Trainer', 'c-miesha', False, '', ''), ('Demetrius Wilson', 'NuLife Coach', 'c-trainer8', False, '', ''),
      ('Jevon Holt', 'NuLife Coach', 'c-javon', True, 'Personal training, nutrition & wellness', 'https://www.instagram.com/str.ictlybizness/'),
      ('Arvell Nelson', 'NuLife Coach', 'c-arvell', True, 'Personal training · ask at the front desk', ''),
      ('Shenita Johnson', 'NuLife Coach', 'c-shenita', False, '', ''), ('Jarrett Davis', 'Hip Hop Cycling', 'c-jarrett', False, '', ''),
      ('Kianna Coggins', 'Hip Hop Cycling', 'c-kianna', False, '', ''),
      ('Coach Lo', 'NuLife Coach', 'c-lo', True, 'Personal training', 'https://www.instagram.com/erf_resultsfast/'), ('Ari', 'Step with Ari', 'c-ari', False, '', '')]
for i, (n, r, ph, pt, ptn, ln) in enumerate(CO, 1):
    w(f'coaches/{slug(n)}.json', {'name': n, 'role': r, 'photo': f'/img/{ph}.webp', 'order': i, 'personalTraining': pt, 'ptNote': ptn, 'link': ln})

# ---------- stories ----------
Q = [('Treva', 'Great place to work out! The classes are fun fun fun and the people become friends very quickly. You are motivated to show up and reach your goals.', 'Member'),
     ('Tenience', 'Best workout in town! Always great energy, with great results and smoothies afterwards!', 'Member'),
     ('Stephanie N.', "NuLife is my New Life mentally and physically. It's helped me transform into who I wanted to feel like and look like. This place is filled with motivation and love.", 'Google review · 5★'),
     ('Loretta D.', "A gym where the trainers care and hold you accountable!! You'll feel like you belong.", 'Google review · 5★'),
     ('Jasmine G.', "I love it here, it's like a big family. Very comfortable atmosphere.", 'Google review · 5★')]
for i, (n, q, s) in enumerate(Q, 1):
    w(f'stories/{slug(n)}.json', {'name': n, 'quote': q, 'source': s, 'order': i})

# ---------- challenges (links from live /challenges) ----------
CH = [('28 Day 3-Member Team Challenge', 'open', 'Started Nov. 30, 2026', 'The final challenge of 2026 is a team challenge.', 'ch-team', 'https://form.jotform.com/nulifeadmin/dec26-nulife-28-day-team'),
      ("September '26 60 Day Challenge", 'past', 'Sept. 7 and Sept. 21, 2026', 'Challenge fee 50% off.', 'ch-sept', ''),
      ('28 Day June Challenge', 'past', 'June 1, 2026', 'Spring into summer. Reset. Restart. Rejuvenate.', 'ch-june', ''),
      ('March 2026 28 Day Challenge', 'past', 'March 9, 2026', 'Take a break from the winter blues and get back to moving.', 'ch-march', ''),
      ('Jan 2026 60 Day Challenge', 'past', 'January 5 or 12, 2026', 'Choose your start date.', 'ch-jan', '')]
for i, (t, st, wh, tx, im, u) in enumerate(CH, 1):
    w(f'challenges/{slug(t)}.json', {'title': t, 'status': st, 'when': wh, 'text': tx, 'image': f'/img/{im}.webp', 'registerUrl': u, 'order': i})

# ---------- events ----------
EV = [('NuLife 20th Anniversary', 'August 30, 2026', 'The NuLife family celebrated 20 years with an all-white afternoon at the Flux Event Complex in Wickliffe, Ohio.', 'p-20yr'),
      ('Monthly Vegan Brunch', 'Recurring', 'Plant-based brunch with the NuLife and Juicy Vegan family.', 'nulife2'),
      ('Pure Meditation Workshop', 'Past', 'A guided meditation workshop with Nazshee.', 'livestream1'),
      ('NuLife Homecoming Weekend', 'Past', 'Members past and present back together.', 'trainers2')]
for i, (t, wh, tx, im) in enumerate(EV, 1):
    w(f'events/{slug(t)}.json', {'title': t, 'when': wh, 'upcoming': False, 'text': tx, 'image': f'/img/{im}.webp', 'url': '', 'order': i})

# ---------- products (prices from the live shop, 16 Dec 2026) ----------
PR = [('NuLife is Cleveland Hoodie', 'p-hoodie', '', '$40.00', 'nulife-is-cleveland-hoodie'), ('NuLife 20 Year Anniversary Tee', 'p-20yr', '', '$25.00', 'nulife-20-year-anniversary-tee'),
      ('NuLife Est 2006 Shirt', 'p-est2006', '$24.99', '$20.00', 'nulife-est-2006-shirt'), ('NuLife Basic Logo Tee', 'p-tee', '$25.00', '$17.50', 'nulife-basic-logo-tee'),
      ('Waist Snatcher', 'p-waist', '$60.00', '$55.00', 'fupa-snatcher'), ('NuLife Rally Towel', 'p-towel', '$10.00', '$7.00', 'nulife-rally-towel')]
for i, (n, im, rg, pr, sl) in enumerate(PR, 1):
    w(f'products/{slug(n)}.json', {'name': n, 'image': f'/img/{im}.webp', 'regular': rg, 'price': pr, 'wixPath': f'/product-page/{sl}', 'order': i})

# ---------- FAQ ----------
FAQ = [('How do I become a member?', 'Complete the online orientation: a short questionnaire with health history, pick a membership and pay, watch a 5-minute video, then log in to the Member Portal. Arrive 15 minutes before your first class for your key tag, paperwork, weigh-in and photos.'),
       ('Do you have contracts?', 'No. Some memberships use automatic recurring payments.'),
       ('What is your cancellation policy?', 'You can cancel your membership any time in the GymMaster member app.'),
       ("Do you have beginners' classes?", "Most classes are designed for all fitness levels, with modifications available. Come even if you've never worked out before, and tell the instructor about any injury or condition."),
       ('How long are your classes?', 'Classes are 30 minutes.'),
       ('Do I have to weigh in?', "Yes. New members weigh in weekly. As you meet your goals, you're rewarded and weigh in less often."),
       ('Is there a program without weigh-ins?', "NuLife TV, NuLife Live and drop-in classes don't require weigh-ins."),
       ('Do I have to be a member to take cycling?', 'No. Non-members can book a cycling class for $15 or get the unlimited cycling package for $70 a month.'),
       ('Can kids join?', 'Children can join from age 9.'),
       ('How do I book a class?', 'Download the NuLife app or use the member portal to book classes, check in by scanning your phone and update your profile.'),
       ('What is the no-show fee?', "Class sizes are limited. If you don't cancel at least one hour before class, there is a $5 no-show fee.")]
for i, (q, a) in enumerate(FAQ, 1):
    w(f'faqs/{slug(q)[:60]}.json', {'question': q, 'answer': a, 'order': i})

# ---------- SEO for fixed pages (copied from the live site) ----------
FIX = {'home': '/', 'about-us': '/about-us', 'contact-us': '/contact-us', 'faq': '/faq', 'membership-options': '/membership-options', 'schedules': '/schedules',
       'fitness-classes-cleveland': '/fitness-classes-cleveland', 'challenges': '/challenges', 'join-nulife': '/join-nulife', 'personal-training': '/personal-training',
       'gym-rules': '/gym-rules', 'special-events': '/special-events', 'shop': '/shop', 'coaches': None, 'programs': None, 'blog': None}
EXTRA = {
    'personal-training': ('Personal Training | NuLife Fitness Camp', 'One-on-one personal training, nutrition and wellness coaching with NuLife coaches on Waterloo Road in Cleveland.'),
    'gym-rules': ('Gym Rules | NuLife Fitness Camp', 'NuLife Fitness Camp gym rules and code of conduct for a safe, respectful and results-focused training space.'),
    'special-events': ('Special Events | NuLife Fitness Camp', 'Community events at NuLife Fitness Camp in Cleveland: anniversaries, vegan brunches, workshops and homecoming weekends.'),
    'coaches': ('Our Coaches | NuLife Fitness Camp', 'Meet the NuLife Fitness Camp coaching team in Cleveland: bootcamp, strength, hip hop cycling and step coaches.'),
    'programs': ('Programs | NuLife Fitness Camp', 'Bootcamp, strength training, hip hop cycling, Burn Zone, livestream classes, 3D body scans and 24/7 gym access at NuLife in Cleveland.'),
    'blog': ('News & Blog | NuLife Fitness Camp', 'News, announcements and fitness tips from NuLife Fitness Camp in Cleveland.'),
}
for k, path in FIX.items():
    s = seo_for(path) if path else {'title': '', 'description': '', 'jsonld': ''}
    if k in EXTRA:
        s['title'], s['description'] = (s['title'] or EXTRA[k][0]), (s['description'] or EXTRA[k][1])
    w(f'seo/{k}.json', {'page': k, **s})


# ---------- generic pages (Markdoc) ----------
def page(sl, fm, body):
    p = os.path.join(C, 'pages', sl + '.mdoc')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    import yaml  # noqa
    with open(p, 'w') as f:
        f.write('---\n' + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + '---\n' + body.strip() + '\n')


page('28-day-transformation-challenge', {
    'title': '28 Day Challenge', 'crumb': 'Fitness challenge', 'heroImage': '/img/ch-team.webp',
    'intro': "Our fitness challenges give you a clear plan, real accountability and the structure most people are missing. Whether you're just starting out or trying to break through a plateau, this is where real progress happens.",
    'buttons': [{'label': 'Challenge registration', 'url': 'https://form.jotform.com/nulifeadmin/dec26-nulife-28-day-team'},
                {'label': '28 Day challenge fee', 'url': 'https://form.jotform.com/nulifeadmin/nulife-28-day-challenge-fee'},
                {'label': 'Upload your photos', 'url': WIX + '/28-day-upload'}],
    'showCta': True, 'seo': seo_for('/28-day-transformation-challenge')},
    """
## A program built for results

**How it works**

- Sign up for the challenge
- Follow your structured program
- Stay accountable with coaching
- Track your progress
- See real results

**Guided success**

- Guided workouts
- Accountability from coaches
- Progress tracking + body scan insights
- Support from the NuLife community

**Is this right for you?**

- You want to lose weight and feel better
- You need structure and accountability
- You've struggled staying consistent
- You're ready to commit to change
""")
page('60-day-transformation-challenge', {
    'title': '60 Day Challenge', 'crumb': 'Fitness challenge', 'heroImage': '/img/ch-sept.webp',
    'intro': 'Sixty days of structure, coaching and accountability to build habits that last. Train in the gym or at home.',
    'buttons': [{'label': 'Challenge registration', 'url': 'https://form.jotform.com/nulifeadmin/-jan26-60-day-challenge'},
                {'label': '60 Day challenge fee', 'url': 'https://form.jotform.com/nulifeadmin/nulife-60-day-challenge-fee'},
                {'label': 'Upload your photos', 'url': WIX + '/60-day-upload'}],
    'showCta': True, 'seo': seo_for('/60-day-transformation-challenge', desc='The NuLife 60 Day Transformation Challenge in Cleveland: a structured program with coaching, accountability and progress tracking.')},
    """
## How it works

- Register and pay the challenge fee
- Follow your structured program in the gym or at home
- Upload your progress photos each week
- Stay accountable with your coaches and the NuLife community
""")
page('free-day-pass', {
    'title': 'Free Day Pass', 'crumb': 'Try NuLife', 'heroImage': '/img/nulife2.webp',
    'intro': 'Experience multiple group fitness classes in one day, on us.',
    'buttons': [{'label': 'Get my free day pass', 'url': GM + '/signup/details/22a568d5bbafd4c02668d4231ea0f4c4'}],
    'showCta': False, 'seo': {'title': 'Free Day Pass | NuLife Fitness Camp', 'description': 'Try NuLife Fitness Camp in Cleveland free for a day: take multiple group fitness classes and meet the coaches.', 'jsonld': ''}},
    """
New to NuLife? Claim a free day pass, come in for as many group classes as you like that day, and see why members stay.
""")
print('seeded')
