import re,json,html,subprocess,sys
paths=['/','/about-us','/contact-us','/faq','/membership-options','/schedules','/fitness-classes-cleveland','/bootcamp-classes-cleveland','/indoor-cycling-cleveland','/strength-training-cleveland','/24-hour-gym-cleveland','/online-fitness-classes','/challenges','/28-day-transformation-challenge','/60-day-transformation-challenge','/burn-zone','/3d-body-scan','/join-nulife','/personal-training','/free-day-pass','/gym-rules','/special-events','/shop','/privacy-policy','/website-terms-conditions','/blog']
out={}
for p in paths:
    h=subprocess.run(['curl','-s','-m','30','https://www.nulifefitnesscamp.com'+p],capture_output=True,text=True).stdout
    g=lambda r: (re.search(r,h,re.S) or [None,''])[1]
    title=html.unescape(g(r'<title>(.*?)</title>')).strip()
    desc=html.unescape(g(r'<meta name="description" content="([^"]*)"'))
    ogi=g(r'<meta property="og:image" content="([^"]*)"')
    lds=[]
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S):
        try: lds.append(json.loads(m.group(1)))
        except Exception: pass
    body=re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>','',h)
    main=re.search(r'(?s)<main.*?</main>',body)
    txt=html.unescape(re.sub(r'<[^>]+>','\n',main.group(0) if main else body))
    txt='\n'.join(l.strip() for l in txt.split('\n') if l.strip())
    out[p]={'title':title,'description':desc,'ogImage':ogi,'jsonld':lds,'text':txt[:12000]}
    print(p,'|',title[:70],'| desc',len(desc),'| ld',len(lds),'| text',len(txt))
json.dump(out,open('scripts/live_pages.json','w'),indent=1,ensure_ascii=False)
