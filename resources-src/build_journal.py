import pathlib
here=pathlib.Path(__file__).parent
YT="https://www.youtube.com/@RhodenMinistries"
P=[]
P.append('''<section class="page cover"><div class="frame"><p class="eyebrow">Rhoden Ministries</p><h1 class="j">Monthly<br>Faith Journal</h1><div class="rule"></div>
<p class="sub">Scripture · Prayer · Reflection · Gratitude</p><p class="dates">Month of ______________ &nbsp; Year ________</p><p class="author">Rev. Carlton A. Rhoden</p></div></section>''')
P.append(f'''<section class="page intro"><p class="eyebrow">Welcome</p><h2>A Month With God</h2><div class="rule left"></div>
<p>Spiritual growth rarely happens by accident. It grows in small, steady habits: opening the Scriptures, bringing our needs to God, noticing his work and giving thanks. This journal gives you a simple shape for one month at a time. Print a fresh copy at the start of every month.</p>
<h3>What's inside</h3>
<ul><li><b>Month at a Glance.</b> Mark each day you read Scripture and spend time in prayer, and write down a verse to carry through the month.</li>
<li><b>Prayer List.</b> Record what you are praying for, and come back to write how God answered.</li>
<li><b>Weekly Scripture Reflections.</b> Four pages, one per week: read a passage, write what it says and what it means, and decide how you will live it.</li>
<li><b>Monthly Review.</b> Look back on where you saw God, list your gratitude and set your focus for next month.</li></ul>
<p>Not sure where to begin reading? Try one chapter of a Gospel each day, or a psalm each morning. Steady beats perfect.</p>
<p class="sign">Growing with you,<br><span>Rev. Carlton A. Rhoden</span></p>
<div class="yt"><div class="qr" data-url="{YT}"></div><div><p class="yt-h">Keep growing with us on YouTube</p><p>Sermons, sermon clips and the <i>Rebuilding the Walls</i> series on Nehemiah. Scan the code or visit <b>youtube.com/@RhodenMinistries</b> and subscribe.</p></div></div>
<p class="fine">© 2026 Rhoden Ministries · rhodenministries.org · Free to print and share; please do not sell.</p></section>''')
cells="".join('<div class="cell"><span class="n"></span><span class="ck">S</span><span class="ck">P</span></div>' for _ in range(35))
P.append(f'''<section class="page jp"><p class="eyebrow">Month at a Glance</p><h2>Month of ________________</h2><div class="rule left"></div>
<p class="hint">Write the dates in each box. Check <b>S</b> when you read Scripture and <b>P</b> when you pray.</p>
<div class="cal"><div class="dow">Sun</div><div class="dow">Mon</div><div class="dow">Tue</div><div class="dow">Wed</div><div class="dow">Thu</div><div class="dow">Fri</div><div class="dow">Sat</div>{cells}</div>
<div class="box grow"><p class="label">My verse for this month</p><div class="fill"></div></div>
<footer>Monthly Faith Journal · Rhoden Ministries <span>youtube.com/@RhodenMinistries</span></footer></section>''')
rows="".join('<tr><td></td><td></td><td></td></tr>' for _ in range(20))
P.append(f'''<section class="page jp"><p class="eyebrow">Prayer List</p><h2>Bring It to God</h2><div class="rule left"></div>
<p class="hint">“In nothing be anxious, but in everything, by prayer and petition with thanksgiving, let your requests be made known to God.” Philippians 4:6 (WEB)</p>
<table class="pt"><thead><tr><th style="width:15%">Date</th><th style="width:50%">I'm praying for…</th><th>How God answered</th></tr></thead><tbody>{rows}</tbody></table>
<footer>Monthly Faith Journal · Rhoden Ministries <span>youtube.com/@RhodenMinistries</span></footer></section>''')
for w in range(1,5):
    P.append(f'''<section class="page jp"><p class="eyebrow">Week {w} · Scripture Reflection</p><h2>Read · Reflect · Respond</h2><div class="rule left"></div>
<div class="meta"><span>Dates: ____________________</span><span>Passage: ______________________________</span></div>
<div class="box" style="flex:1.1"><p class="label">What does it say?</p><p class="q2">Write a verse or summarize the passage in your own words.</p><div class="fill"></div></div>
<div class="box"><p class="label">What does it mean?</p><p class="q2">What does this teach me about God, about people, about life with him?</p><div class="fill"></div></div>
<div class="box"><p class="label">How will I live it?</p><p class="q2">One specific step I will take this week.</p><div class="fill"></div></div>
<div class="box" style="flex:.7"><p class="label">My prayer</p><div class="fill"></div></div>
<footer>Monthly Faith Journal · Rhoden Ministries <span>youtube.com/@RhodenMinistries</span></footer></section>''')
grat="".join(f'<li><span>{i}</span><i></i></li>' for i in range(1,11))
P.append(f'''<section class="page jp"><p class="eyebrow">Monthly Review</p><h2>Looking Back, Looking Ahead</h2><div class="rule left"></div>
<div class="box"><p class="label">Where did I see God at work this month?</p><div class="fill"></div></div>
<div class="two"><div class="box"><p class="label">Ten things I'm grateful for</p><ol class="grat">{grat}</ol></div>
<div class="box"><p class="label">Answered prayers</p><div class="fill"></div></div></div>
<div class="box"><p class="label">My focus for next month</p><p class="q2">A habit to grow, a book of the Bible to read, a person to encourage.</p><div class="fill"></div></div>
<footer>Monthly Faith Journal · Rhoden Ministries <span>youtube.com/@RhodenMinistries</span></footer></section>''')
P.append(f'''<section class="page cover back"><div class="frame"><p class="eyebrow">Keep Going</p><h2>“This I recall to my mind; therefore I have hope.”</h2><p class="sub">Lamentations 3:21 (WEB)</p><div class="rule"></div>
<p class="sub small">Print a fresh copy each month, and keep growing with us every week on YouTube.</p><div class="qr big" data-url="{YT}"></div><p class="dates">youtube.com/@RhodenMinistries</p><p class="author">rhodenministries.org</p></div></section>''')
css=open(here/"print.css").read()+'''
.cover h1.j { font-size: 46pt; line-height: 1.1; }
.jp { display: flex; flex-direction: column; } .jp > * { flex-shrink: 0; }
.hint { font-style: italic; color: var(--muted); font-size: 11.5pt; }
.cal { display: grid; grid-template-columns: repeat(7, 1fr); border-top: 1px solid rgba(168,130,61,.5); border-left: 1px solid rgba(168,130,61,.5); margin-bottom: .2in; }
.dow { font: 600 7.5pt/1 Montserrat, sans-serif; letter-spacing: .16em; text-transform: uppercase; text-align: center; padding: .08in 0; background: var(--navy); color: var(--gold); border-right: 1px solid rgba(168,130,61,.5); }
.cell { height: .95in; border-right: 1px solid rgba(168,130,61,.5); border-bottom: 1px solid rgba(168,130,61,.5); background: #fff; position: relative; }
.ck { position: absolute; bottom: 5px; width: 15px; height: 15px; border: 1px solid var(--goldd); font: 600 6.5pt/14px Montserrat, sans-serif; text-align: center; color: var(--goldd); }
.ck:nth-of-type(2) { left: 5px; } .ck:nth-of-type(3) { left: 24px; }
.box { flex: 1; display: flex; flex-direction: column; background: #fff; border: 1px solid rgba(168,130,61,.3); border-radius: 4px; padding: .12in .18in; margin-bottom: .14in; flex-shrink: 1 !important; min-height: 0; }
.box .fill { flex: 1; background-image: linear-gradient(to bottom, transparent calc(100% - 1px), rgba(91,100,117,.3) calc(100% - 1px)); background-size: 100% .32in; background-repeat: repeat-y; }
.q2 { font-style: italic; color: var(--muted); font-size: 10.5pt; margin: 0 0 .1em; }
.meta { display: flex; justify-content: space-between; font-size: 11pt; margin-bottom: .14in; }
.pt { width: 100%; border-collapse: collapse; background: #fff; }
.pt th { font: 600 7.5pt/1 Montserrat, sans-serif; letter-spacing: .14em; text-transform: uppercase; text-align: left; background: var(--navy); color: var(--gold); padding: .09in .1in; }
.pt td { height: .36in; border: 1px solid rgba(168,130,61,.35); }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: .14in; flex: 1.4; flex-shrink: 1 !important; min-height: 0; } .two .box { margin-bottom: .14in; }
.grat { list-style: none; padding: 0; margin: 0; flex: 1; display: flex; flex-direction: column; justify-content: space-around; }
.grat li { display: flex; align-items: flex-end; gap: 8px; } .grat span { font: 600 8pt Montserrat, sans-serif; color: var(--goldd); width: 14px; } .grat i { flex: 1; border-bottom: 1px solid rgba(91,100,117,.3); height: 1.2em; }
.jp footer { position: absolute; left: .85in; right: .85in; bottom: .4in; display: flex; justify-content: space-between; font: 500 7pt/1 Montserrat, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }
.jp { padding-bottom: .8in; }
'''
doc=f'''<!doctype html><html><head><meta charset="utf-8"><title>Monthly Faith Journal</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>{css}</style><script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script></head><body>{"".join(P)}
<script>document.querySelectorAll('.qr').forEach(el=>{{const q=qrcode(0,'M');q.addData(el.dataset.url);q.make();el.innerHTML=q.createSvgTag({{cellSize:4,margin:0,scalable:true}});}});</script></body></html>'''
(here/"journal.html").write_text(doc)
