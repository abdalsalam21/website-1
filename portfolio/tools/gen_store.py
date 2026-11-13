"""Generate the static home / shop / product pages for the portfolio stores.

Usage: python3 gen_store.py  (writes portfolio/sites/<slug>/*.html)
Each site expects its photos at portfolio/sites/<slug>/img/<key>.jpg
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), '..', 'sites')

ICON = {
    'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    'heart': '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    'bag': '<path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
}

STORES = [
    dict(
        slug='kave', brand='KAVÉ', domain='kave-shoes.com', lang='en',
        fonts='family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600',
        display="'Instrument Serif',serif", body="'Inter Tight',sans-serif", display_case='none', logo_spacing='.28em',
        bg='#F3EFEA', surface='#E9E3DB', ink='#1B1A18', muted='#625C55', line='#DCD5CC', accent='#A4462A', on_accent='#fff', dark='#1B1A18', dark_fg='#EDE7DF',
        ann='Free shipping on orders over $150 · 60-day returns',
        nav=['New', 'Women', 'Men', 'Journal'],
        eyebrow='Spring / Summer 2026', h1='Made to <em>walk</em> the long way.',
        lead='Handcrafted leather shoes from a small workshop — resoled, repaired and worn for decades.',
        cta=['Shop the collection', 'Our workshop'],
        hero='shoes-hero', hero_pos='60% 50%',
        products=[
            ('shoes-loafer', 'Penny Loafer', 'Loafers', 245, ['#151515', '#7B4A2B', '#3B2A22'], 'Black calf', 'Bestseller'),
            ('shoes-chelsea', 'Suede Chelsea Boot', 'Boots', 289, ['#B98A5E', '#3B2A22', '#151515'], 'Tobacco suede', 'New'),
            ('shoes-sneaker', 'Court Sneaker', 'Sneakers', 175, ['#F4F2EE', '#151515', '#CDBA9A'], 'Off-white', ''),
            ('shoes-slingback', 'Satin Slingback', 'Heels', 260, ['#D9C4A5', '#151515', '#7A1F2B'], 'Champagne satin', 'New'),
        ],
        sizes=['38', '39', '40', '41', '42', '43', '44'], size_on='41', size_out='38',
        cats=['All shoes', 'Loafers', 'Boots', 'Sneakers', 'Heels', 'Sandals'],
        values=[('Goodyear-welted', 'Every pair can be resoled in our workshop, again and again.'), ('Full-grain leather', 'Vegetable-tanned hides from family tanneries in Italy and Spain.'), ('Free resizing', 'Wrong size? Exchange it free within 60 days.')],
        offer=('The Resole Programme', 'Send back any KAVÉ pair after a year of wear and we will resole it for free.'),
        desc='Hand-lasted penny loafer in polished calf leather with a Goodyear-welted leather sole and a cushioned footbed. Breaks in to the shape of your foot.',
        currency='$',
    ),
    dict(
        slug='oaklin', brand='OAKLIN', domain='oaklin.studio', lang='en',
        fonts='family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=DM+Sans:wght@400;500;600',
        display="'Cormorant Garamond',serif", body="'DM Sans',sans-serif", display_case='none', logo_spacing='.36em',
        bg='#F4F1EC', surface='#EAE5DD', ink='#22231E', muted='#5F6056', line='#DDD7CD', accent='#5D6146', on_accent='#fff', dark='#2B2C25', dark_fg='#ECE8E0',
        ann='Complimentary white-glove delivery on orders over $1,500',
        nav=['Living', 'Dining', 'Bedroom', 'Studio'],
        eyebrow='The Quiet Room Collection', h1='Furniture for <em>slow</em> living.',
        lead='Solid oak, walnut and natural stone — designed in our studio, made by hand to last generations.',
        cta=['Explore the collection', 'Book a showroom visit'],
        hero='furniture-hero', hero_pos='50% 60%',
        products=[
            ('furniture-armchair', 'Boucle Lounge Chair', 'Armchairs', 1290, ['#EDE6DA', '#A89A86', '#3F3A33'], 'Ivory boucle', 'New'),
            ('furniture-chair', 'Arc Dining Chair', 'Dining chairs', 420, ['#D2B48C', '#5A3B2A', '#22231E'], 'Natural oak', 'Bestseller'),
            ('furniture-sideboard', 'Fluted Sideboard', 'Storage', 2450, ['#5A3B2A', '#D2B48C', '#22231E'], 'Walnut', ''),
            ('furniture-table', 'Travertine Coffee Table', 'Tables', 1680, ['#D9CDB8', '#8C8378'], 'Classic travertine', 'New'),
        ],
        sizes=['Small', 'Medium', 'Large'], size_on='Medium', size_out='',
        cats=['All furniture', 'Sofas', 'Armchairs', 'Dining chairs', 'Tables', 'Storage'],
        values=[('Solid wood only', 'FSC-certified oak and walnut — no veneers, no particle board.'), ('Made to order', 'Each piece is crafted for you in 6–8 weeks.'), ('10-year guarantee', 'Frames and joinery guaranteed for a decade.')],
        offer=('Visit the showroom', 'Sit, touch and compare every fabric and finish with our designers.'),
        desc='A rounded lounge chair upholstered in thick Italian boucle, on a solid oak base. Deep seat, high-resilience foam and feather-wrapped cushions.',
        currency='$',
    ),
    dict(
        slug='aurelia', brand='AURÉLIA', domain='aurelia-fine.com', lang='en',
        fonts='family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..600;1,6..96,400&family=Jost:wght@400;500;600',
        display="'Bodoni Moda',serif", body="'Jost',sans-serif", display_case='none', logo_spacing='.34em',
        bg='#14110E', surface='#201B16', ink='#F2EBDD', muted='#B5AA98', line='#3A3128', accent='#C9A45C', on_accent='#14110E', dark='#0D0B09', dark_fg='#E8DFCF',
        ann='Complimentary engraving and insured delivery worldwide',
        nav=['Rings', 'Necklaces', 'Earrings', 'Bridal'],
        eyebrow='18k Gold · Fine Jewellery', h1='Gold that <em>stays</em> with you.',
        lead='Recycled 18k gold and conflict-free diamonds, hand-finished by master jewellers in our atelier.',
        cta=['Discover the collection', 'Book an appointment'],
        hero='gold-hero', hero_pos='50% 40%',
        products=[
            ('gold-ring', 'Solitaire Ring', 'Rings', 3450, ['#D4AF37', '#E8E2D6', '#E6B8A2'], '18k yellow gold', 'Bestseller'),
            ('gold-necklace', 'Paperclip Chain', 'Necklaces', 1290, ['#D4AF37', '#E8E2D6', '#E6B8A2'], '18k yellow gold', 'New'),
            ('gold-hoops', 'Sculpted Hoops', 'Earrings', 980, ['#D4AF37', '#E8E2D6'], '18k yellow gold', ''),
            ('gold-bangle', 'Rigid Bangle', 'Bracelets', 2150, ['#D4AF37', '#E8E2D6', '#E6B8A2'], '18k yellow gold', 'New'),
        ],
        sizes=['48', '50', '52', '54', '56'], size_on='52', size_out='',
        cats=['All jewellery', 'Rings', 'Necklaces', 'Earrings', 'Bracelets', 'Bridal'],
        values=[('Recycled 18k gold', 'Every piece is cast from certified recycled gold.'), ('Certified diamonds', 'GIA-graded, conflict-free stones with full traceability.'), ('Lifetime care', 'Free cleaning, polishing and resizing for life.')],
        offer=('Bridal by appointment', 'Design your engagement ring one-to-one with our master jeweller.'),
        desc='A classic solitaire in recycled 18k yellow gold, set with a GIA-certified round brilliant diamond in a four-claw setting. Delivered in a signed oak box.',
        currency='$',
    ),
]


def svg(name, s):
    return f'<svg viewBox="0 0 24 24" style="width:20px;height:20px;fill:none;stroke:{s["ink"]};stroke-width:1.5">{ICON[name]}</svg>'


def money(s, n):
    return f'{s["currency"]}{n:,}'


def css(s):
    return f"""@import url('https://fonts.googleapis.com/css2?{s['fonts']}&display=swap');
