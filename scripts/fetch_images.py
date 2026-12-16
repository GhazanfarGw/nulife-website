import subprocess,io,re,sys,os
from PIL import Image
M={'logo':'fd3c8b_f0e85b7f309e469383929ef169c10c6c~mv2.png','banner':'fd3c8b_6b3311caabd44b31b9865eea50a86009~mv2.jpg','hero-poster':'fd3c8b_6b3311caabd44b31b9865eea50a86009~mv2.jpg','look-poster':'fd3c8b_dd04444218e24c6688f406cc782faf28~mv2.png','strength':'fd3c8b_d313b52d371142d295d7d846b4ac18e5~mv2.jpg','nucamp-home':'fd3c8b_92df110983c34b5c9e237805ffff3f59~mv2.jpg','livestream':'fd3c8b_45086eb901e844cc9da6c84ee3ea90c9~mv2.jpg','livestream1':'fd3c8b_b831bb73219444988fb3bd0805832fa4~mv2.png','livestream2':'fd3c8b_a1a33e35070d4071a664dc73f1fd9db5~mv2.jpg','strength-svc':'fd3c8b_6e11bef43ad34d10b77f6791b4b3655a~mv2.jpg','cycling':'fd3c8b_dc009be16a4849d791b2de4ca7bcc7a5~mv2.jpg','nulife2169':'fd3c8b_dd94248bd54240ad81bda711ddb8c4de~mv2.jpg','trainers2':'fd3c8b_4e0542bd023844b3be76a0041ff1b20a~mv2.jpg','c-miesha':'fd3c8b_75f61962d6d74e2e876023f775eac13e~mv2.png','c-trainer8':'fd3c8b_31f65460b17f4780b2fdf6bb8efec1d0~mv2.png','c-javon':'fd3c8b_f479a99bfde64ec7828782fb7cf58ad7~mv2.png','c-arvell':'fd3c8b_2714c917d0ea4ea7904f4edd58b774e7~mv2.png','c-shenita':'fd3c8b_ac61f7f9ce72473b809b9144767091ab~mv2.png','c-jarrett':'fd3c8b_229a31ef4cae4994854eca943203b90a~mv2.png','c-kianna':'fd3c8b_f7a7f5f07a53448ab2e25aebbd58de0a~mv2.png','c-lo':'fd3c8b_893b493ac2d341dfad7667ceaf92c8c0~mv2.png','c-ari':'fd3c8b_5ae663822fa34612a8fa3c1dfe071e35~mv2.png','dsc0396':'fd3c8b_98a20bd261be47b2837e1413acd0670a~mv2.png','dsc0518':'fd3c8b_84b55881ee114557b7b15290fa3d5ab9~mv2.png','dsc0367':'fd3c8b_54f47e1bf2e04a10a684710a57d91fe7~mv2.png','nulife6':'fd3c8b_5224c3f57a814635bcdb77042adfb762~mv2.jpg','strength3':'fd3c8b_fc3700a814254bb0ac96436b08c98171~mv2.jpg','square-trainer':'fd3c8b_38460fe0b5aa4cc59041b348f780c35a~mv2.jpg','why':'fd3c8b_0fcf5cc6a7d94085b153ec318312d52d~mv2.png','r-kc':'a9e7fd_46f4bc57fec84872aa24a29a2c7037f9~mv2.jpg','r-titi':'9b3f8d_653d427fc2ed4f08a99c1e9a9d9c3d71~mv2.jpg','r-joi':'9b3f8d_5bc014a7a9ea4e4493cc5b68bbed12ff~mv2.jpg','r-frank':'9b3f8d_a1c62a15ceb04a38938b98cf53fd3f97~mv2.jpg','bz-person':'fd3c8b_12d32a5120154ef0836baf4944d48fa8~mv2.png','ch-team':'9b3f8d_bc9980c5e2d3465fab4059e814227058~mv2.jpeg','ch-sept':'9b3f8d_bfbd381859d04bbd9229f798ee3a8845~mv2.jpeg','ch-june':'9b3f8d_76c4654089a1447da58e530106193003~mv2.png','ch-march':'9b3f8d_0ba03d0e3b734faab77fe5b4c56ebe9a~mv2.png','ch-jan':'a9e7fd_3f5529c4ca164e4b827f70324d73952f~mv2.png','scan':'9b3f8d_baecc26cebb64aa78d25b475815a57de~mv2.png','nulife2':'fd3c8b_aae589ec482d484dad459de17d40f67c~mv2.jpg','cyc-2':'fd3c8b_02d7a09b902245d081b60a6df67a2d61~mv2.jpg','cyc-3':'fd3c8b_67b1f115164747f7b95c95d68d142f95~mv2.jpg'}
def get(url):
    return subprocess.run(['curl','-s','-m','60','-L',url],capture_output=True).stdout
def save(name,data,maxw=1600):
    im=Image.open(io.BytesIO(data)); im.load()
    if im.mode in ('P','LA'): im=im.convert('RGBA')
    if im.mode not in ('RGB','RGBA'): im=im.convert('RGB')
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    im.save(f'public/img/{name}.webp','WEBP',quality=80,method=4)
    return im.size
for n,mid in M.items():
    try:
        d=get(f'https://static.wixstatic.com/media/{mid}')
        print(n,save(n,d,600 if n.startswith('c-') or n=='logo' else 1600))
    except Exception as e: print('FAIL',n,e)
# products: og:image of product pages
P={'p-hoodie':'nulife-is-cleveland-hoodie','p-20yr':'nulife-20-year-anniversary-tee','p-est2006':'nulife-est-2006-shirt','p-tee':'nulife-basic-logo-tee','p-waist':'fupa-snatcher','p-towel':'nulife-rally-towel'}
for n,slug in P.items():
    h=get(f'https://www.nulifefitnesscamp.com/product-page/{slug}').decode('utf8','ignore')
    m=re.search(r'<meta property="og:image" content="([^"]+)"',h)
    if m:
        u=re.sub(r'/v1/.*','',m.group(1)); print(n,save(n,get(u),900))
    else: print('FAIL',n)
