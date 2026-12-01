import os
SITE='loveth-7pe.pages.dev'
FORMSPREE_ID=''  # set once the Formspree form exists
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
footer{{margin-top:48px;padding:22px 0 40px;border-top:1px solid var(--line);font-size:13px;color:var(--soft)}}
input[type=email]{{width:100%;height:56px;border-radius:16px;border:1.5px solid var(--ink);padding:0 16px;font:500 17px Inter,sans-serif;background:#fff;color:var(--ink)}}
</style>
<!-- Cookieless page counts: Cloudflare Web Analytics is switched on in the Cloudflare dashboard, no code needed here. -->
</head>
<body>
<div class="wrap">
<div class="logo"><span class="dots"><i style="left:0;background:var(--coral)"></i><i style="left:12px;background:var(--lilac);mix-blend-mode:multiply"></i></span><span class="display" style="font-weight:800;font-size:22px">loveth</span></div>
'''
FOOT='''<footer>
<p style="margin:0">Loveth uses ideas couples therapists teach, as a self-help tool. It isn't therapy or professional advice. If you ever feel unsafe, call the National Domestic Abuse Helpline on 0808 2000 247.</p>
<p style="margin:10px 0 0"><a href="/privacy.html">Privacy</a> · © Loveth</p>
</footer>
</div>
</body>
</html>
'''
def index(v):
    h1,lead=HERO[v]
    return HEAD.format(title='Loveth: stop having the same fight')+f'''<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="lock" aria-label="Example notifications on a phone lock screen">
<p style="margin:0;text-align:center;font-size:14px;font-weight:600;opacity:.85">Sunday 7 March</p>
<p class="display" style="margin:0;text-align:center;font-size:64px;font-weight:600;line-height:1">20:41</p>
<div class="notif"><span class="app" style="background:var(--ink)"><span class="dots" style="transform:scale(.6)"><i style="left:0;background:var(--coral)"></i><i style="left:12px;background:var(--lilac);mix-blend-mode:screen"></i></span></span><span><b>Loveth</b><br>Congratulations 🎉 You and Mark have stopped having the same fight.</span></div>
<div class="notif"><span class="app" style="background:linear-gradient(#65F47E,#0FC035)"></span><span><b>Mark</b><br>Dishes done. Film tonight? x</span></div>
</div>
<div style="margin-top:22px"><a class="btn" href="thanks.html">Start my 14 days free</a><p class="small">£0 today · then £49.99 a year · one plan covers you both</p></div>

<section>
<h2>Every fight costs more than the fight</h2>
<div class="pain"><div>Your mind races and you can't switch off</div><div>You sleep badly, or not at all</div><div>You're left not knowing where you stand</div><div>You move on, but it never really heals</div></div>
</section>

<section>
<h2>How it works</h2>
<div class="steps">
<div class="step"><span class="num" style="background:var(--lilac-t)">1</span><div><p style="margin:0;font-weight:700">Calm it tonight</p><p style="margin:4px 0 0;color:var(--muted)">A 20-minute pause, and a message that tells them you're coming back.</p></div></div>
<div class="step"><span class="num" style="background:var(--coral-t)">2</span><div><p style="margin:0;font-weight:700">Repair it, both sides</p><p style="margin:4px 0 0;color:var(--muted)">You each say what you felt and own one part. You see both sides at the same moment.</p></div></div>
<div class="step"><span class="num" style="background:var(--sage-t)">3</span><div><p style="margin:0;font-weight:700">One small habit each, every day</p><p style="margin:4px 0 0;color:var(--muted)">You pick one for each other, based on what you fight about and how. A 10-second check each night until the fight stops coming back.</p></div></div>
</div>
<p style="margin:18px 0 0;font-weight:600">Built for two. Your partner joins from a link, free, no app needed.</p>
</section>

<section>
<div class="card" style="border:2px solid var(--ink)">
<h2>Stop losing your nights to the same fight</h2>
<p style="margin:8px 0 0;color:var(--muted)">We want you to try it free before you commit.</p>
<div style="margin-top:16px">
<div class="tl"><div class="rail"><span class="dot" style="background:var(--coral)"></span><span class="bar"></span></div><div style="padding-bottom:12px"><b>Today</b><br><span style="color:var(--soft);font-size:14px">Everything unlocked. Nothing to pay.</span></div></div>
<div class="tl"><div class="rail"><span class="dot" style="background:var(--lilac)"></span><span class="bar"></span></div><div style="padding-bottom:12px"><b>Day 12</b><br><span style="color:var(--soft);font-size:14px">We remind you, and show you how heard you feel now.</span></div></div>
<div class="tl"><div class="rail"><span class="dot" style="background:var(--ink)"></span></div><div><b>Day 14</b><br><span style="color:var(--soft);font-size:14px">£49.99 a year starts. Cancel before and pay nothing.</span></div></div>
</div>
<div style="margin-top:18px"><a class="btn" href="thanks.html">Start my 14 days free</a><p class="small">One plan covers you both.</p></div>
</div>
</section>

<section class="faq">
<h2>Questions</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:16px">
<div><p class="q">Is this like couples therapy?</p><p class="a">It uses the same ideas couples therapists teach, in a few minutes a day, for the everyday fights most couples never take to a therapist. It isn't therapy and doesn't replace it.</p></div>
<div><p class="q">Does my partner need to download it?</p><p class="a">No. They can do their side from a link. Loveth works best with both of you.</p></div>
<div><p class="q">Is there a free version?</p><p class="a">Yes. Repairing a fight is free, twice a month. Stopping it coming back is Loveth Pro.</p></div>
</div>
</section>
'''+FOOT

FORM='''<form action="https://formspree.io/f/'''+'{fid}'+'''" method="POST" style="margin-top:14px;display:flex;flex-direction:column;gap:10px">
<label for="email" style="font-size:14px;font-weight:600">Email</label>
<input id="email" type="email" name="email" required autocomplete="email" placeholder="you@example.com">
<input type="hidden" name="ad" value="{v}">
<input type="hidden" name="_next" value="https://'''+SITE+'''/{v}/done.html">
<button class="btn" type="submit">Save my place</button>
<p class="small" style="text-align:left">We'll only email you about Loveth opening. <a href="/privacy.html">Privacy</a></p>
</form>'''.replace('{fid}',FORMSPREE_ID)
NOFORM='<p style="margin:12px 0 0;color:#4A4458">Email sign-up opens shortly. Thank you for your interest.</p>'
def thanks(v):
    return HEAD.format(title="You're first in line · Loveth")+f'''<h1>You're first in line</h1>
<p class="lead">Loveth isn't open yet. We're letting couples in in small groups so we can get it right. You haven't been charged anything.</p>
<div class="card" style="margin-top:22px">
<p style="margin:0;font-weight:700;font-size:17px">Leave your email and your first month is free when your group opens.</p>
'''+(FORM.replace('{v}',v) if FORMSPREE_ID else NOFORM)+f'''
</div>
'''+FOOT

def done(v):
    return HEAD.format(title="You're on the list · Loveth")+'''<h1>You're on the list</h1>
<p class="lead">We'll email you when your group opens. Your first month will be free.</p>
'''+FOOT

PRIV=HEAD.format(title='Privacy · Loveth')+'''<h1 style="font-size:36px">Privacy</h1>
<p class="lead">This page is a preview of Loveth, which isn't open yet.</p>
<p><b>What we collect:</b> your email address, only if you give it to us, and anonymous page counts (Cloudflare Web Analytics, which uses no cookies).</p>
<p><b>Why:</b> to tell you when Loveth opens, and to see which of our ads people find useful.</p>
<p><b>Who sees it:</b> only us. Emails are stored with Formspree, our form provider. We never sell or share them.</p>
<p><b>Your rights:</b> email chubyilo92@gmail.com and we'll delete your details.</p>
'''+FOOT

for v in 'ab':
    for name,fn in (('index.html',index),('thanks.html',thanks),('done.html',done)):
        open(f'site/{v}/{name}','w').write(fn(v))
open('site/privacy.html','w').write(PRIV)
open('site/index.html','w').write('<!doctype html><meta http-equiv="refresh" content="0; url=/b/">')
print('built')