*{{box-sizing:border-box}}
body{{margin:0;background:{s['bg']};color:{s['ink']};font-family:{s['body']};-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}} img{{display:block;max-width:100%}}
.d{{font-family:{s['display']};font-weight:400;text-transform:{s['display_case']}}}
.wrap{{max-width:1360px;margin:0 auto;padding:0 24px}}
.ann{{background:{s['dark']};color:{s['dark_fg']};font-size:12px;letter-spacing:.08em;text-align:center;padding:10px 16px}}
header{{border-bottom:1px solid {s['line']}}}
.hd{{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:16px 24px;max-width:1360px;margin:0 auto}}
.nav{{display:flex;gap:28px;flex:1}} .nav a{{font-size:13px;letter-spacing:.1em;text-transform:uppercase}}
.nav a.on{{color:{s['accent']};border-bottom:1px solid currentColor}}
.logo{{font-family:{s['display']};font-size:30px;letter-spacing:{s['logo_spacing']};padding-left:{s['logo_spacing']}}}
.icons{{flex:1;display:flex;justify-content:flex-end;gap:18px;align-items:center}}
.cnt{{position:relative}} .cnt b{{position:absolute;top:-6px;right:-8px;background:{s['accent']};color:{s['on_accent']};font-size:10px;border-radius:99px;min-width:16px;height:16px;display:flex;align-items:center;justify-content:center}}
.eyebrow{{margin:0;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:{s['muted']}}}
.btn{{display:inline-flex;align-items:center;min-height:50px;padding:0 30px;font-weight:600;font-size:13px;letter-spacing:.12em;text-transform:uppercase;border:1px solid {s['ink']}}}
.btn.p{{background:{s['accent']};border-color:{s['accent']};color:{s['on_accent']}}}
.im{{position:relative;overflow:hidden;background:{s['surface']}}} .im img{{width:100%;height:100%;object-fit:cover}}
.tag{{position:absolute;z-index:2;top:14px;left:14px;font-size:10px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;padding:6px 10px;background:{s['bg']};color:{s['ink']}}}
.heart{{position:absolute;z-index:2;top:12px;right:12px;width:40px;height:40px;border-radius:99px;background:{s['bg']};opacity:.92;display:flex;align-items:center;justify-content:center}}
.grid4{{display:grid;grid-template-columns:repeat(4,1fr);gap:40px 24px}}
.meta{{display:flex;justify-content:space-between;gap:12px;margin-top:14px}}
.cat{{margin:0;font-size:12px;color:{s['muted']}}} .nm{{margin:4px 0 0;font-size:16px;font-weight:500}} .pr{{margin:0;font-size:15px;font-weight:600}}
.sws{{display:flex;gap:8px;align-items:center;margin-top:10px}}
.sw{{width:18px;height:18px;border-radius:99px;box-shadow:inset 0 0 0 1px rgba(128,128,128,.35)}}
.sw.on{{box-shadow:0 0 0 2px {s['bg']},0 0 0 3px {s['ink']}}}
.sws small{{font-size:12px;color:{s['muted']};margin-left:4px}}
.sec-h{{display:flex;justify-content:space-between;align-items:end;margin-bottom:36px}} .sec-h h2{{margin:8px 0 0;font-size:48px}}
.more{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;border-bottom:1px solid currentColor;padding-bottom:4px}}
footer{{background:{s['dark']};color:{s['dark_fg']}}}
@media (max-width:700px){{.nav,.hide-m{{display:none}}.hd{{padding:12px 16px}}.logo{{font-size:22px}}.grid4{{grid-template-columns:repeat(2,1fr);gap:28px 12px}}.sec-h h2{{font-size:34px}}.wrap{{padding:0 16px}}.meta{{flex-direction:column;gap:4px}}}}
"""


def header(s, on=None):
    nav = ''.join(f'<a{" class=on" if i == on else ""} href="shop.html">{n}</a>' for i, n in enumerate(s['nav']))
    return f"""<header><div class="hd"><nav class="nav">{nav}</nav><a class="logo" href="index.html">{s['brand']}</a>
