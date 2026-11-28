import json, html, subprocess, pathlib
here = pathlib.Path(__file__).parent
days = json.load(open(here/"advent-days.json"))
scr = json.load(open(here/"scripture-web.json"))
YT = "https://www.youtube.com/@RhodenMinistries"
import re
def e(t):
    t = re.sub(r'"(?=\w)', '\u201c', t); t = t.replace('"', '\u201d'); t = t.replace("'", "\u2019")
    return html.escape(t, quote=False)
weeks = {"Hope":("Week One","Hope","The first candle: hope in the God who keeps his promises."),
         "Peace":("Week Two","Peace","The second candle: the peace of God who comforts his people."),
         "Joy":("Week Three","Joy","The third candle: the joy that comes in the morning."),
         "Love":("Week Four","Love","The fourth candle: the love that came down at Christmas.")}
def scripture(p):
    out=[]; lastch=None
    for v in p["verses"]:
        t=e(v["t"]).replace("\n"," ")
        out.append(f'<sup>{v["v"]}</sup>{t}')
    return " ".join(out)
pages=[]
pages.append(f'''<section class="page cover">
<div class="frame"><p class="eyebrow">Rhoden Ministries · Advent 2026</p>
<h1>Watch<br><span>&amp;</span><br>Wait</h1><div class="rule"></div>
<p class="sub">A 26-Day Advent Devotional</p><p class="dates">November 29 – December 24</p>
<p class="author">Rev. Carlton A. Rhoden</p></div></section>''')
pages.append(f'''<section class="page intro"><p class="eyebrow">Welcome</p><h2>Before You Begin</h2><div class="rule left"></div>
<p>Advent is a season of holy waiting. For four weeks the church watches and prepares for the coming of Christ: remembering his birth in Bethlehem, welcoming him into our lives today, and looking with hope toward the day he will come again.</p>
<p>This devotional gives you one short reading for each day from the first Sunday of Advent to Christmas Eve. The readings follow the four Advent themes of hope, peace, joy and love, and most come from the Scripture readings the wider church hears in worship this season.</p>
<h3>How to use it</h3>
<ul><li><b>Read</b> the Scripture slowly, out loud if you can.</li><li><b>Reflect</b> on the short meditation.</li><li><b>Respond</b> to the question. There is room to write.</li><li><b>Pray</b> the closing prayer, then add your own words.</li></ul>
<p>You can use it alone, with your family at the dinner table, or with a small group. If you miss a day, simply pick up where you are. Grace is the point.</p>
<p class="sign">Watching and waiting with you,<br><span>Rev. Carlton A. Rhoden</span></p>
<div class="yt"><div class="qr" data-url="{YT}"></div><div><p class="yt-h">Keep growing with us on YouTube</p><p>Sermons, sermon clips and the <i>Rebuilding the Walls</i> series on Nehemiah. Scan the code or visit <b>youtube.com/@RhodenMinistries</b> and subscribe.</p></div></div>
<p class="fine">Scripture quotations are from the World English Bible (WEB), which is in the public domain. The WEB uses the divine name “Yahweh” where many translations print “the LORD.”<br>© 2026 Rhoden Ministries · rhodenministries.org · Free to share; please do not sell.</p></section>''')
cur=None
for i,(d,p) in enumerate(zip(days,scr)):
    w=d["week"]
    if w in weeks and w!=cur:
        a,b,c=weeks[w]
        pages.append(f'<section class="page week"><div class="frame"><p class="eyebrow">{a}</p><h1>{b}</h1><div class="rule"></div><p class="sub">{c}</p></div></section>')
    cur=w
    long = sum(len(v["t"]) for v in p["verses"]) > 800
    tag = "Christmas Eve" if w=="Christmas Eve" else f"Day {i+1} · {w}"
    pages.append(f'''<section class="page day{' long' if long else ''}"><header><p class="eyebrow">{tag}</p><p class="date">{e(d["date"])}</p></header>
<h2>{e(d["title"])}</h2><div class="rule left"></div>
<div class="scripture"><p class="ref">{e(p["ref"])}</p><p>{scripture(p)}</p></div>
<p class="reflect">{e(d["reflection"])}</p>
<div class="q"><p class="label">Reflect</p><p>{e(d["question"])}</p><div class="lines"><i></i><i></i><i></i></div></div>
<div class="prayer"><p class="label">Pray</p><p>{e(d["prayer"])}</p></div>
<div class="notes"><p class="label">My prayer &amp; notes</p><div class="fill"></div></div>
<footer>Watch &amp; Wait · Rhoden Ministries <span>youtube.com/@RhodenMinistries</span></footer></section>''')
pages.append(f'''<section class="page cover back"><div class="frame"><p class="eyebrow">Merry Christmas</p><h2>“Glory to God in the highest, on earth peace.”</h2><p class="sub">Luke 2:14</p><div class="rule"></div>
<p class="sub small">Thank you for walking through Advent with us. Keep the conversation going every week on YouTube.</p><div class="qr big" data-url="{YT}"></div><p class="dates">youtube.com/@RhodenMinistries</p><p class="author">rhodenministries.org</p></div></section>''')
css=open(here/"print.css").read()
doc=f'''<!doctype html><html><head><meta charset="utf-8"><title>Watch &amp; Wait: Advent Devotional</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>{css}</style><script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script></head><body>{"".join(pages)}
<script>document.querySelectorAll('.qr').forEach(el=>{{const q=qrcode(0,'M');q.addData(el.dataset.url);q.make();el.innerHTML=q.createSvgTag({{cellSize:4,margin:0,scalable:true}});}});</script></body></html>'''
out=here/"advent.html"; out.write_text(doc)
