from flask import Flask, render_template, url_for, Response

app = Flask(__name__)

PAGES = {
    "kingdom": {"title": "قلمرو", "description": "معرفی قلمرو افسانه‌ای دوپیل خان کبیر و بخش‌های دنیای او."},
    "khan": {"title": "خان کبیر", "description": "داستان و معرفی دوپیل خان کبیر، آفریننده دنیای افسانه‌ای."},
    "chronicles": {"title": "سالنامه", "description": "روایت‌ها، رویدادها و تاریخچه دنیای دوپیل خان کبیر."},
    "gallery": {"title": "گالری سلطنتی", "description": "گالری نمادها، آثار و تصاویر قلمرو دوپیل خان کبیر."},
    "council": {"title": "شورای بزرگ", "description": "بخش شورای بزرگ و ایده‌های آینده دنیای دوپیل خان کبیر."},
}


@app.route("/")
def home():
    return render_template("index.html", page_title="دنیای دوپیل خان کبیر", meta_description="به دنیای دوپیل خان کبیر خوش آمدید؛ قلمرویی خیالی از داستان، تاریخ، شکوه و خلاقیت.")


@app.route("/<page>")
def page(page):
    if page not in PAGES:
        return render_template("404.html"), 404
    data = PAGES[page]
    return render_template("page.html", page_key=page, page_title=data["title"], meta_description=data["description"], page_description=data["description"])


@app.route("/robots.txt")
def robots():
    body = f"User-agent: *\nAllow: /\nSitemap: {url_for('sitemap', _external=True)}\n"
    return Response(body, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    urls = [url_for("home", _external=True)] + [url_for("page", page=p, _external=True) for p in PAGES]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        xml.append(f'<url><loc>{u}</loc></url>')
    xml.append('</urlset>')
    return Response("\n".join(xml), mimetype="application/xml")


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