<div class="icons"><span class="hide-m">{svg('search', s)}</span>{svg('heart', s)}<span class="hide-m">{svg('user', s)}</span><span class="cnt">{svg('bag', s)}<b>2</b></span></div></div></header>"""


def footer(s):
    return f"""<footer><div class="wrap" style="padding-top:56px;padding-bottom:40px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:24px;align-items:center">
<span class="logo" style="font-size:24px">{s['brand']}</span><span style="font-size:13px;opacity:.75">Shop · About · Care guide · Contact · Instagram</span><span style="font-size:12px;opacity:.6">© 2026 {s['brand']}</span></div></footer>"""


def card(s, p, i):
    key, name, cat, price, sw, cname, tag = p
    t = f'<span class="tag">{tag}</span>' if tag else ''
    hs = f'fill:{s["accent"]};stroke:{s["accent"]}' if i == 1 else f'fill:none;stroke:{s["ink"]}'
    sws = ''.join(f'<i class="sw{" on" if j == 0 else ""}" style="background:{h}"></i>' for j, h in enumerate(sw))
    return f"""<article><div class="im" style="aspect-ratio:1/1">{t}<span class="heart"><svg viewBox="0 0 24 24" style="width:17px;height:17px;stroke-width:1.5;{hs}">{ICON['heart']}</svg></span><img src="img/{key}.jpg" alt="{name}"></div>
