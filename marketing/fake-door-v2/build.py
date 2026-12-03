import os
SITE='loveth-7pe.pages.dev'
HERO={'a':("Fights don't happen in a therapist's office.","They happen at 11pm. Loveth is there for both of you: calm it tonight, repair it together, then stop it coming back."),
      'b':("Same fight, new day?","Loveth helps you both stop having it: calm it tonight, repair it together, then one small habit each until it's gone.")}
HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Stop having the same fight. Calm it tonight, repair it together, then one small habit each until it's gone.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&family=Inter:wght@400;500;600;700&display=swap">
<style>
:root{{--cream:#FBF5EE;--ink:#1D1A2B;--muted:#4A4458;--soft:#5E586B;--coral:#F26A4B;--lilac:#9C8CF0;--sage:#3F7A5E;--coral-t:#FDE3D9;--lilac-t:#E7E2FD;--sage-t:#DCEFE4;--line:#E2D8CC}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--cream);color:var(--ink);font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:var(--ink)}}
.wrap{{max-width:480px;margin:0 auto;padding:0 22px}}
h1,h2,.display{{font-family:'Bricolage Grotesque',Inter,sans-serif;letter-spacing:-.03em}}
h1{{font-weight:800;font-size:44px;line-height:.98;margin:28px 0 0}}
h2{{font-weight:800;font-size:28px;line-height:1.02;margin:0}}
p{{line-height:1.5}}
.lead{{font-size:18px;color:var(--muted);margin:14px 0 0}}
.btn{{display:flex;align-items:center;justify-content:center;height:58px;border-radius:18px;background:var(--ink);color:var(--cream);font-weight:700;font-size:17px;text-decoration:none;border:0;width:100%;cursor:pointer;font-family:inherit}}
.small{{font-size:13px;color:var(--soft);text-align:center;margin:8px 0 0}}
section{{padding:44px 0 0}}
.card{{border-radius:22px;padding:18px;background:#fff}}
.logo{{display:flex;align-items:center;gap:10px;padding-top:18px}}
.dots{{position:relative;width:40px;height:28px}}.dots i{{position:absolute;top:0;width:28px;height:28px;border-radius:14px}}
.lock{{margin-top:26px;border-radius:26px;padding:22px 14px;background:#2d2a5c;background-image:radial-gradient(circle at 22% 18%,#e2987f 0,transparent 55%),radial-gradient(circle at 88% 45%,#9a5688 0,transparent 55%);color:#fff}}
.notif{{display:flex;gap:10px;align-items:center;padding:11px 13px;border-radius:20px;background:rgba(245,245,247,.68);backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);color:var(--ink);margin-top:8px;font-size:14px;line-height:1.28}}
.app{{width:38px;height:38px;border-radius:9px;flex-shrink:0;display:flex;align-items:center;justify-content:center}}
.steps{{display:flex;flex-direction:column;gap:12px;margin-top:18px}}
.step{{display:flex;gap:14px;align-items:flex-start}}
.num{{width:32px;height:32px;border-radius:16px;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0}}
.pain{{display:flex;flex-direction:column;gap:8px;margin-top:16px}}
.pain div{{padding:14px 16px;border-radius:16px;background:var(--coral-t);font-weight:600}}
.tl{{display:flex;gap:12px}}.tl .rail{{display:flex;flex-direction:column;align-items:center}}.tl .dot{{width:14px;height:14px;border-radius:7px}}.tl .bar{{width:2px;flex:1;background:#EDE4DA}}
.faq p.q{{font-weight:700;margin:0}}.faq p.a{{margin:4px 0 0;color:var(--muted)}}
footer{{margin-top:40px;padding:22px 0 40px;border-top:1px solid var(--line);font-size:13px;color:var(--soft)}}
input[type=email]{{width:100%;height:56px;border-radius:16px;border:1.5px solid var(--ink);padding:0 16px;font:500 17px Inter,sans-serif;background:#fff;color:var(--ink)}}
</style>
<!-- Cookieless page counts: Cloudflare Web Analytics is switched on in the Cloudflare dashboard, no code needed here. -->
</head>
<body>
<div class="wrap">
<div class="logo"><span class="dots"><i style="left:0;background:var(--coral)"></i><i style="left:12px;background:var(--lilac);mix-blend-mode:multiply"></i></span><span class="display" style="font-weight:800;font-size:22px">loveth</span></div>
'''
FOOT='''<footer>
<p style="margin:0">A self-help tool, not therapy. If you ever feel unsafe, call 0808 2000 247 (National Domestic Abuse Helpline).</p>
<p style="margin:10px 0 0"><a href="/privacy.html">Privacy</a> · © Loveth</p>
</footer>
</div>
</body>
</html>
'''
HOOK={'a':("Fights don't happen in a therapist's office. They happen at 11pm.","Let's find your pattern. 2 minutes."),
      'b':("Same fight, new day?","Let's find your pattern. 2 minutes.")}
import json
FORM='''<form action="/api/join" method="POST" style="margin-top:14px;display:flex;flex-direction:column;gap:10px">
<input id="email" type="email" name="email" required autocomplete="email" inputmode="email" placeholder="Your email" aria-label="Email">
<input type="hidden" name="ad" value="{v}">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<button class="btn" type="submit">Save my place</button>
<p class="small" style="text-align:left">Only about Loveth opening. <a href="/privacy.html">Privacy</a></p>
</form>'''
def thanks(v):
    return HEAD.format(title="You're first in line · Loveth")+f'''<h1>You're first in line</h1>
<p class="lead">Loveth isn't open yet, and you haven't been charged.</p>
<div class="card" style="margin-top:22px">
<p style="margin:0;font-weight:700;font-size:17px">Leave your email. Your first month is free when we open.</p>
'''+FORM.replace('{v}',v)+f'''
</div>
'''+FOOT

def done(v):
    return HEAD.format(title="You're on the list · Loveth")+'''<h1>You're on the list</h1>
<p class="lead">We'll email you when Loveth opens. Your first month is free.</p>
'''+FOOT

PRIV=HEAD.format(title='Privacy · Loveth')+'''<h1 style="font-size:36px">Privacy</h1>
<p class="lead">This page is a preview of Loveth, which isn't open yet.</p>
<p><b>What we collect:</b> your email address, only if you give it to us, and anonymous page counts (Cloudflare Web Analytics, which uses no cookies).</p>
<p><b>Why:</b> to tell you when Loveth opens, and to see which of our ads people find useful.</p>
<p><b>Who sees it:</b> only us. Emails are stored in our own Cloudflare account. We never sell or share them.</p>
<p><b>Your rights:</b> email chubyilo92@gmail.com and we'll delete your details.</p>
'''+FOOT

QUIZ=open('quiz_tpl.html').read(); LAND=open('landing_tpl.html').read(); PLAN=open('plan_tpl.html').read(); PAY=open('pay_tpl.html').read()
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def quiz(v):
    b,sp=HOOK[v]; hook='<div class="hook"><b>'+esc(b)+'</b><span>'+esc(sp)+'</span></div>'
    return HEAD.format(title='Find your fight pattern · Loveth')+QUIZ.replace('{{HOOK}}',json.dumps(hook))+FOOT
LANDCOPY={'a':("Fights don't happen in a therapist's office. They happen at 11pm.","Loveth is there for both of you. We want you to try it free before you commit."),
          'b':("Same fight, new day?","Loveth helps you both stop having it. We want you to try it free before you commit.")}
def landing(v):
    h,l=LANDCOPY[v]
    return HEAD.format(title='Loveth: stop having the same fight')+LAND.replace('{{H1}}',esc(h)).replace('{{LEAD}}',esc(l))+FOOT
def plan(v): return HEAD.format(title='Your pattern · Loveth')+PLAN+FOOT
def pay(v): return HEAD.format(title='Try Loveth free · Loveth')+PAY+FOOT
def old(v): return '<!doctype html><meta http-equiv="refresh" content="0; url=./">'
import os
for v in 'ab':
    for name,fn in (('index.html',landing),('quiz.html',quiz),('plan.html',plan),('pay.html',pay),('thanks.html',thanks),('done.html',done)):
        open(f'site/{v}/{name}','w').write(fn(v))
open('site/privacy.html','w').write(PRIV)
import shutil
shutil.copy('worker.js','site/_worker.js')
for f in ('img-listen.webp','img-pick.webp'): shutil.copy('img/'+f,'site/'+f)
open('site/index.html','w').write('<!doctype html><meta http-equiv="refresh" content="0; url=/b/">')
print('built')
