#!/usr/bin/env python3
# Generates the premium "C" pages as .dc.html artboards.
import sys, os, json

LINKS = {"tg": "https://t.me/", "wa": "https://wa.me/", "vb": "viber://"}

GOLD = "#E8C170"
GBTN = "linear-gradient(135deg,#F2D38E,#C99A3E)"
BG = "#0A0C12"
SURF = "#11151F"
LINE = "rgba(255,255,255,0.09)"
TXT = "#F4F1EA"
MUTE = "#A5ADBF"
SERIF = "'Manrope',system-ui,sans-serif"

CSS = """
body{margin:0;font-family:'Manrope',system-ui,sans-serif;color:#F4F1EA;background:#0A0C12}
a{color:inherit;text-decoration:none}
input,select,textarea,button{font-family:inherit}
details summary{cursor:pointer;list-style:none}
details summary::-webkit-details-marker{display:none}
details[open] .pl{transform:rotate(45deg)}
.pl{transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.gt{background:linear-gradient(135deg,#F7E2B0,#E8C170 45%,#C99A3E);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
@keyframes fadeUp{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes drift{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(50px,-36px) scale(1.18)}}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes shine{from{transform:translateX(-140%) skewX(-20deg)}to{transform:translateX(320%) skewX(-20deg)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(232,193,112,.55)}100%{box-shadow:0 0 0 20px rgba(232,193,112,0)}}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes kenburns{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes growY{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes pop{0%{transform:scale(.6);opacity:0}60%{transform:scale(1.08);opacity:1}100%{transform:scale(1);opacity:1}}
.fu{animation:fadeUp 1s cubic-bezier(.2,.7,.2,1) both}
.fi{animation:fadeIn 1.6s ease both}
.d1{animation-delay:.1s}.d2{animation-delay:.25s}.d3{animation-delay:.4s}.d4{animation-delay:.55s}.d5{animation-delay:.7s}.d6{animation-delay:.85s}
.orb{animation:drift 16s ease-in-out infinite}
.orb2{animation:drift 22s ease-in-out infinite reverse}
.flt{animation:floaty 6s ease-in-out infinite}
.mq{display:flex;width:max-content;animation:marquee 45s linear infinite}
.mq:hover{animation-play-state:paused}
.draw{stroke-dasharray:1000;stroke-dashoffset:1000;animation:draw 3.2s cubic-bezier(.4,.1,.2,1) forwards .5s}
.pulse{animation:pulse 2.2s infinite}
.kb{animation:kenburns 18s ease-in-out infinite alternate}
.bar{transform-origin:left center;animation:grow 1.4s cubic-bezier(.2,.7,.2,1) .4s both}
.barY{transform-origin:top center;animation:growY 1.6s cubic-bezier(.2,.7,.2,1) .4s both}
.pop{animation:pop .9s cubic-bezier(.2,.9,.3,1.2) .3s both}
.btn{position:relative;overflow:hidden;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.btn:hover{transform:translateY(-3px);box-shadow:0 16px 40px rgba(201,154,62,.38)}
.btn::after{content:"";position:absolute;top:0;left:0;width:35%;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.6),transparent);transform:translateX(-140%) skewX(-20deg);pointer-events:none}
.btn:hover::after{animation:shine .9s ease}
.gh{transition:background .35s,color .35s,transform .35s,border-color .35s}
.gh:hover{background:rgba(232,193,112,.12);transform:translateY(-2px);border-color:#E8C170!important}
.nl{position:relative;transition:color .3s}
.nl::after{content:"";position:absolute;left:0;bottom:-8px;height:1px;width:0;background:#E8C170;transition:width .45s cubic-bezier(.2,.7,.2,1)}
.nl:hover{color:#E8C170}.nl:hover::after,.nl.on::after{width:100%}
.card{transition:transform .55s cubic-bezier(.2,.7,.2,1),border-color .4s,box-shadow .5s,background .4s}
.card:hover{transform:translateY(-8px);border-color:rgba(232,193,112,.6)!important;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 50px rgba(232,193,112,.08)}
.card .arr{display:inline-block;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.card:hover .arr{transform:translateX(8px)}
.ph{position:relative;overflow:hidden}
.ph .in{position:absolute;top:0;left:0;right:0;bottom:0;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.ph:hover .in{transform:scale(1.07)}
.fld{transition:border-color .3s,box-shadow .3s,background .3s}
.fld:focus{outline:none;border-color:#E8C170!important;box-shadow:0 0 0 4px rgba(232,193,112,.15)}
@supports (animation-timeline: view()){
.rv{animation:fadeUp linear both;animation-timeline:view();animation-range:entry 0% entry 80%}
.rvi{animation:fadeIn linear both;animation-timeline:view();animation-range:entry 0% entry 80%}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.draw{stroke-dashoffset:0}}
"""

HEAD_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">')


def container(inner, pad="0 32px", mw=1200, extra=""):
    return '<div style="max-width:%dpx;margin:0 auto;padding:%s;%s">%s</div>' % (mw, pad, extra, inner)


def eyebrow(t, center=False):
    j = "justify-content:center;" if center else ""
    return ('<p style="margin:0 0 20px;display:flex;align-items:center;gap:14px;%sfont-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:%s">'
            '<span aria-hidden="true" style="width:36px;height:1px;background:%s"></span>%s</p>') % (j, GOLD, GOLD, t)


def h2(t, size=56, extra=""):
    return '<h2 style="margin:0 0 20px;font-family:%s;font-weight:800;font-size:%dpx;line-height:1.05;letter-spacing:-0.5px;%s">%s</h2>' % (SERIF, size, extra, t)


def btn(label, href, w="auto", h=56):
    return ('<a class="btn" href="%s" style="display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:%dpx;padding:0 36px;width:%s;box-sizing:border-box;border-radius:999px;'
            'background:%s;color:#14100A;font-weight:800;font-size:15px;letter-spacing:.4px">%s</a>') % (href, h, w, GBTN, label)


def ghost(label, href, h=56):
    return ('<a class="gh" href="%s" style="display:inline-flex;align-items:center;justify-content:center;min-height:%dpx;padding:0 32px;box-sizing:border-box;border-radius:999px;'
            'border:1px solid rgba(232,193,112,.5);color:%s;font-weight:700;font-size:15px">%s</a>') % (href, h, GOLD, label)


def ph(label, h, radius=24, extra="", aria=None, src=None, pos="50% 50%"):
    aria = aria or label
    if src:
        return ('<div class="ph" role="img" aria-label="%s" style="height:%dpx;border-radius:%dpx;border:1px solid rgba(232,193,112,.22);box-sizing:border-box;%s">'
                '<img class="in" src="/assets/img/%s" alt="%s" loading="lazy" decoding="async" style="width:100%%;height:100%%;object-fit:cover;object-position:%s">'
                '</div>') % (aria, h, radius, extra, src, aria, pos)
    return ('<div class="ph" role="img" aria-label="%s" style="height:%dpx;border-radius:%dpx;border:1px solid rgba(232,193,112,.22);box-sizing:border-box;%s">'
            '<div class="in" style="background:radial-gradient(ellipse at 30%% 20%%,rgba(232,193,112,.16),transparent 60%%),repeating-linear-gradient(135deg,#141926 0px,#141926 16px,#171D2C 16px,#171D2C 32px)"></div>'
            '<div style="position:absolute;top:0;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px;color:#C9B27A;font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase">[%s]</div>'
            '</div>') % (aria, h, radius, extra, label)


def check_svg(sz=18, color=GOLD):
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-11"/></svg>' % (sz, sz, color)


def arrow_svg(sz=18):
    return '<svg class="arr" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h16M14 6l6 6-6 6"/></svg>' % (sz, sz, GOLD)


def msg_icon(kind, href="/contacts/", size=44):
    paths = {"tg": '<path d="M21 4L3 11l6 2.2L11 20l3-4 5 4z"/><path d="M9 13.2L21 4"/>',
             "wa": '<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.4L3 21z"/><path d="M9 9c0 3 3 6 6 6l1.2-1.6-2-1-1 .8c-.8-.4-1.6-1.2-2-2l.8-1-1-2L9 9z"/>',
             "vb": '<path d="M5 5c0-1 1-2 2-2h10c1 0 2 1 2 2v9c0 1-1 2-2 2h-4l-4 4v-4H7c-1 0-2-1-2-2V5z"/><path d="M9 8c0 3 2 5 5 5"/>'}
    labels = {"tg": "Написати в Telegram", "wa": "Написати в WhatsApp", "vb": "Написати у Viber"}
    return ('<a class="gh" href="%s" aria-label="%s" style="width:%dpx;height:%dpx;border-radius:50%%;border:1px solid rgba(232,193,112,.5);display:flex;align-items:center;justify-content:center">'
            '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></a>') % (href, labels[kind], size, size, GOLD, paths[kind])


def contact_strip():
    return ('<section style="padding:0 0 96px">' + container(
        '<div class="rv" style="display:flex;flex-wrap:wrap;gap:32px;align-items:center;justify-content:space-between;border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:44px 48px;background:radial-gradient(ellipse at 100%% 0%%,rgba(232,193,112,.18),transparent 55%%),%s">'
        '<div style="flex:1 1 360px;min-width:0"><h2 style="margin:0 0 10px;font-family:%s;font-weight:800;font-size:36px;line-height:1.15;letter-spacing:-0.5px">Напишіть нам — відповімо швидко</h2>'
        '<p style="margin:0;font-size:16px;line-height:1.7;color:%s">Telegram, WhatsApp, Viber або телефон <a class="nl" href="tel:+380000000000" style="color:%s;font-weight:700">[+380 XX XXX XX XX]</a></p></div>'
        '<div style="display:flex;flex-wrap:wrap;gap:12px">%s%s%s</div></div>') % (SURF, SERIF, MUTE, TXT,
            btn("Написати в Telegram", LINKS["tg"], h=52), ghost("Написати в WhatsApp", LINKS["wa"], 52), ghost("Viber", LINKS["vb"], 52)) + '</section>')


def header(active=""):
    def nl(label, href, key):
        on = " on" if active == key else ""
        return '<a class="nl%s" href="%s">%s</a>' % (on, href, label)
    nav = (nl("Напрямки", "Route.dc.html", "route") + nl("Автопарк", "/fleet/", "fleet") +
           nl("Багаж і повернення", "/info/", "info") + nl("Контакти", "/contacts/", "contacts"))
    inner = (
        '<a href="/" style="display:flex;flex-direction:column;gap:2px">'
        '<span class="gt" style="font-family:%s;font-weight:600;font-size:34px;letter-spacing:8px;line-height:1">SBUS</span>'
        '<span style="font-size:10px;letter-spacing:3px;text-transform:uppercase;color:%s">пасажирські перевезення</span></a>'
        '<nav aria-label="Головне меню" style="display:flex;flex-wrap:wrap;gap:36px;font-size:14px;font-weight:600;letter-spacing:.4px;color:#D8D3C6">%s</nav>'
        '<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap">'
        '<a href="tel:+380000000000" style="font-weight:700;font-size:15px;color:%s">[+380 XX XXX XX XX]</a>'
        '<span aria-hidden="true" style="width:1px;height:18px;background:%s"></span>'
        '%s%s'
        '<span style="font-size:13px;font-weight:700;color:%s">UA</span>'
        '%s</div>'
    ) % (SERIF, MUTE, nav, TXT, LINE, msg_icon("tg"), msg_icon("wa"), MUTE, ghost("Замовити", "/order/", 44))
    return ('<header class="fi" style="position:relative;z-index:5"><div style="max-width:1200px;margin:0 auto;padding:28px 32px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px">%s</div></header>') % inner


def footer():
    def col(title, links):
        items = "".join('<a class="nl" href="%s" style="font-size:14px;color:%s">%s</a>' % (h, MUTE, t) for t, h in links)
        return ('<div style="flex:1 1 180px;min-width:0;display:flex;flex-direction:column;gap:14px"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">%s</p>%s</div>') % (GOLD, title, items)
    cols = (col("Напрямки", [("Київ ⇄ Кишинів", "Route.dc.html"), ("Німеччина", "Route.dc.html"), ("Нідерланди", "Route.dc.html"), ("Бельгія", "Route.dc.html"), ("Польща", "Route.dc.html")]) +
            col("Інформація", [("Автопарк", "/fleet/"), ("Багаж і повернення", "/info/"), ("Часті запитання", "/info/"), ("Замовити поїздку", "/order/")]) +
            col("Контакти", [("[+380 XX XXX XX XX]", "tel:+380000000000"), ("Написати в WhatsApp", LINKS["wa"]), ("Написати в Telegram", LINKS["tg"]), ("Написати у Viber", LINKS["vb"]), ("[EMAIL]", "/contacts/"), ("пн–пт 09:00–18:00, сб 11:00–15:00", "/contacts/")]))
    brand = ('<div style="flex:2 1 300px;min-width:0"><span class="gt" style="font-family:%s;font-weight:600;font-size:40px;letter-spacing:8px">SBUS</span>'
             '<p style="margin:16px 0 0;font-size:14px;line-height:1.7;color:%s;max-width:320px">Пасажирські перевезення на мікроавтобусах повишеного комфорту: Україна — Молдова — Європа.</p></div>') % (SERIF, MUTE)
    brand = brand.replace("повишеного", "підвищеного")
    return ('<footer style="border-top:1px solid %s;background:#07090E"><div style="max-width:1200px;margin:0 auto;padding:72px 32px 32px">'
            '<div style="display:flex;flex-wrap:wrap;gap:48px">%s%s</div>'
            '<div style="margin-top:56px;padding-top:24px;border-top:1px solid %s;display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;font-size:13px;color:%s">'
            '<span>© SBUS, [РІК]. Усі права захищено.</span><span style="display:flex;gap:24px"><a class="nl" href="/info/">Політика конфіденційності</a><a class="nl" href="/info/">Публічна оферта</a></span></div></div></footer>') % (LINE, brand, cols, LINE, MUTE)