<div class="meta"><div><p class="cat">{cat}</p><p class="nm">{name}</p></div><p class="pr">{money(s, price)}</p></div><div class="sws">{sws}<small>{cname}</small></div></article>"""


def page(s, title, body, extra_css=''):
    return f"""<!doctype html><html lang="{s['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{s['brand']} — {title}</title><link rel="stylesheet" href="style.css"><style>{extra_css}</style></head><body>{body}</body></html>"""


def home(s):
    cards = ''.join(card(s, p, i) for i, p in enumerate(s['products']))
    vals = ''.join(f'<div><p class="d" style="font-size:26px;margin:0 0 10px">{a}</p><p style="margin:0;font-size:15px;line-height:1.7;color:{s["muted"]}">{b}</p></div>' for a, b in s['values'])
    cats = ''.join(f'<a class="ct"><div class="im" style="aspect-ratio:4/5"><img src="img/{p[0]}.jpg" alt=""></div><p class="d" style="font-size:24px;margin:14px 0 0">{p[2]}</p></a>' for p in s['products'])
    ec = f"""
.hero{{position:relative;height:720px;overflow:hidden}}
.hero img{{width:100%;height:100%;object-fit:cover;object-position:{s['hero_pos']}}}
.hero .ov{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.55),rgba(0,0,0,.05) 65%)}}
.hero .tx{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center}}
.hero h1{{margin:20px 0;font-size:96px;line-height:1;color:#fff;max-width:640px}}
.hero p.l{{margin:0 0 32px;font-size:18px;line-height:1.65;color:rgba(255,255,255,.88);max-width:460px}}
.cats{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}}
.vals{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;border-top:1px solid {s['line']};padding-top:48px}}
.off{{display:grid;grid-template-columns:1fr 1fr;background:{s['surface']}}}
@media (max-width:700px){{.hero{{height:620px}}.hero h1{{font-size:52px}}.cats{{grid-template-columns:repeat(2,1fr)}}.vals,.off{{grid-template-columns:1fr}}}}
"""
    body = f"""<div class="ann">{s['ann']}</div>{header(s)}
<section class="hero"><img src="img/{s['hero']}.jpg" alt=""><div class="ov"></div><div class="tx"><div class="wrap" style="width:100%">
<p class="eyebrow" style="color:rgba(255,255,255,.8)">{s['eyebrow']}</p><h1 class="d">{s['h1']}</h1><p class="l">{s['lead']}</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn p" href="shop.html">{s['cta'][0]}</a><a class="btn" style="color:#fff;border-color:rgba(255,255,255,.8)">{s['cta'][1]}</a></div></div></div></section>
<section class="wrap" style="padding-top:96px"><div class="sec-h"><div><p class="eyebrow">New this season</p><h2 class="d">New arrivals</h2></div><a class="more" href="shop.html">View all →</a></div><div class="grid4">{cards}</div></section>
<section class="wrap" style="padding-top:96px"><div class="sec-h"><div><p class="eyebrow">Categories</p><h2 class="d">Shop by category</h2></div></div><div class="cats">{cats}</div></section>
<section class="wrap" style="padding-top:96px"><div class="off"><div style="padding:72px;display:flex;flex-direction:column;justify-content:center;gap:22px"><p class="eyebrow">Service</p><h2 class="d" style="margin:0;font-size:52px;line-height:1.08">{s['offer'][0]}</h2><p style="margin:0;font-size:16px;line-height:1.7;color:{s['muted']};max-width:420px">{s['offer'][1]}</p><div><a class="btn p">Learn more</a></div></div><div class="im" style="aspect-ratio:1/1"><img src="img/{s['products'][1][0]}.jpg" alt=""></div></div></section>
<section class="wrap" style="padding:96px 24px"><div class="vals">{vals}</div></section>
<section style="background:{s['surface']};text-align:center;padding:88px 24px"><h2 class="d" style="margin:0 0 14px;font-size:44px">Join the {s['brand']} letter</h2><p style="margin:0;color:{s['muted']}">New pieces, private sales and stories from the workshop. 10% off your first order.</p>
<div style="display:flex;gap:10px;max-width:520px;margin:24px auto 0"><div style="flex:1;min-height:50px;border:1px solid {s['ink']};display:flex;align-items:center;padding:0 16px;color:{s['muted']};text-align:left">Your email</div><span class="btn p">Subscribe</span></div></section>
{footer(s)}"""
    return page(s, 'Home', body, ec)


