from flask import Flask, Response, abort
from html import escape
@app.route('/robots.txt')
def robots():
    return Response(
        'User-agent: *\nAllow: /\nSitemap: https://dopil-khan-world.onrender.com/sitemap.xml\n',
        mimetype='text/plain'
    )

app = Flask(__name__)
PAGES = {
    "kingdom": ("قلمرو", "قلمرو افسانه‌ای دوپیل خان کبیر؛ سرزمینی از داستان، شکوه و خلاقیت.", "🏰"),
    "khan": ("خان کبیر", "دوپیل خان کبیر؛ آفریننده این جهان خیالی و شاهکار آن.", "👑"),
    "chronicles": ("سالنامه", "روایت‌ها، فصل‌ها و رویدادهای تاریخ دنیای دوپیل خان.", "📜"),
    "gallery": ("گالری سلطنتی", "نمادها، آثار و تصاویر قلمرو دوپیل خان کبیر.", "🖼️"),
    "council": ("شورای بزرگ", "ایده‌ها و نقشه‌های آینده برای گسترش این جهان.", "⚜️"),
}
NAV = [("kingdom","قلمرو"),("khan","خان کبیر"),("chronicles","سالنامه"),("gallery","گالری"),("council","شورا")]
STYLE = '''*{box-sizing:border-box}body{margin:0;background:#0b0d12;color:#eee9df;font-family:Tahoma,Arial,sans-serif;direction:rtl}a{color:inherit;text-decoration:none}.top{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:20px 6%;border-bottom:1px solid #292a31;background:#101219;position:sticky;top:0}.brand{color:#d7b56d;font-weight:bold;font-size:20px}.nav{display:flex;gap:15px;flex-wrap:wrap}.nav a{color:#c8c4bb;font-size:14px}.nav a:hover{color:#e0bd76}.hero{padding:85px 6% 70px;text-align:center;background:radial-gradient(ellipse at center,#262018 0%,#111219 65%)}.eyebrow{color:#c5a45e;letter-spacing:2px}.hero h1{font-size:clamp(36px,8vw,68px);margin:12px 0;color:#e4c47c}.hero h2{font-weight:400;font-size:clamp(20px,4vw,30px)}.lead{color:#c9c4ba;line-height:2;max-width:700px;margin:22px auto}.btn{display:inline-block;border:1px solid #b79451;padding:12px 24px;border-radius:8px;color:#e0bd76;margin-top:12px}.section{padding:45px 6%;max-width:1200px;margin:auto}.section h2{text-align:center;color:#e0bd76}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:28px}.card{border:1px solid #34313a;background:#15161d;border-radius:14px;padding:22px;transition:.2s}.card:hover{transform:translateY(-3px);border-color:#a88a4f}.card span{font-size:28px}.card h3{color:#e0bd76}.card p{color:#c2bdb5;line-height:1.9}.quote{text-align:center;padding:40px 5%;background:#15141a;color:#c7bda8;line-height:2}.footer{text-align:center;padding:25px;border-top:1px solid #292a31;color:#8f8b83;font-size:13px}.pagehero{min-height:50vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:40px 6%;background:radial-gradient(ellipse,#292219,#111219)}.pagehero .symbol{font-size:54px}.pagehero h1{color:#e0bd76;font-size:42px}.pagehero p{max-width:700px;line-height:2;color:#c7c1b6}@media(max-width:650px){.top{align-items:flex-start;flex-direction:column}.nav{gap:10px}.hero{padding-top:55px}}'''

def layout(title, description, body):
    nav=''.join(f'<a href="/{p}">{escape(label)}</a>' for p,label in NAV)
    verification='<meta name="google-site-verification" content="xvKbntYYIYMf_RQCJT-gEIx-0a_EXuIsnCl_6uDkQyg">'
    return f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | دوپیل خان کبیر</title><meta name="description" content="{escape(description)}">{verification}<meta name="robots" content="index,follow"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:locale" content="fa_IR"><style>{STYLE}</style></head><body><header class="top"><a class="brand" href="/">دوپیل خان کبیر</a><nav class="nav"><a href="/">خانه</a>{nav}</nav></header>{body}<footer class="footer">دوپیل خان کبیر — آفریننده یک شاهکار</footer></body></html>'''

@app.route('/')
def home():
    cards=''.join(f'<a class="card" href="/{slug}"><span>{symbol}</span><h3>{escape(title)}</h3><p>{escape(desc)}</p></a>' for slug,(title,desc,symbol) in PAGES.items())
    body=f'''<main><section class="hero"><p class="eyebrow">قلمرو افسانه‌ای</p><h1>دوپیل خان کبیر</h1><h2>آفریننده یک شاهکار</h2><p class="lead">سرزمینی فراتر از زمان؛ قلمرویی از داستان، شکوه، افسانه و خلاقیت.</p><a class="btn" href="#world">ورود به قلمرو</a></section><section id="world" class="section"><p class="eyebrow" style="text-align:center">دنیای دوپیل خان</p><h2>بخش‌های قلمرو</h2><div class="cards">{cards}</div></section><section class="quote"><h2>هر افسانه، با یک ایده آغاز می‌شود.</h2><p>این جهان در حال ساخته‌شدن است؛ فصل‌های تازه در راه‌اند.</p></section></main>'''
    return layout('دنیای دوپیل خان کبیر','به دنیای دوپیل خان کبیر خوش آمدید؛ قلمرویی خیالی از داستان، تاریخ، شکوه و خلاقیت.',body)

@app.route('/<slug>')
def page(slug):
    if slug not in PAGES: abort(404)
    title,desc,symbol=PAGES[slug]
    body=f'<main><section class="pagehero"><div class="symbol">{symbol}</div><p class="eyebrow">دنیای دوپیل خان کبیر</p><h1>{escape(title)}</h1><p>{escape(desc)}</p><a class="btn" href="/">بازگشت به خانه</a></section><section class="section"><h2>این بخش در حال گسترش است</h2><p style="text-align:center;line-height:2;color:#c2bdb5">جزئیات و روایت‌های تازه به‌زودی در این قلمرو افزوده خواهند شد.</p></section></main>'
    return layout(title,desc,body)

@app.route('/robots.txt')
def robots():
    return Response('User-agent: *\nAllow: /\n',mimetype='text/plain')

@app.route('/sitemap.xml')
def sitemap():
    base='https://dopil-khan-world.onrender.com'
    links=[base+'/']+[base+'/'+p for p in PAGES]
    xml='<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in links)+'</urlset>'
    return Response(xml,mimetype='application/xml')

@app.errorhandler(404)
def not_found(_):
    return layout('صفحه پیدا نشد','صفحه مورد نظر پیدا نشد.', '<main class="pagehero"><h1>۴۰۴ — صفحه پیدا نشد</h1><a class="btn" href="/">بازگشت به خانه</a></main>'),404

if __name__=='__main__':
    import os
    app.run(host='0.0.0.0',port=int(os.environ.get('PORT',5000)))