def network_svg(w=560, h=440, maxw=560):
    # abstract route map: east cities -> Kyiv -> west countries, Kyiv -> Chisinau
    nodes = [("Харків", 500, 120, 0), ("Полтава", 410, 152, 0), ("Київ", 300, 130, 1), ("Кишинів", 250, 330, 1),
             ("Польща", 150, 100, 0), ("Німеччина", 70, 150, 0), ("Нідерланди", 40, 212, 0), ("Бельгія", 30, 274, 0)]
    p1 = "M500 120 Q455 128 410 152 T300 130"
    p2 = "M300 130 Q345 240 250 330"
    p3 = "M300 130 Q225 70 150 100 T70 150 T40 212 T30 274"
    s = ['<svg viewBox="0 0 560 440" width="100%%" style="max-width:%dpx;display:block" role="img" aria-label="Схема маршрутів: Харків, Полтава, Київ, Кишинів, Польща, Німеччина, Нідерланди, Бельгія">' % maxw]
    s.append('<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7E2B0"/><stop offset="1" stop-color="#C99A3E"/></linearGradient>'
             '<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="rgba(255,255,255,0.10)"/></pattern></defs>')
    s.append('<rect width="560" height="440" fill="url(#dots)"/>')
    for p, dl in ((p1, 0.4), (p2, 1.2), (p3, 0.8)):
        s.append('<path d="%s" fill="none" stroke="rgba(232,193,112,0.18)" stroke-width="1.5" stroke-dasharray="3 7"/>' % p)
        s.append('<path class="draw" pathLength="1000" style="animation-delay:%ss" d="%s" fill="none" stroke="url(#lg)" stroke-width="2.4" stroke-linecap="round"/>' % (dl, p))
    for p, dur in ((p3, "9s"), (p2, "6s"), (p1, "7s")):
        s.append('<circle r="5" fill="#F7E2B0"><animateMotion dur="%s" repeatCount="indefinite" path="%s"/></circle>' % (dur, p))
        s.append('<circle r="12" fill="rgba(232,193,112,0.25)"><animateMotion dur="%s" repeatCount="indefinite" path="%s"/></circle>' % (dur, p))
    for name, x, y, big in nodes:
        r = 7 if big else 4.5
        s.append('<circle cx="%d" cy="%d" r="%s" fill="#E8C170"/>' % (x, y, r))
        s.append('<circle cx="%d" cy="%d" r="%s" fill="none" stroke="#E8C170"><animate attributeName="r" values="%s;%s" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="2.6s" repeatCount="indefinite"/></circle>' % (x, y, r, r, r + 16))
        anchor = "end" if x > 450 else "start"
        dx = -14 if x > 450 else 14
        fill = "#F4F1EA" if big else "#A5ADBF"
        fs = 16 if big else 13
        fw = 700 if big else 500
        s.append('<text x="%d" y="%d" text-anchor="%s" fill="%s" font-size="%d" font-weight="%d" font-family="Manrope,sans-serif">%s</text>' % (x + dx, y + 5, anchor, fill, fs, fw, name))
    s.append('</svg>')
    return "".join(s)


def scale_heads(html):
    import re
    def fix(m):
        tag = m.group(0)
        def sz(mm):
            v = int(mm.group(1))
            return "font-size:%dpx" % (round(v * 0.8) if v >= 30 else v)
        return re.sub(r"font-size:(\d+)px", sz, tag)
    return re.sub(r"<[^>]*font-family:'Manrope',system-ui,sans-serif[^>]*>", fix, html)


def page(title, body, pw=1440, ph_=2000):
    body = scale_heads(body)
    return ('<!doctype html>\n<html lang="uk">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>%s</style>\n</helmet>\n'
            '<div style="width:100%%;background:%s;color:%s;overflow:hidden">\n%s\n</div>\n</x-dc>\n'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\n'
            'class Component extends DCLogic {\n  renderVals() { return {}; }\n}\n</script>\n</body>\n</html>\n') % (title, HEAD_FONTS, CSS, BG, TXT, body, pw, ph_)


def glow_bg(inner, extra=""):
    return ('<section style="position:relative;overflow:hidden;%s">'
            '<div class="orb" aria-hidden="true" style="position:absolute;top:-120px;right:-80px;width:560px;height:560px;border-radius:50%%;background:radial-gradient(circle,rgba(232,193,112,.22),transparent 65%%);filter:blur(30px)"></div>'
            '<div class="orb2" aria-hidden="true" style="position:absolute;bottom:-200px;left:-160px;width:620px;height:620px;border-radius:50%%;background:radial-gradient(circle,rgba(70,90,160,.30),transparent 65%%);filter:blur(40px)"></div>'
            '<div style="position:relative">%s</div></section>') % (extra, inner)


def field(id_, label, kind="text", options=None, ph_text="", rows=0):
    st = ("width:100%%;box-sizing:border-box;min-height:56px;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:0 18px;font-size:16px;background:rgba(255,255,255,.04);color:%s" % TXT)
    if options:
        ctl = '<select id="%s" class="fld" style="%s">%s</select>' % (id_, st, "".join('<option style="color:#111">%s</option>' % o for o in options))
    elif rows:
        ctl = '<textarea id="%s" class="fld" rows="%d" placeholder="%s" style="%s;padding:16px 18px;resize:vertical"></textarea>' % (id_, rows, ph_text, st)
    else:
        ctl = '<input id="%s" class="fld" type="%s" placeholder="%s" style="%s">' % (id_, kind, ph_text, st)
    return ('<div style="flex:1 1 200px;min-width:0;display:flex;flex-direction:column;gap:8px"><label for="%s" style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:%s">%s</label>%s</div>') % (id_, MUTE, label, ctl)


def page_hero(crumb, title_html, lede="", extra=""):
    inner = container(
        '<p class="fu" style="margin:0 0 28px;font-size:13px;color:%s"><a class="nl" href="/">Головна</a> &nbsp;/&nbsp; <span style="color:%s">%s</span></p>' % (MUTE, GOLD, crumb) +
        '<h1 class="fu d1" style="margin:0 0 20px;font-family:%s;font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-1px">%s</h1>' % (SERIF, title_html) +
        ('<p class="fu d2" style="margin:0;font-size:19px;line-height:1.7;color:%s;max-width:620px">%s</p>' % (MUTE, lede) if lede else "") + extra,
        pad="40px 32px 72px")
    return glow_bg(header_slot + inner) if False else inner


# ---------------------------------------------------------------- HOME
def home():
    hero_l = (
        eyebrow("Пасажирські перевезення · преміум-клас").replace('<p style="', '<p class="fu" style="') +
        '<h1 class="fu d1" style="margin:0 0 28px;font-family:%s;font-weight:800;font-size:88px;line-height:.98;letter-spacing:-1.5px">Комфортна дорога <em class="gt" style="font-style:normal;font-weight:600">з України</em> до Молдови та Європи</h1>' % SERIF +
        '<p class="fu d2" style="margin:0 0 40px;font-size:19px;line-height:1.75;color:%s;max-width:520px">Київ ⇄ Кишинів, а також з України до Німеччини, Нідерландів, Бельгії та Польщі. Мікроавтобуси на 7 місць, досвідчені водії, Wi-Fi і тиша в салоні.</p>' % MUTE +
        '<div class="fu d3" style="display:flex;flex-wrap:wrap;gap:16px">%s%s</div>' % (btn("Залишити заявку", "/order/"), ghost("Зателефонувати", "tel:+380000000000")))
    hero_r = '<div class="fi d3 flt" style="flex:1 1 440px;min-width:0">%s</div>' % network_svg()
    hero = glow_bg(header("") + container(
        '<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:center;padding:56px 0 150px"><div style="flex:1.1 1 520px;min-width:0">%s</div>%s</div>' % (hero_l, hero_r)))

    # search bar overlapping hero
    search = ('<section style="margin-top:-90px;position:relative;z-index:3">' + container(
        '<form class="fu d4" action="/order/" method="get" style="background:rgba(17,21,31,.88);border:1px solid rgba(232,193,112,.28);border-radius:28px;padding:28px;box-shadow:0 40px 90px rgba(0,0,0,.55);display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end">'
        + field("h_from", "Звідки", options=["Київ", "Харків", "Полтава", "Кишинів"])
        + field("h_to", "Куди", options=["Кишинів", "Німеччина", "Нідерланди", "Бельгія", "Польща"])
        + field("h_date", "Дата виїзду", kind="date")
        + '<div style="flex:0 1 120px;min-width:100px;display:flex;flex-direction:column;gap:8px"><label for="h_seats" style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:%s">Місць</label><select id="h_seats" name="seats" class="fld" style="min-height:56px;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:0 18px;font-size:16px;background:rgba(255,255,255,.04);color:%s"><option style="color:#111">1</option><option style="color:#111">2</option><option style="color:#111">3</option><option style="color:#111">4</option></select></div>' % (MUTE, TXT)
        + '<div style="flex:1 1 220px">%s</div>' % submit_btn("Залишити заявку", hp=False)
        + '<p style="flex:1 1 100%%;margin:0;font-size:13px;color:%s">Менеджер зателефонує й підтвердить деталі поїздки.</p></form>' % MUTE) + '</section>')

    # ticker
    items = ["Київ", "Харків", "Полтава", "Кишинів", "Німеччина", "Нідерланди", "Бельгія", "Польща"]
    one = "".join('<span style="display:inline-flex;align-items:center;gap:56px;padding-right:56px;font-family:%s;font-size:44px;font-weight:800;color:rgba(244,241,234,.78);white-space:nowrap">%s<span aria-hidden="true" style="color:%s;font-size:20px">✦</span></span>' % (SERIF, i, GOLD) for i in items)
    ticker = ('<section aria-label="Географія маршрутів" style="margin-top:96px;border-top:1px solid %s;border-bottom:1px solid %s;padding:28px 0;overflow:hidden"><div class="mq" aria-hidden="true">%s%s</div></section>') % (LINE, LINE, one, one)

    # routes
    def mcard(a_, b_, slug="#"):
        return ('<a class="card rv" href="/%s/" style="flex:1 1 440px;min-width:0;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between;border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:44px;'
                'background:radial-gradient(ellipse at 90%% 0%%,rgba(232,193,112,.18),transparent 55%%),%s">'
                '<div style="display:flex;align-items:center;gap:18px;font-family:%s;font-size:56px;font-weight:800;line-height:1;letter-spacing:-1px;flex-wrap:wrap"><span>%s</span><span aria-hidden="true" class="gt">→</span><span>%s</span></div>'
                '<span style="display:flex;align-items:center;gap:10px;font-weight:700;color:%s">Залишити заявку %s</span></a>') % (slug, SURF, SERIF, a_, b_, GOLD, arrow_svg())
    feat = '<div style="display:flex;flex-wrap:wrap;gap:24px;margin-bottom:72px">%s%s</div>' % (mcard("Київ", "Кишинів", "kyiv-kishinev"), mcard("Кишинів", "Київ", "kishinev-kyiv"))
    cards = ""
    for i, c in enumerate(["Німеччина", "Нідерланди", "Бельгія", "Польща"], 1):
        row1 = '<a href="/ukraine-%s/" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:16px 0;border-top:1px solid %s;font-size:15px;font-weight:600"><span>Україна → %s</span>%s</a>' % (CSLUG[c], LINE, c, arrow_svg())
        row2 = '<a href="/%s-ukraine/" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:16px 0;border-top:1px solid %s;font-size:15px;font-weight:600"><span>%s → Україна</span>%s</a>' % (CSLUG[c], LINE, c, arrow_svg())
        cards += ('<div class="card rv" style="flex:1 1 250px;min-width:0;display:flex;flex-direction:column;gap:10px;background:%s;border:1px solid %s;border-radius:28px;padding:32px">'
                  '<span style="font-family:%s;font-size:18px;color:%s">0%d</span>'
                  '<h3 style="margin:0;font-family:%s;font-weight:800;font-size:40px;line-height:1.05">%s</h3>'
                  '<p style="margin:0 0 14px;font-size:14px;line-height:1.6;color:%s">Київ · Харків · Полтава</p>%s%s</div>') % (SURF, LINE, SERIF, GOLD, i, SERIF, c, MUTE, row1, row2)
    routes = ('<section id="routes" style="padding:120px 0 40px">' + container(
        '<div class="rv">' + eyebrow("Напрямки") + h2("Куди ми <em class=\"gt\" style=\"font-style:normal\">їдемо</em>", 64) + '<p style="margin:0 0 56px;font-size:17px;color:%s;max-width:600px;line-height:1.7">Оберіть напрямок і залиште заявку — менеджер зателефонує та підтвердить рейс.</p></div>' % MUTE
        + '<div class="rv">' + eyebrow("Молдова") + '</div>' + feat
        + '<div class="rv">' + eyebrow("Європа") + '</div><div style="display:flex;flex-wrap:wrap;gap:24px">%s</div>' % cards
        + '<p class="rv" style="margin:32px 0 0;font-size:15px;color:%s">Не знайшли своє місто? Напишіть або зателефонуйте — підкажемо, чи заберемо вас по дорозі.</p>' % MUTE) + '</section>')

    # experience
    feats = [("01", "Тиша та простір", "7 пасажирських місць замість «набитого» салону. Кондиціонер, обігрів, пледи."), ("02", "Wi-Fi та зарядки", "USB і Type-C біля кожного місця, стабільний інтернет у дорозі."),
             ("03", "Водії, які знають дорогу", "Досвідчені водії та регулярне технічне обслуговування кожного автомобіля."), ("04", "Багаж у вартості", "Одне місце до 20 кг і ручна поклажа до 5 кг — вже в ціні квитка.")]
    fx = "".join(('<div class="rv" style="flex:1 1 240px;min-width:0;padding-top:28px;border-top:1px solid rgba(232,193,112,.4)"><span class="gt" style="font-family:%s;font-size:72px;font-weight:800;line-height:1">%s</span>'
                  '<h3 style="margin:16px 0 12px;font-size:20px;font-weight:700">%s</h3><p style="margin:0;font-size:15px;line-height:1.75;color:%s">%s</p></div>') % (SERIF, n, t, MUTE, d) for n, t, d in feats)
    exp = '<section style="padding:120px 0">' + container('<div class="rv">' + eyebrow("Чому SBUS") + h2("Подорож, до якої <em class=\"gt\" style=\"font-style:normal\">хочеться повертатись</em>", 60, "max-width:820px") + '</div><div style="display:flex;flex-wrap:wrap;gap:40px;margin-top:56px">%s</div>' % fx) + '</section>'

    # fleet teaser
    specs = "".join('<li style="display:flex;gap:14px;align-items:center;padding:16px 0;border-bottom:1px solid %s;font-size:16px">%s%s</li>' % (LINE, check_svg(), t) for t in ["7 пасажирських місць", "Кондиціонер та обігрів", "Wi-Fi, USB, Type-C", "Пледи в салоні", "Регулярне техобслуговування"])
    fleet = ('<section style="padding:40px 0 120px;background:linear-gradient(180deg,transparent,rgba(17,21,31,.8) 20%,rgba(17,21,31,.8) 80%,transparent)">' + container(
        '<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:center">'
        '<div class="rv" style="flex:1 1 380px;min-width:0">' + eyebrow("Автопарк") + h2("Салон, у якому<br>видихаєш", 56) + '<ul style="margin:24px 0 36px;padding:0;list-style:none;border-top:1px solid %s">%s</ul>%s</div>' % (LINE, specs, ghost("Дивитись автопарк", "/fleet/"))
        + '<div class="rvi" style="flex:1.4 1 520px;min-width:0;display:flex;flex-wrap:wrap;gap:16px">'
        + '<div style="flex:2 1 300px">%s</div><div style="flex:1 1 180px;display:flex;flex-direction:column;gap:16px"><div>%s</div><div>%s</div></div></div></div>' % (ph("Салон мікроавтобуса", 440, src="salon-aisle.jpg", pos="50% 55%"), ph("Деталі салону з підсвіткою", 212, src="detail-light.jpg"), ph("Мікроавтобус зовні", 212, src="car-exterior.jpg", pos="50% 60%"))) + '</section>')

    # how
    steps = [("Заявка", "Оберіть маршрут і дату або напишіть у месенджер."), ("Підтвердження", "Менеджер передзвонить, уточнить адресу та деталі поїздки."), ("Деталі рейсу", "Надішлемо час виїзду, контакти водія та номер авто."), ("Дорога", "Wi-Fi, зарядки, кондиціонер і досвідчений водій — просто їдьте.")]
    sx = "".join(('<div class="rv" style="flex:1 1 230px;min-width:0;position:relative;padding-top:48px"><span class="pulse" style="position:absolute;top:0;left:0;width:20px;height:20px;border-radius:50%%;background:%s"></span>'
                  '<p style="margin:0 0 8px;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">Крок %d</p><h3 style="margin:0 0 12px;font-family:%s;font-weight:800;font-size:34px;line-height:1.1">%s</h3>'
                  '<p style="margin:0;font-size:15px;line-height:1.7;color:%s">%s</p></div>') % (GOLD, GOLD, i + 1, SERIF, t, MUTE, d) for i, (t, d) in enumerate(steps))
    how = ('<section id="how" style="padding:80px 0 120px">' + container('<div class="rv">' + eyebrow("Як це працює") + h2("Чотири кроки до <em class=\"gt\" style=\"font-style:normal\">дороги</em>", 60) + '</div>'
           '<div style="position:relative;margin-top:56px"><div class="bar" aria-hidden="true" style="position:absolute;top:9px;left:10px;right:10px;height:1px;background:linear-gradient(90deg,%s,rgba(232,193,112,.1))"></div><div style="display:flex;flex-wrap:wrap;gap:40px">%s</div></div>' % (GOLD, sx)) + '</section>')

    # reviews
    rv = "".join(('<figure class="rv card" style="flex:1 1 300px;min-width:0;margin:0;background:%s;border:1px solid %s;border-radius:28px;padding:36px"><span aria-hidden="true" class="gt" style="font-family:%s;font-size:72px;line-height:.6;display:block;margin-bottom:12px">“</span>'
                  '<blockquote style="margin:0 0 28px;font-size:16px;line-height:1.8;color:#DAD5C8">[ВІДГУК КЛІЄНТА — реальний текст із месенджера]</blockquote><figcaption style="font-size:14px;font-weight:700;color:%s">[Ім\'я] · [маршрут]</figcaption></figure>') % (SURF, LINE, SERIF, GOLD) for _ in range(3))
    reviews = '<section style="padding:0 0 120px">' + container('<div class="rv">' + eyebrow("Відгуки") + h2("Слова наших <em class=\"gt\" style=\"font-style:normal\">пасажирів</em>", 60) + '</div><div style="display:flex;flex-wrap:wrap;gap:24px;margin-top:40px">%s</div>' % rv) + '</section>'

    # cta
    cta = ('<section style="padding:0 0 120px">' + container(
        '<div class="rv" style="position:relative;overflow:hidden;text-align:center;border:1px solid rgba(232,193,112,.35);border-radius:40px;padding:96px 32px;background:radial-gradient(ellipse at 50%% 0%%,rgba(232,193,112,.24),transparent 60%%),%s">'
        '<h2 style="margin:0 0 20px;font-family:%s;font-weight:800;font-size:64px;line-height:1.05">Готові до <em class="gt" style="font-style:normal">поїздки?</em></h2>'
        '<p style="margin:0 auto 40px;font-size:18px;color:%s;max-width:520px;line-height:1.7">Залиште заявку — передзвонимо і підберемо найближчий рейс.</p>'
        '<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:center">%s%s</div></div>' % (SURF, SERIF, MUTE, btn("Замовити поїздку", "/order/"), ghost("Написати в Telegram", LINKS["tg"]))) + '</section>')

    return page("SBUS — головна (варіант C)", hero + search + ticker + routes + exp + fleet + how + reviews + cta + contact_strip() + footer(), 1440, 5200)