def shop(s):
    ps = s['products']
    cats = ''.join(f'<div class="fl{" on" if i == 0 else ""}">{c}<span>{[12, 3, 4, 2, 2, 1][i]}</span></div>' for i, c in enumerate(s['cats']))
    sw = ''.join(f'<i class="sw" style="width:28px;height:28px;background:{h}"></i>' for h in dict.fromkeys(h for p in ps for h in p[4]))
    sizes = ''.join(f'<b class="{"on" if z == s["size_on"] else ""}">{z}</b>' for z in s['sizes'])
    items = ''.join(card(s, p, i) for i, p in enumerate(ps[:3]))
    items += card(s, ps[3], 3)
    items += f'<div class="im" style="grid-column:span 2;min-height:100%"><img src="img/{s["hero"]}.jpg" alt="" style="object-position:{s["hero_pos"]}"><div style="position:absolute;left:32px;bottom:32px;color:#fff"><p class="eyebrow" style="color:rgba(255,255,255,.85)">{s["eyebrow"]}</p><p class="d" style="margin:8px 0 0;font-size:40px">{s["offer"][0]}</p></div><div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.45),transparent 55%)"></div></div>'
    ec = f"""
.lay{{display:flex;gap:48px;align-items:flex-start}} aside{{flex:0 0 240px;display:flex;flex-direction:column;gap:32px}}
aside h3{{margin:0 0 12px;font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase}}
.fl{{display:flex;justify-content:space-between;font-size:14px;padding:8px 0}} .fl span{{color:{s['muted']};font-size:12px}} .fl.on{{color:{s['accent']};font-weight:600}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}} .chips b{{min-width:48px;padding:0 12px;height:40px;border:1px solid {s['line']};display:flex;align-items:center;justify-content:center;font-weight:500;font-size:13px}}
.chips b.on{{background:{s['ink']};color:{s['bg']};border-color:{s['ink']}}}
.items{{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:40px 20px}} .items .im[style*=span] > div{{z-index:2}}
@media (max-width:700px){{.lay{{flex-direction:column}}aside{{display:none}}.items{{grid-template-columns:repeat(2,1fr);gap:24px 12px}}}}
"""
    body = f"""{header(s, 0)}<main class="wrap" style="padding-top:36px;padding-bottom:96px">
<p style="font-size:12px;color:{s['muted']};margin:0">Home / Shop</p>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px;margin:18px 0 32px"><div><h1 class="d" style="margin:0;font-size:68px">{s['cats'][0]}</h1><p style="margin:8px 0 0;color:{s['muted']};font-size:14px">12 pieces</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><div style="min-height:44px;border:1px solid {s['line']};display:flex;align-items:center;padding:0 14px;width:240px;color:{s['muted']};font-size:14px">Search</div><div style="min-height:44px;border:1px solid {s['line']};display:flex;align-items:center;padding:0 14px;font-size:14px;color:{s['muted']}">Sort: <b style="color:{s['ink']};font-weight:500;margin-left:6px">Featured ▾</b></div></div></div>
<div class="lay"><aside><div><h3>Category</h3>{cats}</div><div><h3>Price</h3><div class="fl" style="justify-content:flex-start">◉&nbsp; Any price</div><div class="fl" style="justify-content:flex-start">○&nbsp; Under {money(s, 500)}</div><div class="fl" style="justify-content:flex-start">○&nbsp; {money(s, 500)} – {money(s, 1500)}</div><div class="fl" style="justify-content:flex-start">○&nbsp; Over {money(s, 1500)}</div></div>
<div><h3>Colour</h3><div style="display:flex;flex-wrap:wrap;gap:10px">{sw}</div></div><div><h3>Size</h3><div class="chips">{sizes}</div></div></aside>
<section class="items">{items}</section></div></main>{footer(s)}"""
    return page(s, 'Shop', body, ec)


def product(s):
    k, name, cat, price, sw, cname, tag = s['products'][0]
    sws = ''.join(f'<i style="width:40px;height:40px;border-radius:99px;background:{h};box-shadow:{"0 0 0 3px " + s["bg"] + ",0 0 0 4px " + s["ink"] if j == 0 else "inset 0 0 0 1px rgba(128,128,128,.35)"}"></i>' for j, h in enumerate(sw))
    sizes = ''.join(f'<b style="min-width:56px;padding:0 14px;height:48px;border:1px solid {s["ink"] if z == s["size_on"] else s["line"]};display:flex;align-items:center;justify-content:center;font-weight:500;font-size:14px;{"background:" + s["ink"] + ";color:" + s["bg"] if z == s["size_on"] else ""};{"text-decoration:line-through;opacity:.5" if z == s["size_out"] else ""}">{z}</b>' for z in s['sizes'])
    thumbs = ''.join(f'<div class="im" style="aspect-ratio:1/1;{"box-shadow:0 0 0 1px " + s["ink"] if i == 0 else ""}"><img src="img/{im}.jpg" alt="" style="{st}"></div>' for i, (im, st) in enumerate([(k, ''), (k, 'transform:scale(1.9);transform-origin:50% 50%'), (s['hero'], f'object-position:{s["hero_pos"]}')]))
    rel = ''.join(card(s, p, i) for i, p in enumerate(s['products'][1:] + s['products'][:1]))
    ec = """.pg{display:flex;gap:56px;align-items:flex-start;margin-top:24px}.gal{flex:1.2;display:flex;gap:16px}.th{display:flex;flex-direction:column;gap:12px;width:96px}
.info{flex:1;display:flex;flex-direction:column;gap:28px}
@media (max-width:700px){.pg{flex-direction:column;gap:28px}.gal{flex-direction:column-reverse;width:100%}.th{flex-direction:row;width:100%}.th .im{width:72px}}"""
    body = f"""{header(s, 0)}<main class="wrap" style="padding-top:28px;padding-bottom:96px">
<p style="font-size:12px;color:{s['muted']};margin:0">Home / {cat} / <span style="color:{s['ink']}">{name}</span></p>
<div class="pg"><div class="gal"><div class="th">{thumbs}</div><div class="im" style="flex:1;aspect-ratio:1/1">{f'<span class="tag">{tag}</span>' if tag else ''}<img src="img/{k}.jpg" alt="{name}"></div></div>
<div class="info"><div><p class="eyebrow">{cat}</p><h1 class="d" style="margin:12px 0;font-size:52px;line-height:1.05">{name}</h1><div style="display:flex;gap:14px;align-items:baseline"><span style="font-size:22px;font-weight:600">{money(s, price)}</span><span style="font-size:13px;color:{s['muted']}">★ 4.9 · 126 reviews</span></div></div>
<div><p style="margin:0 0 14px;font-size:13px"><span style="color:{s['muted']}">Colour:</span> <b style="font-weight:600">{cname}</b></p><div style="display:flex;gap:14px">{sws}</div></div>
<div><div style="display:flex;justify-content:space-between;margin-bottom:14px;font-size:13px"><span><span style="color:{s['muted']}">Size:</span> <b style="font-weight:600">{s['size_on']}</b></span><span style="text-decoration:underline;text-underline-offset:4px">Size guide</span></div><div style="display:flex;flex-wrap:wrap;gap:8px">{sizes}</div></div>
<div style="display:flex;gap:10px"><div style="flex:1;min-height:56px;background:{s['accent']};color:{s['on_accent']};display:flex;align-items:center;justify-content:center;font-weight:600;font-size:13px;letter-spacing:.14em;text-transform:uppercase">Add to bag — {money(s, price)}</div><div style="width:56px;border:1px solid {s['ink']};display:flex;align-items:center;justify-content:center">{svg('heart', s)}</div></div>
<p style="margin:0;font-size:13px;color:{s['muted']}">Free shipping & returns · Ships in 2–3 days</p>
<div><div style="display:flex;gap:28px;border-bottom:1px solid {s['line']};font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:600"><span style="padding:14px 0;border-bottom:1px solid {s['ink']}">Details</span><span style="padding:14px 0;color:{s['muted']}">Materials & care</span><span style="padding:14px 0;color:{s['muted']}">Delivery</span></div>
<p style="margin:18px 0 0;font-size:15px;line-height:1.75;color:{s['muted']}">{s['desc']}</p></div></div></div>
<section style="margin-top:112px"><div class="sec-h"><h2 class="d" style="margin:0">You may also like</h2><a class="more">Shop all →</a></div><div class="grid4">{rel}</div></section></main>{footer(s)}"""
    return page(s, name, body, ec)


for s in STORES:
    d = os.path.join(ROOT, s['slug'])
    os.makedirs(os.path.join(d, 'img'), exist_ok=True)
    for fn, html in [('style.css', css(s)), ('index.html', home(s)), ('shop.html', shop(s)), ('product.html', product(s))]:
        with open(os.path.join(d, fn), 'w') as f:
            f.write(html)
    print('wrote', d)