# ---------------------------------------------------------------- ROUTE
def dir_tabs():
    on = 'background:%s;color:#14100A;border:1px solid transparent' % GBTN
    off = 'border:1px solid rgba(232,193,112,.5);color:%s' % GOLD
    return ('<div class="fu d2" role="tablist" style="display:flex;flex-wrap:wrap;gap:12px;margin:0 0 32px">'
            '<a href="Route.dc.html" style="display:inline-flex;align-items:center;min-height:48px;padding:0 28px;border-radius:999px;font-weight:800;font-size:15px;%s">Київ → Кишинів</a>'
            '<a class="gh" href="Route.dc.html" style="display:inline-flex;align-items:center;min-height:48px;padding:0 28px;border-radius:999px;font-weight:700;font-size:15px;%s">Кишинів → Київ</a></div>') % (on, off)


def route():
    chips = "".join('<span class="fu d3" style="display:inline-flex;gap:8px;align-items:center;border:1px solid rgba(232,193,112,.35);border-radius:999px;padding:10px 20px;font-size:14px;font-weight:600">%s</span>' % t for t in ["7 місць", "Багаж у вартості", "Wi-Fi і зарядки"])
    hero = glow_bg(header("route") + container(
        '<p class="fu" style="margin:0 0 28px;font-size:13px;color:%s"><a class="nl" href="/">Головна</a> &nbsp;/&nbsp; <a class="nl" href="/">Напрямки</a> &nbsp;/&nbsp; <span style="color:%s">Київ → Кишинів</span></p>' % (MUTE, GOLD)
        + '<h1 class="fu d1" style="margin:0 0 28px;font-family:%s;font-weight:800;font-size:84px;line-height:1;letter-spacing:-1px">Київ <span aria-hidden="true" class="gt">→</span> Кишинів</h1>' % SERIF
        + dir_tabs()
        + '<p class="fu d2" style="margin:0 0 32px;font-size:19px;line-height:1.7;color:%s;max-width:620px">Регулярні рейси Київ — Кишинів на мікроавтобусах підвищеного комфорту. Забір і висадка за домовленістю: [УТОЧНИТИ точки].</p>' % MUTE
        + '<div style="display:flex;flex-wrap:wrap;gap:12px">%s</div>' % chips, pad="40px 32px 80px"))

    rows = "".join(('<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;padding:20px 0;border-bottom:1px solid %s;font-size:16px"><strong style="flex:1 1 140px">%s</strong><span style="flex:0 0 auto;color:%s">Виїзд [XX:XX]</span></div>') % (LINE, d, MUTE) for d in ["[День виїзду]", "[День виїзду]", "[День виїзду]"])
    stops = [("Київ", "Посадка · [АДРЕСА]"), ("[Проміжні міста]", "Посадка · за домовленістю"), ("Кордон", "Перетин кордону"), ("Кишинів", "Висадка · [АДРЕСА]")]
    stx = "".join(('<div class="rv" style="position:relative;padding:0 0 40px 48px"><span class="pulse" style="position:absolute;left:0;top:4px;width:16px;height:16px;border-radius:50%%;background:%s"></span><h3 style="margin:0 0 6px;font-family:%s;font-weight:800;font-size:30px">%s</h3><p style="margin:0;font-size:15px;color:%s">%s</p></div>') % (GOLD, SERIF, a_, MUTE, b_) for a_, b_ in stops)
    left = ('<div style="flex:1.6 1 560px;min-width:0">'
            '<div class="rv">' + eyebrow("Розклад") + h2("Дні виїзду", 44) + '</div><div style="border-top:1px solid %s;margin-bottom:80px">%s</div>' % (LINE, rows)
            + routes_block(d)
            + '<div class="rv">' + eyebrow("Комфорт") + h2("Що входить", 44) + '</div><ul style="margin:0;padding:0;list-style:none;border-top:1px solid %s">%s</ul></div>' % (LINE, "".join('<li style="display:flex;gap:14px;align-items:center;padding:16px 0;border-bottom:1px solid %s;font-size:16px">%s%s</li>' % (LINE, check_svg(), t) for t in ["Одне місце багажу до 20 кг", "Ручна поклажа до 5 кг", "Wi-Fi, USB та Type-C", "Кондиціонер, обігрів, пледи"])))
    side = ('<aside class="fu d3" style="flex:1 1 360px;min-width:0"><div style="background:rgba(17,21,31,.92);border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:36px;box-shadow:0 40px 90px rgba(0,0,0,.5)">'
            '<p style="margin:0 0 8px;font-size:12px;letter-spacing:2.5px;text-transform:uppercase;color:%s">Київ → Кишинів</p><h2 style="margin:0 0 24px;font-family:%s;font-size:34px;font-weight:800;line-height:1.1">Залишити заявку</h2>'
            '<form class=" lead" novalidate style="display:flex;flex-direction:column;gap:16px">%s%s%s%s%s<p style="margin:0;font-size:13px;line-height:1.6;color:%s">Менеджер зателефонує й підтвердить деталі поїздки.</p></form></div></aside>') % (
        GOLD, SERIF,
        field("r_name", "Ім'я"), field("r_tel", "Телефон", kind="tel", ph_text="+380"), field("r_date", "Дата", kind="date"), field("r_seats", "Місць", options=["1", "2", "3", "4", "5", "6", "7"]),
        btn("Залишити заявку", "/thank-you/", "100%"), MUTE)
    body_main = '<section style="padding:40px 0 120px">' + container('<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:flex-start">%s%s</div>' % (left, side)) + '</section>'

    other = "".join(('<a class="card" href="Route.dc.html" style="flex:1 1 240px;min-width:0;background:%s;border:1px solid %s;border-radius:24px;padding:28px;display:flex;justify-content:space-between;align-items:center;gap:12px"><span style="font-family:%s;font-size:24px;font-weight:800">%s</span>%s</a>') % (SURF, LINE, SERIF, c, arrow_svg()) for c in ["Україна → Німеччина", "Україна → Нідерланди", "Україна → Бельгія", "Україна → Польща"])
    if d["kind"] == "md":
        other = ('<a class="card" href="/transfer-aeroport-kyshyniv/" style="flex:1 1 100%%;min-width:0;background:%s;border:1px solid rgba(232,193,112,.35);border-radius:24px;padding:28px;display:flex;justify-content:space-between;align-items:center;gap:12px">'
                 '<span style="font-family:%s;font-size:26px;font-weight:800">Трансфер Київ — аеропорт Кишинева та назад</span>%s</a>') % (SURF, SERIF, arrow_svg()) + other
    more = '<section style="padding:0 0 120px">' + container('<div class="rv">' + eyebrow("Інші напрямки") + '</div><div style="display:flex;flex-wrap:wrap;gap:20px">%s</div>' % other) + '</section>'
    return page("SBUS — маршрут Київ → Кишинів", hero + body_main + more + contact_strip() + footer(), 1440, 3000)


# ---------------------------------------------------------------- BOOKING
def stepper(active):
    names = ["Маршрут", "Пасажири", "Підтвердження"]
    out = ""
    for i, n in enumerate(names, 1):
        on = i <= active
        circ = ("background:%s;color:#14100A" % GBTN) if on else ("border:1px solid rgba(255,255,255,.2);color:%s" % MUTE)
        out += ('<div style="display:flex;align-items:center;gap:12px"><span style="width:36px;height:36px;border-radius:50%%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px;%s">%d</span><span style="font-size:14px;font-weight:700;color:%s">%s</span></div>') % (circ, i, TXT if on else MUTE, n)
        if i < 3:
            out += '<span aria-hidden="true" style="flex:1 1 40px;height:1px;background:%s"></span>' % (GOLD if i < active else "rgba(255,255,255,.15)")
    return '<div class="fu d2" style="display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-bottom:48px">%s</div>' % out


def booking():
    form = ('<form class="fu d3 lead" novalidate style="flex:1.5 1 520px;min-width:0;background:rgba(17,21,31,.92);border:1px solid %s;border-radius:32px;padding:44px;display:flex;flex-direction:column;gap:24px">'
            '<h2 style="margin:0;font-family:%s;font-weight:800;font-size:40px">Дані пасажира</h2>'
            '<div style="display:flex;flex-wrap:wrap;gap:20px">%s%s</div><div style="display:flex;flex-wrap:wrap;gap:20px">%s%s</div>%s'
            '<div style="display:flex;align-items:flex-start;gap:12px;font-size:13px;line-height:1.6;color:%s"><input id="b_ok" type="checkbox" style="width:20px;height:20px;margin-top:2px;accent-color:#E8C170"><label for="b_ok">Погоджуюсь на обробку персональних даних і з умовами перевезення.</label></div>%s</form>') % (
        LINE, SERIF,
        field("b_name", "Прізвище та ім'я", ph_text="Як у документі"), field("b_tel", "Телефон", kind="tel", ph_text="+380"),
        field("b_pick", "Адреса посадки", ph_text="Місто, вулиця"), field("b_seats", "Кількість місць", options=["1", "2", "3", "4", "5", "6", "7"]),
        field("b_msg", "Коментар", rows=3, ph_text="Багаж, діти, побажання"), MUTE, btn("Надіслати заявку", "/thank-you/", "100%", 60))
    summary = ('<aside class="fu d4" style="flex:1 1 340px;min-width:0"><div style="border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:36px;background:radial-gradient(ellipse at 100%% 0%%,rgba(232,193,112,.16),transparent 55%%),%s">'
               '<p style="margin:0 0 20px;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:%s">Ваша поїздка</p>'
               '<div style="display:flex;align-items:center;gap:14px;font-family:%s;font-size:36px;line-height:1.1"><span>Київ</span><span aria-hidden="true" class="gt">→</span><span>Кишинів</span></div>'
               '<div style="margin:28px 0;display:flex;flex-direction:column;gap:14px;font-size:15px">'
               '<div style="display:flex;justify-content:space-between;gap:16px;padding-bottom:14px;border-bottom:1px solid %s"><span style="color:%s">Дата</span><strong>[ДАТА]</strong></div>'
               '<div style="display:flex;justify-content:space-between;gap:16px;padding-bottom:14px;border-bottom:1px solid %s"><span style="color:%s">Виїзд</span><strong>[XX:XX]</strong></div>'
               '<div style="display:flex;justify-content:space-between;gap:16px;padding-bottom:14px;border-bottom:1px solid %s"><span style="color:%s">Місць</span><strong>[N]</strong></div></div>'
               '<p style="margin:0;font-size:13px;line-height:1.6;color:%s">Менеджер зателефонує, підтвердить рейс і деталі поїздки.</p></div></aside>') % (SURF, GOLD, SERIF, LINE, MUTE, LINE, MUTE, LINE, MUTE, MUTE)
    hero = glow_bg(header("") + container(
        '<h1 class="fu" style="margin:24px 0 12px;font-family:%s;font-weight:800;font-size:68px;line-height:1">Замовити <em class="gt" style="font-style:normal">поїздку</em></h1>' % SERIF
        + '<p class="fu d1" style="margin:0 0 40px;font-size:18px;color:%s">Кілька полів — і ми з вами зв\'яжемось.</p>' % MUTE + stepper(2)
        + '<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">%s%s</div>' % (form, summary), pad="24px 32px 120px"))
    return page("SBUS — бронювання", hero + contact_strip() + footer(), 1440, 1900)


# ---------------------------------------------------------------- THANKS
def thanks():
    check = ('<svg width="120" height="120" viewBox="0 0 120 120" fill="none" aria-hidden="true"><circle cx="60" cy="60" r="54" stroke="rgba(232,193,112,.25)" stroke-width="2"/>'
             '<circle class="draw" pathLength="1000" cx="60" cy="60" r="54" stroke="#E8C170" stroke-width="3" stroke-linecap="round" style="transform:rotate(-90deg);transform-origin:center"/>'
             '<path class="draw" pathLength="1000" style="animation-delay:1.4s" d="M38 62l15 15 30-34" stroke="#F7E2B0" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    steps = [("Передзвонимо", "Менеджер зв'яжеться з вами протягом [XX] хвилин."), ("Підтвердимо", "Назвемо точну ціну, час і місце посадки."), ("Поїдемо", "Надішлемо контакти водія та номер автомобіля.")]
    sx = "".join(('<div class="fu d%d" style="flex:1 1 220px;min-width:0;text-align:left;border-top:1px solid rgba(232,193,112,.4);padding-top:24px"><span class="gt" style="font-family:%s;font-size:48px;line-height:1">0%d</span><h3 style="margin:10px 0 8px;font-size:18px;font-weight:700">%s</h3><p style="margin:0;font-size:14px;line-height:1.7;color:%s">%s</p></div>') % (i + 3, SERIF, i + 1, t, MUTE, d) for i, (t, d) in enumerate(steps))
    inner = container(
        '<div style="text-align:center;padding:40px 0 120px"><div class="pop" style="display:inline-block">%s</div>' % check
        + '<h1 class="fu d2" style="margin:32px 0 16px;font-family:%s;font-weight:800;font-size:76px;line-height:1">Заявку <em class="gt" style="font-style:normal">прийнято</em></h1>' % SERIF
        + '<p class="fu d3" style="margin:0 auto 40px;font-size:16px;line-height:1.7;color:%s;max-width:560px">Ми вже отримали вашу заявку. Щоб прискорити відповідь, напишіть нам у зручний месенджер.</p>' % MUTE
        + '<div class="fu d4" style="display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-bottom:96px">%s%s%s</div>' % (btn("Telegram", LINKS["tg"]), ghost("Viber", LINKS["vb"]), ghost("WhatsApp", LINKS["wa"]))
        + '<div style="display:flex;flex-wrap:wrap;gap:32px;max-width:960px;margin:0 auto">%s</div>' % sx
        + '<p class="fu d6" style="margin:72px 0 0"><a class="nl" href="/" style="color:%s;font-weight:700">← Повернутись на головну</a></p></div>' % GOLD, mw=1100)
    return page("SBUS — заявку прийнято", glow_bg(header("") + inner) + footer(), 1440, 1600)


# ---------------------------------------------------------------- INFO
def info():
    lug = ('<div class="rv card" style="flex:1 1 440px;min-width:0;background:%s;border:1px solid %s;border-radius:32px;padding:44px"><h3 style="margin:0 0 24px;font-family:%s;font-weight:800;font-size:40px">Правила перевезення багажу</h3>'
           '<ul style="margin:0;padding:0;list-style:none">%s</ul></div>') % (SURF, LINE, SERIF, "".join('<li style="display:flex;gap:14px;align-items:flex-start;padding:16px 0;border-bottom:1px solid %s;font-size:16px;line-height:1.6">%s<span>%s</span></li>' % (LINE, check_svg(), t) for t in ["Одне місце багажу до 20 кг — у вартості квитка", "Ручна поклажа до 5 кг — у вартості квитка", "Перевищення ваги оплачується окремо: 1,5 EUR за кожен кг"]))
    scale = [("Більше ніж за [X] днів", "70%"), ("За [X–X] днів", "50%"), ("За [X] днів і менше", "30%"), ("Менше ніж за 24 години", "без повернення")]
    ref = ('<div class="rv card" style="flex:1 1 440px;min-width:0;background:%s;border:1px solid %s;border-radius:32px;padding:44px"><h3 style="margin:0 0 24px;font-family:%s;font-weight:800;font-size:40px">Умови повернення</h3>%s</div>') % (SURF, LINE, SERIF,
        "".join('<div style="display:flex;justify-content:space-between;gap:16px;align-items:baseline;padding:16px 0;border-bottom:1px solid %s;font-size:16px"><span style="color:%s">%s</span><strong class="gt" style="font-family:%s;font-size:28px">%s</strong></div>' % (LINE, MUTE, a, SERIF, b) for a, b in scale))
    buy = [("Заявка", "Оберіть рейс і залиште заявку на сайті чи в месенджері."), ("Підтвердження", "Менеджер уточнює деталі поїздки."), ("Деталі рейсу", "Надішлемо час виїзду, контакти водія та номер автомобіля."), ("Дорога", "Їдьте з комфортом: Wi-Fi, зарядки та кондиціонер.")]
    bx = "".join(('<div class="rv" style="flex:1 1 220px;min-width:0;padding-top:24px;border-top:1px solid rgba(232,193,112,.4)"><span class="gt" style="font-family:%s;font-size:48px;line-height:1">0%d</span><h3 style="margin:10px 0 8px;font-size:18px;font-weight:700">%s</h3><p style="margin:0;font-size:14px;line-height:1.7;color:%s">%s</p></div>') % (SERIF, i + 1, a, MUTE, b) for i, (a, b) in enumerate(buy))
    faqs = [("Як підтвердити поїздку?", "Залиште заявку на сайті або напишіть у месенджер — менеджер зателефонує, уточнить деталі та підтвердить рейс."), ("Скільки багажу можна взяти?", "Одне місце до 20 кг і ручну поклажу до 5 кг — у вартості квитка. Перевищення ваги оплачується окремо."), ("Які документи потрібні для перетину кордону?", "[УТОЧНИТИ ВІДПОВІДЬ]"), ("Чи забираєте за адресою?", "[УТОЧНИТИ: точки посадки у Києві, Харкові, Полтаві]"), ("Чи можна їхати з дітьми або тваринами?", "[УТОЧНИТИ ВІДПОВІДЬ]")]
    fq = "".join(('<details class="rv" style="border-bottom:1px solid %s;padding:26px 0"><summary style="display:flex;justify-content:space-between;align-items:center;gap:16px;font-family:%s;font-size:30px;font-weight:800">%s<span class="pl" aria-hidden="true" style="color:%s;font-size:34px;line-height:1">+</span></summary><p style="margin:16px 0 0;font-size:16px;line-height:1.8;color:%s;max-width:760px">%s</p></details>') % (LINE, SERIF, q, GOLD, MUTE, a) for q, a in faqs)
    hero = glow_bg(header("info") + container(
        '<h1 class="fu" style="margin:24px 0 20px;font-family:%s;font-weight:800;font-size:76px;line-height:1">Багаж і <em class="gt" style="font-style:normal">повернення</em></h1>' % SERIF
        + '<p class="fu d1" style="margin:0 0 72px;font-size:19px;line-height:1.7;color:%s;max-width:620px">Прозорі правила: що можна взяти з собою і як повернути квиток.</p>' % MUTE
        + '<div style="display:flex;flex-wrap:wrap;gap:24px">%s%s</div>' % (lug, ref), pad="24px 32px 96px"))
    how = '<section style="padding:0 0 100px">' + container('<div class="rv">' + eyebrow("Придбання квитків") + h2("Як купити квиток", 52) + '</div><div style="display:flex;flex-wrap:wrap;gap:32px;margin-top:40px">%s</div>' % bx) + '</section>'
    faq = '<section id="faq" style="padding:0 0 120px">' + container('<div class="rv">' + eyebrow("FAQ") + h2("Часті запитання", 52) + '</div><div style="margin-top:24px;border-top:1px solid %s">%s</div>' % (LINE, fq), mw=960) + '</section>'
    return page("SBUS — багаж і повернення", hero + how + faq + contact_strip() + footer(), 1440, 3100)


# ---------------------------------------------------------------- CONTACTS
def contacts():
    def card(t, v, sub=""):
        return ('<div class="card" style="flex:1 1 240px;min-width:0;background:%s;border:1px solid %s;border-radius:24px;padding:28px"><p style="margin:0 0 10px;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">%s</p><p style="margin:0;font-family:%s;font-size:28px;line-height:1.2">%s</p>%s</div>') % (SURF, LINE, GOLD, t, SERIF, v, ('<p style="margin:8px 0 0;font-size:14px;color:%s">%s</p>' % (MUTE, sub)) if sub else "")
    cards = card("Телефон", "[+380 XX XXX XX XX]", "+380 99 056 02 41") + card("Email", "[EMAIL]") + card("Графік роботи", "пн–пт 09:00–18:00", "сб 11:00–15:00") + card("Адреса", "[АДРЕСА ОФІСУ]", "Київ")
    msgs = '<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:28px">%s%s%s</div>' % (btn("Telegram", LINKS["tg"], h=50), ghost("Viber", LINKS["vb"], 50), ghost("WhatsApp", LINKS["wa"], 50))
    form = ('<form class="fu d3 lead" novalidate style="flex:1 1 420px;min-width:0;background:rgba(17,21,31,.92);border:1px solid rgba(232,193,112,.3);border-radius:32px;padding:40px;display:flex;flex-direction:column;gap:20px">'
            '<h2 style="margin:0;font-family:%s;font-weight:800;font-size:40px">Напишіть нам</h2>%s%s%s%s</form>') % (SERIF, field("c_name", "Ім'я"), field("c_tel", "Телефон", kind="tel", ph_text="+380"), field("c_msg", "Маршрут і дата", rows=3), submit_btn("Надіслати"))
    left = '<div style="flex:1 1 440px;min-width:0"><div style="display:flex;flex-wrap:wrap;gap:16px">%s</div>%s</div>' % (cards, msgs)
    pin = ('<svg viewBox="0 0 1200 420" width="100%%" role="img" aria-label="Місце для карти" style="display:block;border-radius:32px;border:1px solid rgba(232,193,112,.25);background:%s">'
           '<defs><pattern id="g" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="rgba(255,255,255,.06)"/></pattern></defs><rect width="1200" height="420" fill="url(#g)"/>'
           '<path class="draw" pathLength="1000" d="M120 330 Q380 120 600 220 T1080 90" fill="none" stroke="#E8C170" stroke-width="2" stroke-dasharray="1000"/>'
           '<circle cx="600" cy="220" r="8" fill="#E8C170"/><circle cx="600" cy="220" r="8" fill="none" stroke="#E8C170"><animate attributeName="r" values="8;34" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="2.4s" repeatCount="indefinite"/></circle>'
           '<text x="600" y="270" text-anchor="middle" fill="#A5ADBF" font-size="15" font-weight="600" font-family="Manrope,sans-serif">[КАРТА: офіс SBUS, Київ]</text></svg>') % SURF
    hero = glow_bg(header("contacts") + container(
        '<h1 class="fu" style="margin:24px 0 20px;font-family:%s;font-weight:800;font-size:76px;line-height:1">На <em class="gt" style="font-style:normal">зв\'язку</em></h1>' % SERIF
        + '<p class="fu d1" style="margin:0 0 64px;font-size:19px;line-height:1.7;color:%s;max-width:620px">Телефонуйте чи пишіть — підберемо рейс і назвемо ціну.</p>' % MUTE
        + '<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">%s%s</div>' % (left, form)
        + '<div class="rvi" style="margin-top:72px">%s</div>' % pin, pad="24px 32px 120px"))
    return page("SBUS — контакти", hero + footer(), 1440, 2200)


# ---------------------------------------------------------------- FLEET
def fleet():
    specs = [("7", "пасажирських місць"), ("Клімат", "кондиціонер та обігрів"), ("USB / Type-C", "біля кожного місця"), ("Wi-Fi", "у салоні")]
    sp = "".join(('<div class="rv" style="flex:1 1 220px;min-width:0;padding-top:24px;border-top:1px solid rgba(232,193,112,.4)"><p class="gt" style="margin:0 0 8px;font-family:%s;font-size:52px;font-weight:600;line-height:1">%s</p><p style="margin:0;font-size:15px;color:%s">%s</p></div>') % (SERIF, a, MUTE, b) for a, b in specs)
    hero = glow_bg(header("fleet") + container(
        '<h1 class="fu" style="margin:24px 0 20px;font-family:%s;font-weight:800;font-size:76px;line-height:1">Наш <em class="gt" style="font-style:normal">автопарк</em></h1>' % SERIF
        + '<p class="fu d1" style="margin:0 0 56px;font-size:19px;line-height:1.7;color:%s;max-width:620px">Мікроавтобуси підвищеного комфорту. Кожен автомобіль проходить регулярне технічне обслуговування.</p>' % MUTE
        + '<div class="fi d2" style="display:flex;flex-wrap:wrap;gap:20px"><div style="flex:1 1 300px">%s</div><div style="flex:1 1 300px">%s</div></div>' % (ph("Мікроавтобус Volkswagen Crafter", 560, 32, src="car-exterior.jpg", pos="50% 70%"), ph("Мікроавтобус з відкритими дверима", 560, 32, src="car-door.jpg", pos="50% 60%")), pad="24px 32px 80px"))
    gallery = '<section style="padding:0 0 100px">' + container('<div class="rv">' + eyebrow("Салон") + h2("Деталі, які <em class=\"gt\" style=\"font-style:normal\">відчуваєш</em>", 56) + '</div><div style="display:flex;flex-wrap:wrap;gap:20px;margin-top:40px">'
        + '<div class="rvi" style="flex:2 1 520px">%s</div><div class="rvi" style="flex:1 1 280px">%s</div><div class="rvi" style="flex:1 1 280px">%s</div><div class="rvi" style="flex:1 1 280px">%s</div><div class="rvi" style="flex:2 1 520px">%s</div></div>' % (ph("Салон: ряди сидінь", 360, src="salon-rows.jpg", pos="50% 60%"), ph("Шкіряне крісло з регулюванням", 360, src="seat-1.jpg"), ph("Крісло з відкидною спинкою", 360, src="seat-2.jpg"), ph("Підсвітка та підстаканник", 360, src="detail-light.jpg"), ph("Салон: вид спереду", 360, src="salon-front.jpg", pos="50% 55%"))) + '</section>'
    specs_s = '<section style="padding:0 0 100px">' + container('<div style="display:flex;flex-wrap:wrap;gap:40px">%s</div>' % sp) + '</section>'
    safe = "".join('<li style="display:flex;gap:14px;align-items:center;padding:18px 0;border-bottom:1px solid %s;font-size:17px">%s%s</li>' % (LINE, check_svg(), t) for t in ["Регулярне технічне обслуговування", "Досвідчені водії", "[УТОЧНИТИ: страхування пасажирів]", "Ліцензовані перевезення"])
    sv = '<section style="padding:0 0 120px">' + container('<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:center"><div class="rv" style="flex:1 1 380px">' + eyebrow("Безпека і сервіс") + h2("Спокій у дорозі", 52) + '</div><ul class="rv" style="flex:1 1 460px;margin:0;padding:0;list-style:none;border-top:1px solid %s">%s</ul></div>' % (LINE, safe)) + '</section>'
    return page("SBUS — автопарк", hero + gallery + specs_s + sv + contact_strip() + footer(), 1440, 3300)


# ---------------------------------------------------------------- MOBILE
def mobile():
    def card(c, sub):
        return ('<a class="card" href="Route.dc.html" style="display:flex;flex-direction:column;gap:10px;background:%s;border:1px solid %s;border-radius:24px;padding:24px"><h3 style="margin:0;font-family:%s;font-weight:800;font-size:30px;line-height:1.1">%s</h3>'
                '<p style="margin:0;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:%s"><span>%s</span>%s</p></a>') % (SURF, LINE, SERIF, c, MUTE, sub, arrow_svg(16))
    body = (
        '<div style="width:390px;background:%s;overflow:hidden;position:relative">' % BG
        + '<div class="orb" aria-hidden="true" style="position:absolute;top:-80px;right:-120px;width:380px;height:380px;border-radius:50%;background:radial-gradient(circle,rgba(232,193,112,.24),transparent 65%);filter:blur(24px)"></div>'
        + '<div style="position:relative;padding:20px 24px;display:flex;justify-content:space-between;align-items:center"><span class="gt" style="font-family:%s;font-weight:600;font-size:30px;letter-spacing:7px">SBUS</span>' % SERIF
        + '<span style="display:flex;gap:10px"><a class="gh" href="tel:+380000000000" aria-label="Зателефонувати" style="width:48px;height:48px;border:1px solid rgba(232,193,112,.4);border-radius:50%;display:flex;align-items:center;justify-content:center"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E8C170" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg></a>' + '<a href="/contacts/" aria-label="Меню" style="width:48px;height:48px;border:1px solid rgba(232,193,112,.4);border-radius:50%%;display:flex;align-items:center;justify-content:center"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg></a></span></div>' % GOLD
        + '<div style="position:relative;padding:24px 24px 0"><p class="fu" style="margin:0 0 16px;font-size:11px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">Пасажирські перевезення · преміум</p>' % GOLD
        + '<h1 class="fu d1" style="margin:0 0 20px;font-family:%s;font-weight:800;font-size:56px;line-height:1;letter-spacing:-1px">Комфортна дорога <em class="gt" style="font-style:normal">з України</em> до Молдови та Європи</h1>' % SERIF
        + '<p class="fu d2" style="margin:0 0 28px;font-size:16px;line-height:1.7;color:%s">Київ ⇄ Кишинів, а також з України до Німеччини, Нідерландів, Бельгії та Польщі.</p>' % MUTE
        + '<div class="fu d3" style="display:flex;flex-direction:column;gap:12px">%s%s</div>' % (btn("Залишити заявку", "/order/", "100%"), ghost("Зателефонувати", "tel:+380000000000"))
        + '<div class="fi d3" style="margin:32px -8px 0">%s</div></div>' % network_svg(maxw=390)
        + '<div style="margin:24px 0 0;padding:20px 0;border-top:1px solid %s;border-bottom:1px solid %s;overflow:hidden"><div class="mq" aria-hidden="true">%s%s</div></div>' % (LINE, LINE,
            "".join('<span style="padding-right:32px;font-family:%s;font-size:28px;color:rgba(244,241,234,.78);white-space:nowrap">%s <span style="color:%s;font-size:14px">✦</span></span>' % (SERIF, i, GOLD) for i in ["Київ", "Харків", "Полтава", "Кишинів", "Німеччина", "Нідерланди", "Бельгія", "Польща"]),
            "".join('<span style="padding-right:32px;font-family:%s;font-size:28px;color:rgba(244,241,234,.78);white-space:nowrap">%s <span style="color:%s;font-size:14px">✦</span></span>' % (SERIF, i, GOLD) for i in ["Київ", "Харків", "Полтава", "Кишинів", "Німеччина", "Нідерланди", "Бельгія", "Польща"]))
        + '<div style="padding:64px 24px 0"><p style="margin:0 0 12px;font-size:11px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">Напрямки</p><h2 style="margin:0 0 28px;font-family:%s;font-weight:800;font-size:44px;line-height:1.05">Куди ми <em class="gt" style="font-style:normal">їдемо</em></h2>' % (GOLD, SERIF)
        + '<div style="display:flex;flex-direction:column;gap:14px">%s</div></div>' % "".join(card(c, sub) for c, sub in [("Київ → Кишинів", "Молдова"), ("Кишинів → Київ", "Молдова"), ("Україна → Німеччина", "Київ · Харків · Полтава"), ("Німеччина → Україна", "Київ · Харків · Полтава"), ("Україна → Нідерланди", "Київ · Харків · Полтава"), ("Україна → Бельгія", "Київ · Харків · Полтава"), ("Україна → Польща", "Київ · Харків · Полтава")])
        + '<div style="padding:72px 24px 0"><h2 style="margin:0 0 28px;font-family:%s;font-weight:800;font-size:40px;line-height:1.05">Чому <em class="gt" style="font-style:normal">SBUS</em></h2><div style="display:flex;flex-direction:column;gap:28px">%s</div></div>' % (SERIF,
            "".join('<div style="padding-top:20px;border-top:1px solid rgba(232,193,112,.4)"><span class="gt" style="font-family:%s;font-size:44px;line-height:1">%s</span><h3 style="margin:8px 0 6px;font-size:17px;font-weight:700">%s</h3><p style="margin:0;font-size:14px;line-height:1.7;color:%s">%s</p></div>' % (SERIF, n, t, MUTE, d) for n, t, d in feats_m()))
        + '<div style="padding:72px 24px"><div style="text-align:center;border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:48px 24px;background:radial-gradient(ellipse at 50%% 0%%,rgba(232,193,112,.24),transparent 60%%),%s"><h2 style="margin:0 0 16px;font-family:%s;font-weight:800;font-size:40px;line-height:1.05">Готові до <em class="gt" style="font-style:normal">поїздки?</em></h2><p style="margin:0 0 28px;font-size:15px;line-height:1.7;color:%s">Залиште заявку — передзвонимо.</p>%s</div></div>' % (SURF, SERIF, MUTE, btn("Замовити поїздку", "/order/", "100%"))
        + '<div style="padding:0 24px 56px;display:flex;flex-direction:column;gap:12px"><p style="margin:0 0 8px;font-family:%s;font-weight:800;font-size:26px;line-height:1.2">Напишіть нам</p>%s%s%s</div>' % (SERIF, btn("Написати в Telegram", LINKS["tg"], "100%"), ghost("Написати в WhatsApp", LINKS["wa"]), ghost("Зателефонувати", "tel:+380000000000"))
        + '<div style="border-top:1px solid %s;background:#07090E;padding:40px 24px;text-align:center"><span class="gt" style="font-family:%s;font-weight:600;font-size:32px;letter-spacing:8px">SBUS</span><p style="margin:16px 0 4px;font-size:14px;color:%s">[+380 XX XXX XX XX]</p><p style="margin:0;font-size:12px;color:%s">© SBUS, [РІК]</p></div></div>' % (LINE, SERIF, TXT, MUTE))
    return page("SBUS — мобільна версія", body, 390, 3700)


def feats_m():
    return [("01", "Тиша та простір", "7 місць, кондиціонер, обігрів, пледи."), ("02", "Wi-Fi та зарядки", "USB і Type-C біля кожного місця."), ("03", "Досвідчені водії", "Регулярне технічне обслуговування авто."), ("04", "Багаж у вартості", "До 20 кг + ручна поклажа до 5 кг.")]




# =====================================================================
#  SITE BUILD (static): everything below overrides the canvas helpers
# =====================================================================
import html as _html
import re

HERE = os.path.dirname(os.path.abspath(__file__))
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUTDIR = os.path.abspath(_args[0]) if _args else os.path.abspath(os.path.join(HERE, ".."))

CONFIG = {
    "site": "https://sbus.europe",
    "phone": "[+380 XX XXX XX XX]",
    "tel": "+380000000000",
    "email": "[EMAIL]",
    "address": "[АДРЕСА ОФІСУ]",
    "tg": "https://t.me/",
    "wa": "https://wa.me/380000000000",
    "viber": "viber://chat?number=%2B380000000000",
}
_cfg = os.path.join(HERE, "config.json")
if os.path.exists(_cfg):
    with open(_cfg, encoding="utf-8") as _f:
        CONFIG.update(json.load(_f))
LINKS["tg"], LINKS["wa"], LINKS["vb"] = CONFIG["tg"], CONFIG["wa"], CONFIG["viber"]

CSLUG = {"Німеччина": "germany", "Нідерланди": "netherlands", "Бельгія": "belgium", "Польща": "poland"}
GEN = {"Німеччина": "Німеччини", "Нідерланди": "Нідерландів", "Бельгія": "Бельгії", "Польща": "Польщі"}

DIRS = [dict(slug="kyiv-kishinev", frm="Київ", to="Кишинів", kind="md", pair="kishinev-kyiv"),
        dict(slug="kishinev-kyiv", frm="Кишинів", to="Київ", kind="md", pair="kyiv-kishinev")]
for _c, _s in CSLUG.items():
    DIRS.append(dict(slug="ukraine-" + _s, frm="Україна", to=_c, kind="out", country=_c, pair=_s + "-ukraine"))
    DIRS.append(dict(slug=_s + "-ukraine", frm=_c, to="Україна", kind="back", country=_c, pair="ukraine-" + _s))
DBY = {d["slug"]: d for d in DIRS}

META = {}


def esc_attr(s):
    return _html.escape(s, quote=True)


def scale_heads(html_):
    def fix(m):
        tag = m.group(0)

        def sz(mm):
            v = int(mm.group(1))
            v2 = round(v * 0.8) if v >= 30 else v
            if v2 >= 36:
                lo = max(28, round(v2 * 0.55))
                return "font-size:clamp(%dpx,%svw,%dpx)" % (lo, round(v2 / 14.4, 2), v2)
            return "font-size:%dpx" % v2
        return re.sub(r"font-size:(\d+)px", sz, tag)
    return re.sub(r"<[^>]*font-family:'Manrope',system-ui,sans-serif[^>]*>", fix, html_)


EXTRA_CSS = """
.mnav{display:none;position:relative}
.mnav summary{width:44px;height:44px;border:1px solid rgba(232,193,112,.5);border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer}
.mnav-body{position:absolute;right:0;top:56px;z-index:20;min-width:240px;background:#11151F;border:1px solid rgba(232,193,112,.3);border-radius:20px;padding:12px;display:flex;flex-direction:column;box-shadow:0 30px 60px rgba(0,0,0,.6)}
.mnav-body a{padding:14px 16px;font-weight:600;border-radius:12px}
.mnav-body a:hover{background:rgba(232,193,112,.1);color:#E8C170}
.lead-msg{color:#F2B8B5}
.lead-msg.ok{color:#E8C170}
.hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
@media(max-width:960px){.dnav{display:none!important}.mnav{display:block}}
@media(max-width:600px){
[style*="max-width:1200px"],[style*="max-width:1100px"],[style*="max-width:960px"],[style*="max-width:880px"]{padding-left:20px!important;padding-right:20px!important}
[style*="padding:48px"],[style*="padding:44px"],[style*="padding:40px"],[style*="padding:36px"]{padding:24px!important}
}
form.lead>div{flex:0 0 auto!important}
"""


def page(title, body, pw=0, ph_=0):
    body = scale_heads(body)
    m = META
    url = CONFIG["site"] + m["path"]
    t = esc_attr(title)
    d = esc_attr(m.get("desc", ""))
    robots = '<meta name="robots" content="noindex,follow">\n' if m.get("noindex") else ""
    return ('<!doctype html>\n<html lang="uk">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n%s<link rel="canonical" href="%s">\n'
            '<meta property="og:type" content="website"><meta property="og:locale" content="uk_UA"><meta property="og:site_name" content="SBUS">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">\n'
            '@@HREFLANG@@\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<meta name="theme-color" content="#0A0C12">\n%s\n'
            '<link rel="stylesheet" href="/assets/style.css">\n</head>\n<body>\n<div style="width:100%%;background:#0A0C12;color:#F4F1EA;overflow:hidden">\n%s\n</div>\n'
            '<script src="/assets/app.js" defer></script>\n</body>\n</html>\n') % (t, d, robots, url, t, d, url, HEAD_FONTS, body)


def field(id_, label, kind="text", options=None, ph_text="", rows=0):
    name = id_.split("_", 1)[1] if "_" in id_ else id_
    req = " required" if name == "tel" else ""
    st = ("width:100%%;box-sizing:border-box;min-height:56px;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:0 18px;font-size:16px;background:rgba(255,255,255,.04);color:%s" % TXT)
    if options:
        ctl = '<select id="%s" name="%s" class="fld" style="%s">%s</select>' % (id_, name, st, "".join('<option style="color:#111">%s</option>' % o for o in options))
    elif rows:
        ctl = '<textarea id="%s" name="%s" class="fld" rows="%d" placeholder="%s" maxlength="500" style="%s;padding:16px 18px;resize:vertical"></textarea>' % (id_, name, rows, ph_text, st)
    else:
        auto = ' autocomplete="tel"' if kind == "tel" else (' autocomplete="name"' if name == "name" else "")
        ctl = '<input id="%s" name="%s" class="fld" type="%s" placeholder="%s" maxlength="120"%s%s style="%s">' % (id_, name, kind, ph_text, req, auto, st)
    return ('<div style="flex:1 1 200px;min-width:0;display:flex;flex-direction:column;gap:8px"><label for="%s" style="font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:%s">%s</label>%s</div>') % (id_, MUTE, label, ctl)


def submit_btn(label, w="100%", h=56, hp=True):
    hpf = '<input class="hp" type="text" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true">' if hp else ""
    return hpf + ('<button type="submit" class="btn" style="display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:%dpx;padding:0 36px;width:%s;box-sizing:border-box;border-radius:999px;border:0;cursor:pointer;'
                  'background:%s;color:#14100A;font-weight:800;font-size:15px;letter-spacing:.4px">%s</button>'
                  '<p class="lead-msg" role="status" style="margin:0;font-size:14px;line-height:1.6" hidden></p>') % (h, w, GBTN, label)


def msg_icon(kind, href=None, size=44):
    paths = {"tg": '<path d="M21 4L3 11l6 2.2L11 20l3-4 5 4z"/><path d="M9 13.2L21 4"/>',
             "wa": '<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.4L3 21z"/><path d="M9 9c0 3 3 6 6 6l1.2-1.6-2-1-1 .8c-.8-.4-1.6-1.2-2-2l.8-1-1-2L9 9z"/>',
             "vb": '<path d="M5 5c0-1 1-2 2-2h10c1 0 2 1 2 2v9c0 1-1 2-2 2h-4l-4 4v-4H7c-1 0-2-1-2-2V5z"/><path d="M9 8c0 3 2 5 5 5"/>'}
    labels = {"tg": "Написати в Telegram", "wa": "Написати в WhatsApp", "vb": "Написати у Viber"}
    href = href or LINKS[kind]
    return ('<a class="gh" href="%s" target="_blank" rel="noopener" aria-label="%s" style="width:%dpx;height:%dpx;border-radius:50%%;border:1px solid rgba(232,193,112,.5);display:flex;align-items:center;justify-content:center">'
            '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></a>') % (href, labels[kind], size, size, GOLD, paths[kind])


def contact_strip():
    return ('<section style="padding:0 0 96px">' + container(
        '<div class="rv" style="display:flex;flex-wrap:wrap;gap:32px;align-items:center;justify-content:space-between;border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:44px 48px;background:radial-gradient(ellipse at 100%% 0%%,rgba(232,193,112,.18),transparent 55%%),%s">'
        '<div style="flex:1 1 360px;min-width:0"><h2 style="margin:0 0 10px;font-family:%s;font-weight:800;font-size:36px;line-height:1.15;letter-spacing:-0.5px">Напишіть нам — відповімо швидко</h2>'
        '<p style="margin:0;font-size:16px;line-height:1.7;color:%s">Telegram, WhatsApp, Viber або телефон <a class="nl" href="tel:+380000000000" style="color:%s;font-weight:700">[+380 XX XXX XX XX]</a></p></div>'
        '<div style="display:flex;flex-wrap:wrap;gap:12px">%s%s%s</div></div>') % (SURF, SERIF, MUTE, TXT,
            btn("Написати в Telegram", LINKS["tg"], h=52), ghost("Написати в WhatsApp", LINKS["wa"], 52), ghost("Viber", LINKS["vb"], 52)) + '</section>')


def header(active=""):
    items = [("Напрямки", "/#routes", "route"), ("Автопарк", "/fleet/", "fleet"), ("Багаж і повернення", "/info/", "info"), ("Контакти", "/contacts/", "contacts")]
    nav = "".join('<a class="nl%s" href="%s">%s</a>' % (" on" if active == k else "", h, t) for t, h, k in items)
    mnav = ('<details class="mnav"><summary aria-label="Меню"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg></summary>'
            '<div class="mnav-body">%s<a href="/order/">Замовити поїздку</a></div></details>') % (GOLD, "".join('<a href="%s">%s</a>' % (h, t) for t, h, k in items))
    inner = (
        '<a href="/" style="display:flex;flex-direction:column;gap:2px">'
        '<span class="gt" style="font-family:%s;font-weight:600;font-size:34px;letter-spacing:8px;line-height:1">SBUS</span>'
        '<span style="font-size:10px;letter-spacing:3px;text-transform:uppercase;color:%s">пасажирські перевезення</span></a>'
        '<nav class="dnav" aria-label="Головне меню" style="display:flex;flex-wrap:wrap;gap:22px;font-size:14px;font-weight:600;letter-spacing:.4px;color:#D8D3C6">%s</nav>'
        '<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">'
        '@@LANGSW@@'
        '<a href="tel:+380000000000" style="font-weight:700;font-size:15px;color:%s">[+380 XX XXX XX XX]</a>'
        '%s%s'
        '<span class="dnav" style="display:flex">%s</span>%s</div>'
    ) % (SERIF, MUTE, nav, TXT, msg_icon("tg"), msg_icon("wa"), ghost("Замовити", "/order/", 44), mnav)
    return ('<header class="fi" style="position:relative;z-index:5"><div style="max-width:1200px;margin:0 auto;padding:24px 32px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px">%s</div></header>') % inner


def footer():
    def col(title, links):
        items = "".join('<a class="nl" href="%s" style="font-size:14px;color:%s">%s</a>' % (h, MUTE, t) for t, h in links)
        return ('<div style="flex:1 1 180px;min-width:0;display:flex;flex-direction:column;gap:14px"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">%s</p>%s</div>') % (GOLD, title, items)
    cols = (col("Напрямки", [("Київ → Кишинів", "/kyiv-kishinev/"), ("Кишинів → Київ", "/kishinev-kyiv/"), ("Німеччина", "/ukraine-germany/"), ("Нідерланди", "/ukraine-netherlands/"), ("Бельгія", "/ukraine-belgium/"), ("Польща", "/ukraine-poland/"), ("Трансфер в аеропорт Кишинева", "/transfer-aeroport-kyshyniv/")]) +
            col("Інформація", [("Автопарк", "/fleet/"), ("Багаж і повернення", "/info/"), ("Часті запитання", "/info/#faq"), ("Замовити поїздку", "/order/")]) +
            col("Контакти", [("[+380 XX XXX XX XX]", "tel:+380000000000"), ("Написати в WhatsApp", LINKS["wa"]), ("Написати в Telegram", LINKS["tg"]), ("Написати у Viber", LINKS["vb"]), ("[EMAIL]", "/contacts/"), ("Instagram", "https://www.instagram.com/stastsipkovskyi"), ("TikTok", "https://www.tiktok.com/@stastsipkovskyi"), ("пн–пт 09:00–18:00, сб 11:00–15:00", "/contacts/")]))
    brand = ('<div style="flex:2 1 300px;min-width:0"><span class="gt" style="font-family:%s;font-weight:600;font-size:40px;letter-spacing:8px">SBUS</span>'
             '<p style="margin:16px 0 0;font-size:14px;line-height:1.7;color:%s;max-width:320px">Пасажирські перевезення на мікроавтобусах підвищеного комфорту: Україна — Молдова — Європа.</p></div>') % (SERIF, MUTE)
    return ('<footer style="border-top:1px solid %s;background:#07090E"><div style="max-width:1200px;margin:0 auto;padding:72px 32px 32px">'
            '<div style="display:flex;flex-wrap:wrap;gap:48px">%s%s</div>'
            '<div style="margin-top:56px;padding-top:24px;border-top:1px solid %s;display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;font-size:13px;color:%s">'
            '<span>© SBUS. Усі права захищено.</span><span style="display:flex;gap:24px"><a class="nl" href="/privacy/">Політика конфіденційності</a></span></div></div></footer>') % (LINE, brand, cols, LINE, MUTE)


# ---------------------------------------------------------------- direction pages
def dir_title(d):
    return "%s → %s" % (d["frm"], d["to"])


def dir_meta(d):
    t = dir_title(d)
    if d["kind"] == "md":
        return ("%s — %s: перевезення пасажирів на мікроавтобусі | SBUS" % (d["frm"], d["to"]),
                "Регулярні рейси %s — %s на мікроавтобусах підвищеного комфорту. Wi-Fi, кондиціонер, багаж у вартості. Залиште заявку — менеджер зателефонує." % (d["frm"], d["to"]))
    c = d["country"]
    if d["kind"] == "out":
        return ("Перевезення з України до %s: Київ, Харків, Полтава | SBUS" % GEN[c],
                "Пасажирські перевезення з Києва, Харкова та Полтави до %s на мікроавтобусах. Wi-Fi, кондиціонер, багаж у вартості. Залиште заявку." % GEN[c])
    return ("Перевезення з %s в Україну: Київ, Харків, Полтава | SBUS" % GEN[c],
            "Пасажирські перевезення з %s до Києва, Харкова та Полтави на мікроавтобусах. Wi-Fi, кондиціонер, багаж у вартості. Залиште заявку." % GEN[c])


def dir_lede(d):
    if d["kind"] == "md":
        return "Регулярні рейси %s — %s на мікроавтобусах підвищеного комфорту. Забір і висадка за домовленістю." % (d["frm"], d["to"])
    c = d["country"]
    if d["kind"] == "out":
        return "З Києва, Харкова та Полтави до %s на мікроавтобусах підвищеного комфорту. Забір і висадка за домовленістю." % GEN[c]
    return "З %s до Києва, Харкова та Полтави на мікроавтобусах підвищеного комфорту. Забір і висадка за домовленістю." % GEN[c]


def dir_stops(d):
    if d["kind"] == "md":
        return [(d["frm"], "Посадка · [АДРЕСА]"), ("[Проміжні міста]", "Посадка · за домовленістю"), ("Кордон", "Перетин кордону"), (d["to"], "Висадка · [АДРЕСА]")]
    c = d["country"]
    if d["kind"] == "out":
        return [("Київ", "Посадка · [АДРЕСА]"), ("Харків / Полтава", "Посадка · [АДРЕСА]"), ("Кордон", "Перетин кордону"), (c, "Висадка · [МІСТА]")]
    return [(c, "Посадка · [МІСТА]"), ("Кордон", "Перетин кордону"), ("Київ", "Висадка · [АДРЕСА]"), ("Харків / Полтава", "Висадка · [АДРЕСА]")]


def dir_tabs_site(d):
    p = DBY[d["pair"]]
    pills = [d, p] if d["kind"] != "back" and not (d["kind"] == "md" and d["slug"] == "kishinev-kyiv") else [p, d]
    out = ""
    for x in pills:
        if x["slug"] == d["slug"]:
            out += '<a href="/%s/" aria-current="page" style="display:inline-flex;align-items:center;min-height:48px;padding:0 28px;border-radius:999px;font-weight:800;font-size:15px;background:%s;color:#14100A">%s</a>' % (x["slug"], GBTN, dir_title(x))
        else:
            out += '<a class="gh" href="/%s/" style="display:inline-flex;align-items:center;min-height:48px;padding:0 28px;border-radius:999px;font-weight:700;font-size:15px;border:1px solid rgba(232,193,112,.5);color:%s">%s</a>' % (x["slug"], GOLD, dir_title(x))
    return '<div class="fu d2" style="display:flex;flex-wrap:wrap;gap:12px;margin:0 0 32px">%s</div>' % out


MD_ROUTES = [["Київ", "Житомир", "Бердичів", "Вінниця", "Могилів-Подільський", "Сороки", "Кишинів"],
             ["Київ", "Біла Церква", "Умань", "Вінниця", "Могилів-Подільський", "Сороки", "Кишинів"]]
UA_STOPS = ["Харків", "Полтава", "Київ", "Житомир", "Львів", "Шегині"]
COVER = {"Польща": [("Північ", "до Варшави та Познані"), ("Південь", "уся територія")],
         "Німеччина": [("Північ", "до Бремена"), ("Південь", "Мюнхен, Саарбрюкен")],
         "Бельгія": [("Покриття", "уся країна")]}


def tl(items, title_px=30):
    """Vertical timeline with a gold dot per stop. items: list of (title, subtitle)."""
    n = "".join(('<div class="rv" style="position:relative;padding:0 0 28px 40px"><span class="pulse" style="position:absolute;left:0;top:6px;width:14px;height:14px;border-radius:50%%;background:%s"></span>'
                 '<h3 style="margin:0;font-family:%s;font-weight:800;font-size:%dpx;line-height:1.2">%s</h3>%s</div>') % (GOLD, SERIF, title_px, a_,
                 ('<p style="margin:6px 0 0;font-size:15px;color:%s">%s</p>' % (MUTE, b_)) if b_ else "") for a_, b_ in items)
    return ('<div style="position:relative"><div class="barY" aria-hidden="true" style="position:absolute;left:6px;top:10px;bottom:34px;width:1px;background:linear-gradient(180deg,%s,rgba(232,193,112,.1))"></div>%s</div>') % (GOLD, n)


def chain(cities):
    return '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px">%s</div>' % '<span aria-hidden="true" style="color:%s">→</span>'.join(
        '<span style="border:1px solid rgba(232,193,112,.35);border-radius:999px;padding:8px 16px;font-size:14px;font-weight:600">%s</span>' % c for c in cities)


def routes_block(d):
    """Eyebrow + heading + city lists for a direction page."""
    if d["kind"] == "md":
        rts = MD_ROUTES if d["slug"] == "kyiv-kishinev" else [list(reversed(r)) for r in MD_ROUTES]
        cols = "".join('<div style="flex:1 1 260px;min-width:0"><p style="margin:0 0 20px;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:%s">Маршрут %d</p>%s</div>' % (GOLD, i + 1, tl([(c, "") for c in r], 24)) for i, r in enumerate(rts))
        return ('<div class="rv">' + eyebrow("Маршрут") + h2("Через які міста їдемо", 44) + '</div><div style="display:flex;flex-wrap:wrap;gap:40px;margin:28px 0 60px">%s</div>' % cols)
    ua = UA_STOPS if d["kind"] == "out" else list(reversed(UA_STOPS))
    out = ('<div class="rv">' + eyebrow("Маршрут") + h2("Міста в Україні", 44) + '</div><div style="margin:28px 0 60px">%s</div>' % tl([(c, "Кордон" if c == "Шегині" else "") for c in ua], 26))
    cov = COVER.get(d["country"])
    if cov:
        rows = "".join('<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;padding:20px 0;border-bottom:1px solid %s;font-size:16px"><strong style="flex:1 1 120px">%s</strong><span style="flex:2 1 220px;color:%s">%s</span></div>' % (LINE, a_, MUTE, b_) for a_, b_ in cov)
        out += ('<div class="rv">' + eyebrow("Покриття") + h2("Куди ми доставляємо" if d["kind"] == "out" else "Звідки забираємо", 44) + '</div><div style="border-top:1px solid %s;margin:24px 0 60px">%s</div>' % (LINE, rows))
    return out


def route_page(d):
    title = dir_title(d)
    chips = "".join('<span class="fu d3" style="display:inline-flex;gap:8px;align-items:center;border:1px solid rgba(232,193,112,.35);border-radius:999px;padding:10px 20px;font-size:14px;font-weight:600">%s</span>' % t for t in ["7 місць", "Багаж у вартості", "Wi-Fi і зарядки"])
    hero = glow_bg(header("route") + container(
        '<p class="fu" style="margin:0 0 28px;font-size:13px;color:%s"><a class="nl" href="/">Головна</a> &nbsp;/&nbsp; <a class="nl" href="/#routes">Напрямки</a> &nbsp;/&nbsp; <span style="color:%s">%s</span></p>' % (MUTE, GOLD, title)
        + '<h1 class="fu d1" style="margin:0 0 28px;font-family:%s;font-weight:800;font-size:84px;line-height:1;letter-spacing:-1px">%s <span aria-hidden="true" class="gt">→</span> %s</h1>' % (SERIF, d["frm"], d["to"])
        + dir_tabs_site(d)
        + '<p class="fu d2" style="margin:0 0 32px;font-size:19px;line-height:1.7;color:%s;max-width:620px">%s</p>' % (MUTE, dir_lede(d))
        + '<div style="display:flex;flex-wrap:wrap;gap:12px">%s</div>' % chips, pad="40px 32px 80px"))

    rows = "".join(('<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;padding:20px 0;border-bottom:1px solid %s;font-size:16px"><strong style="flex:1 1 140px">[День виїзду]</strong><span style="flex:0 0 auto;color:%s">Виїзд [XX:XX]</span></div>') % (LINE, MUTE) for _ in range(3))
    stx = "".join(('<div class="rv" style="position:relative;padding:0 0 40px 48px"><span class="pulse" style="position:absolute;left:0;top:4px;width:16px;height:16px;border-radius:50%%;background:%s"></span><h3 style="margin:0 0 6px;font-family:%s;font-weight:800;font-size:30px">%s</h3><p style="margin:0;font-size:15px;color:%s">%s</p></div>') % (GOLD, SERIF, a_, MUTE, b_) for a_, b_ in dir_stops(d))
    incl = "".join('<li style="display:flex;gap:14px;align-items:center;padding:16px 0;border-bottom:1px solid %s;font-size:16px">%s%s</li>' % (LINE, check_svg(), t) for t in ["Одне місце багажу до 20 кг", "Ручна поклажа до 5 кг", "Wi-Fi, USB та Type-C", "Кондиціонер, обігрів, пледи"])
    left = ('<div style="flex:1.6 1 560px;min-width:0">'
            '<div class="rv">' + eyebrow("Розклад") + h2("Дні виїзду", 44) + '</div><div style="border-top:1px solid %s;margin-bottom:80px">%s</div>' % (LINE, rows)
            + routes_block(d)
            + '<div class="rv">' + eyebrow("Комфорт") + h2("Що входить", 44) + '</div><ul style="margin:0;padding:0;list-style:none;border-top:1px solid %s">%s</ul></div>' % (LINE, incl))
    city = ""
    if d["kind"] == "out":
        city = field("r_city", "Звідки", options=["Київ", "Харків", "Полтава", "Житомир", "Львів"])
    elif d["kind"] == "back":
        city = field("r_city", "Куди", options=["Київ", "Харків", "Полтава", "Житомир", "Львів"])
    side = ('<aside class="fu d3" style="flex:1 1 360px;min-width:0"><div style="background:rgba(17,21,31,.92);border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:36px;box-shadow:0 40px 90px rgba(0,0,0,.5)">'
            '<p style="margin:0 0 8px;font-size:12px;letter-spacing:2.5px;text-transform:uppercase;color:%s">%s</p><h2 style="margin:0 0 24px;font-family:%s;font-size:34px;font-weight:800;line-height:1.1">Залишити заявку</h2>'
            '<form class="lead" novalidate style="display:flex;flex-direction:column;gap:16px"><input type="hidden" name="route" value="%s">%s%s%s%s%s%s'
            '<p style="margin:0;font-size:13px;line-height:1.6;color:%s">Менеджер зателефонує й підтвердить деталі поїздки.</p></form></div></aside>') % (
        GOLD, title, SERIF, esc_attr(title),
        field("r_name", "Ім'я"), field("r_tel", "Телефон", kind="tel", ph_text="+380"), city, field("r_date", "Дата", kind="date"), field("r_seats", "Місць", options=["1", "2", "3", "4", "5", "6", "7"]),
        submit_btn("Залишити заявку"), MUTE)
    body_main = '<section style="padding:40px 0 120px">' + container('<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:flex-start">%s%s</div>' % (left, side)) + '</section>'

    order = ["kyiv-kishinev", "kishinev-kyiv", "ukraine-germany", "ukraine-netherlands", "ukraine-belgium", "ukraine-poland"]
    others = [s for s in order if s not in (d["slug"], d["pair"])][:4]
    other = "".join(('<a class="card" href="/%s/" style="flex:1 1 240px;min-width:0;background:%s;border:1px solid %s;border-radius:24px;padding:28px;display:flex;justify-content:space-between;align-items:center;gap:12px"><span style="font-family:%s;font-size:24px;font-weight:800">%s</span>%s</a>') % (s, SURF, LINE, SERIF, dir_title(DBY[s]), arrow_svg()) for s in others)
    if d["kind"] == "md":
        other = ('<a class="card" href="/transfer-aeroport-kyshyniv/" style="flex:1 1 100%%;min-width:0;background:%s;border:1px solid rgba(232,193,112,.35);border-radius:24px;padding:28px;display:flex;justify-content:space-between;align-items:center;gap:12px">'
                 '<span style="font-family:%s;font-size:26px;font-weight:800">Трансфер Київ — аеропорт Кишинева та назад</span>%s</a>') % (SURF, SERIF, arrow_svg()) + other
    more = '<section style="padding:0 0 120px">' + container('<div class="rv">' + eyebrow("Інші напрямки") + '</div><div style="display:flex;flex-wrap:wrap;gap:20px">%s</div>' % other) + '</section>'
    return page(dir_meta(d)[0], hero + body_main + more + contact_strip() + footer())


def airport():
    chips = ""
    hero = glow_bg(header("route") + container(
        '<p class="fu" style="margin:0 0 28px;font-size:13px;color:%s"><a class="nl" href="/">Головна</a> &nbsp;/&nbsp; <a class="nl" href="/kyiv-kishinev/">Київ — Кишинів</a> &nbsp;/&nbsp; <span style="color:%s">Трансфер в аеропорт</span></p>' % (MUTE, GOLD)
        + '<h1 class="fu d1" style="margin:0 0 24px;font-family:%s;font-weight:800;font-size:68px;line-height:1.05;letter-spacing:-1px">Трансфер Київ — аеропорт Кишинева <span class="gt">та назад</span></h1>' % SERIF
        + '<p class="fu d2" style="margin:0 0 32px;font-size:19px;line-height:1.7;color:%s;max-width:620px">Мікроавтобус на 7 пасажирських місць. Веземо в обидва боки.</p>' % MUTE
        + '<div class="fu d3" style="display:flex;flex-wrap:wrap;gap:12px">%s%s%s%s%s</div>' % (
            ghost("Зателефонувати", "tel:+380000000000", 52), ghost("Viber", LINKS["vb"], 52), ghost("Telegram", LINKS["tg"], 52), ghost("WhatsApp", LINKS["wa"], 52), btn("Замовити поїздку", "#order", h=52)),
        pad="40px 32px 80px"))
    li = lambda arr: "".join('<li style="display:flex;gap:14px;align-items:center;padding:16px 0;border-bottom:1px solid %s;font-size:16px">%s%s</li>' % (LINE, check_svg(), t) for t in arr)
    salon = ["Volkswagen Crafter, 7 пасажирських місць", "Крісла з регулюванням спинки", "Кондиціонер та обігрів", "Wi-Fi, зарядки USB і Type-C", "Пледи"]
    steps = [("Заявка", "Залиште заявку на сайті або зателефонуйте."), ("Підтвердження", "Ми зв'яжемося з вами та уточнимо маршрут, дату, час і ціну.")]
    stx = "".join('<div style="flex:1 1 240px;min-width:0;padding-top:20px;border-top:1px solid rgba(232,193,112,.4)"><span class="gt" style="font-family:%s;font-size:44px;font-weight:800;line-height:1">0%d</span><h3 style="margin:10px 0 6px;font-size:18px;font-weight:700">%s</h3><p style="margin:0;font-size:15px;line-height:1.7;color:%s">%s</p></div>' % (SERIF, i + 1, a, MUTE, b) for i, (a, b) in enumerate(steps))
    left = ('<div style="flex:1.6 1 560px;min-width:0">'
            '<div class="rv">' + eyebrow("Комфорт") + h2("У салоні", 44) + '</div>'
            '<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:stretch;margin:24px 0 72px"><ul style="flex:1 1 300px;min-width:0;margin:0;padding:0;list-style:none;border-top:1px solid %s">%s</ul><div style="flex:1 1 260px;min-width:0">%s</div></div>' % (LINE, li(salon), ph("Салон мікроавтобуса", 360, src="salon-aisle.jpg", pos="50% 55%"))
            + '<div class="rv">' + eyebrow("Маршрут") + h2("Через які міста їдемо", 44) + '</div><div style="display:flex;flex-direction:column;gap:20px;margin:24px 0 72px">%s%s</div>' % (chain(MD_ROUTES[0][:-1] + ["Кишинів (аеропорт)"]), chain(MD_ROUTES[1][:-1] + ["Кишинів (аеропорт)"]))
            + '<div class="rv">' + eyebrow("Бронювання") + h2("Як забронювати", 44) + '</div><div style="display:flex;flex-wrap:wrap;gap:28px;margin:24px 0 72px">%s</div>' % stx
            + '<div class="rv">' + eyebrow("Багаж") + h2("Багаж", 44) + '</div><p style="margin:20px 0 0;font-size:17px;line-height:1.8;color:%s;max-width:620px">У вартість входить 1 місце до 20 кг і ручна поклажа до 5 кг. Понад норму: 1,5 євро за кілограм. Перевезення тварин і техніки обговорюємо окремо.</p></div>' % MUTE)
    side = ('<aside id="order" class="fu d3" style="flex:1 1 360px;min-width:0;scroll-margin-top:24px"><div style="background:rgba(17,21,31,.92);border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:36px;box-shadow:0 40px 90px rgba(0,0,0,.5)">'
            '<p style="margin:0 0 8px;font-size:12px;letter-spacing:2.5px;text-transform:uppercase;color:%s">Трансфер</p><h2 style="margin:0 0 24px;font-family:%s;font-size:34px;font-weight:800;line-height:1.1">Замовити поїздку</h2>'
            '<form class="lead" novalidate style="display:flex;flex-direction:column;gap:16px"><input type="hidden" name="route" value="Трансфер: аеропорт Кишинева">%s%s%s%s%s%s%s'
            '<p style="margin:0;font-size:13px;line-height:1.6;color:%s">Менеджер зателефонує й підтвердить деталі поїздки.</p></form></div></aside>') % (
        GOLD, SERIF,
        field("a_name", "Ім'я"), field("a_tel", "Телефон", kind="tel", ph_text="+380"),
        field("a_dir", "Напрямок", options=["В аеропорт", "З аеропорту"]), field("a_date", "Дата", kind="date"),
        field("a_flight", "Номер рейсу", ph_text="Наприклад, W6 1234"), field("a_seats", "Кількість пасажирів", options=["1", "2", "3", "4", "5", "6", "7"]),
        field("a_msg", "Коментар", rows=3, ph_text="Багаж, діти, побажання") + submit_btn("Замовити поїздку"), MUTE)
    main = '<section style="padding:40px 0 120px">' + container('<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:flex-start">%s%s</div>' % (left, side)) + '</section>'
    return page("Трансфер Київ — аеропорт Кишинева та назад | SBUS", hero + main + contact_strip() + footer())


def order():
    cities = ["Київ", "Харків", "Полтава", "Кишинів", "Німеччина", "Нідерланди", "Бельгія", "Польща"]
    form = ('<form class="lead fu d3" novalidate style="flex:1.5 1 520px;min-width:0;background:rgba(17,21,31,.92);border:1px solid %s;border-radius:32px;padding:44px;display:flex;flex-direction:column;gap:24px">'
            '<h2 style="margin:0;font-family:%s;font-weight:800;font-size:40px">Дані заявки</h2>'
            '<div style="display:flex;flex-wrap:wrap;gap:20px">%s%s</div><div style="display:flex;flex-wrap:wrap;gap:20px">%s%s</div><div style="display:flex;flex-wrap:wrap;gap:20px">%s%s</div>%s%s'
            '<div style="display:flex;align-items:flex-start;gap:12px;font-size:13px;line-height:1.6;color:%s"><input id="b_ok" name="consent" type="checkbox" required style="width:20px;height:20px;margin-top:2px;accent-color:#E8C170"><label for="b_ok">Погоджуюсь на обробку персональних даних згідно з <a class="nl" href="/privacy/" style="color:#E8C170">політикою конфіденційності</a>.</label></div>%s</form>') % (
        LINE, SERIF,
        field("b_name", "Ім'я"), field("b_tel", "Телефон", kind="tel", ph_text="+380"),
        field("b_from", "Звідки", options=cities), field("b_to", "Куди", options=cities[3:] + cities[:3]),
        field("b_date", "Дата виїзду", kind="date"), field("b_seats", "Кількість місць", options=["1", "2", "3", "4", "5", "6", "7"]),
        field("b_pick", "Адреса посадки", ph_text="Місто, вулиця"),
        field("b_msg", "Коментар", rows=3, ph_text="Багаж, діти, побажання"), MUTE, submit_btn("Надіслати заявку", h=60))
    steps = "".join(('<div style="padding:20px 0;border-top:1px solid %s"><span class="gt" style="font-family:%s;font-size:40px;font-weight:800;line-height:1">0%d</span><h3 style="margin:8px 0 6px;font-size:17px;font-weight:700">%s</h3><p style="margin:0;font-size:14px;line-height:1.7;color:%s">%s</p></div>') % (LINE, SERIF, i + 1, a, MUTE, b) for i, (a, b) in enumerate([("Передзвонимо", "Менеджер зв'яжеться з вами найближчим часом."), ("Підтвердимо", "Уточнимо рейс, час і місце посадки."), ("Надішлемо деталі", "Контакти водія та номер автомобіля.")]))
    summary = ('<aside class="fu d4" style="flex:1 1 340px;min-width:0"><div style="border:1px solid rgba(232,193,112,.35);border-radius:32px;padding:36px;background:radial-gradient(ellipse at 100%% 0%%,rgba(232,193,112,.16),transparent 55%%),%s">'
               '<p style="margin:0 0 12px;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:%s">Що далі</p>%s</div></aside>') % (SURF, GOLD, steps)
    hero = glow_bg(header("") + container(
        '<h1 class="fu" style="margin:24px 0 12px;font-family:%s;font-weight:800;font-size:68px;line-height:1">Замовити <em class="gt" style="font-style:normal">поїздку</em></h1>' % SERIF
        + '<p class="fu d1" style="margin:0 0 48px;font-size:18px;color:%s">Кілька полів — і ми з вами зв\'яжемось.</p>' % MUTE
        + '<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">%s%s</div>' % (form, summary), pad="24px 32px 120px"))
    return page("Замовити поїздку | SBUS", hero + contact_strip() + footer())


def privacy():
    def p(t):
        return '<p style="margin:0 0 20px;font-size:16px;line-height:1.8;color:%s">%s</p>' % (MUTE, t)
    body = (p("Ця сторінка описує, які дані ми збираємо через форми на сайті та як їх використовуємо. [УТОЧНИТИ: повні реквізити та текст політики з юристом.]")
            + '<h2 style="margin:36px 0 16px;font-family:%s;font-size:28px;font-weight:800">Які дані ми збираємо</h2>' % SERIF
            + p("Ім'я, номер телефону, маршрут, дата поїздки, кількість місць, адреса посадки та коментар, які ви вказуєте у формі заявки.")
            + '<h2 style="margin:36px 0 16px;font-family:%s;font-size:28px;font-weight:800">Навіщо</h2>' % SERIF
            + p("Лише для того, щоб зв'язатися з вами, підтвердити рейс і організувати перевезення.")
            + '<h2 style="margin:36px 0 16px;font-family:%s;font-size:28px;font-weight:800">Зберігання і передача</h2>' % SERIF
            + p("Заявка надсилається нашим менеджерам. Ми не продаємо ваші дані третім особам. [УТОЧНИТИ: строки зберігання, контакт для запитів на видалення даних.]"))
    hero = glow_bg(header("") + container(
        '<h1 class="fu" style="margin:24px 0 40px;font-family:%s;font-weight:800;font-size:64px;line-height:1.05">Політика <em class="gt" style="font-style:normal">конфіденційності</em></h1>' % SERIF + body, mw=880, pad="24px 32px 120px"))
    return page("Політика конфіденційності | SBUS", hero + footer())


def notfound():
    hero = glow_bg(header("") + container(
        '<div style="text-align:center;padding:80px 0 140px"><p class="gt" style="margin:0;font-family:%s;font-size:140px;font-weight:800;line-height:1">404</p>'
        '<h1 style="margin:16px 0 20px;font-family:%s;font-size:44px;font-weight:800">Сторінку не знайдено</h1>'
        '<p style="margin:0 0 32px;color:%s;font-size:17px">Перевірте адресу або поверніться на головну.</p>%s</div>' % (SERIF, SERIF, MUTE, btn("На головну", "/"))))
    return page("Сторінку не знайдено | SBUS", hero + footer())


# ---------------------------------------------------------------- static files + main
LEAD_JS = r'''// Cloudflare Pages Function: POST /api/lead -> message in Telegram.
// Variables and Secrets (Cloudflare -> Pages project -> Settings):
//   TELEGRAM_BOT_TOKEN  token from @BotFather (Secret)
//   TELEGRAM_CHAT_ID    chat id that should receive leads

const FIELDS = [
  ['route', 'Напрямок'],
  ['city', 'Місто'],
  ['from', 'Звідки'],
  ['to', 'Куди'],
  ['date', 'Дата'],
  ['seats', 'Місць'],
  ['name', "Ім'я"],
  ['tel', 'Телефон'],
  ['pick', 'Адреса посадки'],
  ['dir', 'Напрямок трансферу'],
  ['flight', 'Номер рейсу'],
  ['lang', 'Мова сайту'],
  ['msg', 'Коментар'],
  ['page', 'Сторінка'],
  ['utm_source', 'utm_source'],
  ['utm_medium', 'utm_medium'],
  ['utm_campaign', 'utm_campaign'],
  ['utm_term', 'utm_term'],
  ['utm_content', 'utm_content'],
  ['gclid', 'gclid'],
  ['fbclid', 'fbclid'],
];

const esc = (s) => String(s).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8' } });

export async function onRequestPost({ request, env }) {
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, error: 'bad_json' }, 400);
  }
  if (data.hp) return json({ ok: true }); // honeypot
  const tel = String(data.tel || '').trim();
  if (tel.length < 5 || tel.length > 120) return json({ ok: false, error: 'tel' }, 400);
  if (!env.TELEGRAM_BOT_TOKEN || !env.TELEGRAM_CHAT_ID) return json({ ok: false, error: 'not_configured' }, 500);

  const lines = ['<b>Нова заявка SBUS</b>'];
  for (const [key, label] of FIELDS) {
    const v = String(data[key] || '').trim().slice(0, 500);
    if (v) lines.push(`${label}: ${esc(v)}`);
  }
  const country = request.cf && request.cf.country;
  if (country) lines.push(`Країна: ${esc(country)}`);

  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT_ID, text: lines.join('\n'), parse_mode: 'HTML', disable_web_page_preview: true }),
  });
  if (!r.ok) return json({ ok: false, error: 'telegram' }, 502);
  return json({ ok: true });
}

export async function onRequest() {
  return json({ ok: false, error: 'method' }, 405);
}
'''

APP_JS = r'''(function () {
  var RU = document.documentElement.lang === 'ru';
  var T = RU ? { consent: 'Подтвердите согласие на обработку данных.', tel: 'Укажите, пожалуйста, номер телефона.', fail: 'Не удалось отправить. Позвоните нам или напишите в мессенджер.', net: 'Ошибка сети. Позвоните нам или напишите в мессенджер.', ty: '/ru/thank-you/' } : { consent: 'Підтвердіть згоду на обробку даних.', tel: 'Вкажіть, будь ласка, номер телефону.', fail: 'Не вдалося надіслати. Зателефонуйте нам або напишіть у месенджер.', net: 'Помилка мережі. Зателефонуйте нам або напишіть у месенджер.', ty: '/thank-you/' };
  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
  var q = new URLSearchParams(location.search);
  KEYS.forEach(function (k) {
    var v = q.get(k);
    if (v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  });

  // Prefill the order form from the home search (?from=..&to=..&date=..&seats=..)
  ['from', 'to', 'date', 'seats'].forEach(function (k) {
    var v = q.get(k);
    var el = document.querySelector('form.lead [name="' + k + '"]');
    if (!v || !el) return;
    if (el.tagName === 'SELECT') {
      for (var i = 0; i < el.options.length; i++) {
        if (el.options[i].text === v) { el.selectedIndex = i; break; }
      }
    } else { el.value = v; }
  });

  document.querySelectorAll('form.lead').forEach(function (form) {
    var msg = form.querySelector('.lead-msg');
    var btn = form.querySelector('button[type="submit"]');
    function show(text, ok) {
      if (!msg) return;
      msg.textContent = text;
      msg.className = 'lead-msg' + (ok ? ' ok' : '');
      msg.hidden = false;
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = String(v); });
      var consent = form.querySelector('[name="consent"]');
      if (consent && !consent.checked) { show(T.consent, false); return; }
      if (!data.tel || data.tel.replace(/\D/g, '').length < 7) { show(T.tel, false); return; }
      data.page = location.pathname;
      data.lang = RU ? 'ru' : 'uk';
      KEYS.forEach(function (k) {
        var v = '';
        try { v = sessionStorage.getItem(k) || ''; } catch (e2) {}
        if (v) data[k] = v;
      });
      if (btn) btn.disabled = true;
      fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok && j.ok }; }); })
        .then(function (res) {
          if (res.ok) { location.href = T.ty; return; }
          show(T.fail, false);
          if (btn) btn.disabled = false;
        })
        .catch(function () {
          show(T.net, false);
          if (btn) btn.disabled = false;
        });
    });
  });
})();
'''

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0A0C12"/><text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-size="34" font-weight="700" fill="#E8C170">S</text></svg>\n'


def apply_config(html_):
    html_ = html_.replace("[+380 XX XXX XX XX]", CONFIG["phone"]).replace("tel:+380000000000", "tel:" + CONFIG["tel"])
    html_ = html_.replace("[EMAIL]", CONFIG["email"]).replace("[АДРЕСА ОФІСУ]", CONFIG["address"])
    return html_


def write(path, content):
    full = os.path.join(OUTDIR, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)



# ---------------------------------------------------------------- RU version (/ru/...)
RU_MAP = {}
_ru_path = os.path.join(HERE, "ru.json")
if os.path.exists(_ru_path):
    with open(_ru_path, encoding="utf-8") as _f:
        RU_MAP = json.load(_f)
RU_MISSING = []

_TEXT_RE = re.compile(r">([^<>]+)<")
_ATTR_RE = re.compile(r'(placeholder|aria-label|alt|title|content|value)="([^"]*)"')


def _tr(seg):
    core = seg.strip()
    if not core or not re.search(r"[А-Яа-яІіЇїЄєҐґ]", core):
        return seg
    if core in RU_MAP:
        return seg.replace(core, RU_MAP[core])
    if core not in RU_MISSING:
        RU_MISSING.append(core)
    return seg


def to_ru(html_):
    html_ = _TEXT_RE.sub(lambda m: ">" + _tr(m.group(1)) + "<", html_)
    html_ = _ATTR_RE.sub(lambda m: '%s="%s"' % (m.group(1), _tr(m.group(2))), html_)

    def link(m):
        u = m.group(2)
        if u.startswith(("/assets/", "/api/", "/favicon", "//")) or not u.startswith("/"):
            return m.group(0)
        return '%s="/ru%s"' % (m.group(1), u)
    return re.sub(r'(href|action)="(/[^"]*)"', link, html_)


def lang_finish(html_, path, lang):
    uk_url = CONFIG["site"] + path
    ru_url = CONFIG["site"] + "/ru" + path
    if lang == "ru":
        html_ = html_.replace('<html lang="uk">', '<html lang="ru">').replace('content="uk_UA"', 'content="ru_RU"')
        html_ = html_.replace('rel="canonical" href="%s"' % uk_url, 'rel="canonical" href="%s"' % ru_url).replace('og:url" content="%s"' % uk_url, 'og:url" content="%s"' % ru_url)
    on = "color:%s;font-weight:800" % GOLD
    off = "color:%s" % MUTE
    if path == "/404.html":
        sw, hl = "", ""
    else:
        sw = ('<span style="display:flex;gap:8px;font-size:13px;letter-spacing:1px"><a href="%s" hreflang="uk" lang="uk" style="%s">УК</a><span style="color:%s">/</span><a href="/ru%s" hreflang="ru" lang="ru" style="%s">РУ</a></span>'
              % (path, on if lang == "uk" else off, MUTE, path, on if lang == "ru" else off))
        hl = ('<link rel="alternate" hreflang="uk" href="%s"><link rel="alternate" hreflang="ru" href="%s"><link rel="alternate" hreflang="x-default" href="%s">' % (uk_url, ru_url, uk_url))
    return html_.replace("@@LANGSW@@", sw).replace("@@HREFLANG@@", hl)


def build():
    pages = []  # (path, fn, title, desc, noindex)
    pages.append(("/", home, "SBUS — пасажирські перевезення: Україна, Молдова, Європа",
                  "Комфортні перевезення пасажирів на мікроавтобусах: Київ — Кишинів, з України до Німеччини, Нідерландів, Бельгії та Польщі. Залиште заявку.", False))
    for d in DIRS:
        t, desc = dir_meta(d)
        pages.append(("/%s/" % d["slug"], (lambda d=d: route_page(d)), t, desc, False))
    pages += [
        ("/transfer-aeroport-kyshyniv/", airport, "Трансфер Київ — аеропорт Кишинева та назад | SBUS", "Веземо з Києва в аеропорт Кишинева та з аеропорту до Києва. Мікроавтобус на 7 пасажирських місць. Залиште заявку або зателефонуйте.", False),
        ("/fleet/", fleet, "Автопарк SBUS — мікроавтобуси підвищеного комфорту", "Мікроавтобуси на 7 місць: кондиціонер, обігрів, Wi-Fi, USB і Type-C, пледи. Регулярне технічне обслуговування.", False),
        ("/info/", info, "Багаж і повернення квитків | SBUS", "Правила перевезення багажу, умови повернення квитків і відповіді на часті запитання.", False),
        ("/contacts/", contacts, "Контакти SBUS — телефон, Telegram, WhatsApp, Viber", "Зв'яжіться з нами: телефон, Telegram, WhatsApp, Viber. Підберемо рейс і підтвердимо деталі поїздки.", False),
        ("/order/", order, "Замовити поїздку | SBUS", "Залиште заявку на поїздку: маршрут, дата, кількість місць. Менеджер зателефонує й підтвердить деталі.", False),
        ("/thank-you/", thanks, "Заявку прийнято | SBUS", "Дякуємо! Ми отримали вашу заявку.", True),
        ("/privacy/", privacy, "Політика конфіденційності | SBUS", "Як ми обробляємо дані, які ви залишаєте у формах на сайті.", False),
    ]
    sitemap = []
    for path, fn, title, desc, noindex in pages:
        META.clear()
        META.update(path=path, desc=desc, noindex=noindex)
        html_ = apply_config(fn())
        # canvas page() sets its own <title>; the site page() already took the title from route_page/others,
        # so make sure the per-page title is the one defined here.
        html_ = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc_attr(title), html_, count=1)
        ru_html = lang_finish(to_ru(html_), path, "ru")
        write(path.strip("/") + "/index.html" if path != "/" else "index.html", lang_finish(html_, path, "uk"))
        write("ru/" + path.strip("/") + "/index.html" if path != "/" else "ru/index.html", ru_html)
        if not noindex:
            sitemap.append(CONFIG["site"] + path)
            sitemap.append(CONFIG["site"] + "/ru" + path)
    META.clear(); META.update(path="/404.html", desc="Сторінку не знайдено", noindex=True)
    write("404.html", lang_finish(apply_config(notfound()), "/404.html", "uk"))
    write("assets/style.css", CSS + EXTRA_CSS)
    write("assets/app.js", APP_JS)
    write("functions/api/lead.js", LEAD_JS)
    write("favicon.svg", FAVICON)
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: %s/sitemap.xml\n" % CONFIG["site"])
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join("  <url><loc>%s</loc></url>\n" % u for u in sitemap) + "</urlset>\n")
    write("_headers", "/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    if "--dump-ru" in sys.argv:
        with open("/tmp/ru_missing.json", "w", encoding="utf-8") as f:
            json.dump(RU_MISSING, f, ensure_ascii=False, indent=0)
    print("built %d pages (x2 langs) -> %s; untranslated: %d" % (len(pages) + 1, OUTDIR, len(RU_MISSING)))


if __name__ == "__main__":
    build()
