#!/usr/bin/env python3
"""Build index.html, injecting verified Wikimedia Commons image URLs."""
import json, pathlib, html, re

M = json.load(open("manifest.json"))

def url(k):
    return M[k]["url"]

def img(k, alt, cls="", w=None, h=None, eager=False):
    """An <img> with real alt text, lazy by default, sized to avoid layout shift."""
    m = M[k]
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    dims = f' width="{w}" height="{h}"' if w else ""
    cred = html.escape(f'{m["title"]} by {m["artist"]} ({m["lic"]})', quote=True)
    return (f'<img src="{m["url"]}" alt="{html.escape(alt)}" title="{cred}"'
            f'{dims} class="{cls}" {load}>')

def gal(k, alt, title, note):
    return f'''      <figure class="shot rise">
        {img(k, alt, "shot-img", 800, 600)}
        <figcaption><b>{title}</b><span>{note}</span></figcaption>
      </figure>'''

def dish(k, alt, name, note, where):
    return f'''      <figure class="dish rise">
        {img(k, alt, "dish-img", 700, 520)}
        <figcaption><b>{name}</b><span>{note}</span><em>{where}</em></figcaption>
      </figure>'''

def miss(k, alt, title, body, meta):
    return f'''      <figure class="miss rise">
        {img(k, alt, "miss-img", 700, 440)}
        <figcaption><b>{title}</b><p>{body}</p><span class="meta">{meta}</span></figcaption>
      </figure>'''

# ── credits, one row per distinct file actually used ────────────────
used = ["hero","d-wed","d-thu","d-fri","d-satb","d-sata","d-sun","d-mon",
        "s-pichola","s-jagmandir","s-saheliyon","s-panna","s-jaigarh","s-jantar",
        "s-nahargarh","s-jalmahal","s-citypal",
        "f-laalmaas","f-dalbaati","f-kachori","f-ghewar","f-gatte","f-thali","f-lassi","f-chaat",
        "k-chittor","k-ranakpur","k-chandbaori","k-pushkar","k-balloon","k-jodhpur","plate"]
credits = "\n".join(
    f'        <li><a href="https://commons.wikimedia.org/wiki/File:'
    f'{M[k]["title"].replace(" ", "_")}">{html.escape(M[k]["title"])}</a> '
    f'<span>{html.escape(M[k]["artist"])} &middot; {html.escape(M[k]["lic"])}</span></li>'
    for k in used if k in M)

TPL = pathlib.Path("template.html").read_text()
out = TPL
out = out.replace("@@HERO_URL@@", url("hero"))
out = out.replace("@@PLATE_URL@@", url("plate"))
out = out.replace("@@CREDITS@@", credits)

# day thumbnails
for key, alt in [("d-wed","Udaipur City railway station"),
                 ("d-thu","City Palace, Udaipur, above Lake Pichola"),
                 ("d-fri","Sajjangarh, the Monsoon Palace, above Udaipur"),
                 ("d-satb","The perimeter wall at Kumbhalgarh Fort"),
                 ("d-sata","Amer Fort above Maota Lake"),
                 ("d-sun","The east facade of Hawa Mahal"),
                 ("d-mon","Patrika Gate at Jawahar Circle, Jaipur")]:
    out = out.replace(f"@@THUMB:{key}@@", img(key, alt, "thumb", 120, 120))

SIGHTS = [
 ("s-pichola","Boats on Lake Pichola","Lake Pichola","Sunset boat from Rameshwar Ghat. Thu, 17:15."),
 ("s-jagmandir","Jag Mandir island palace on Lake Pichola","Jag Mandir","The island the boat halts at."),
 ("s-saheliyon","Fountains at Saheliyon ki Bari","Saheliyon ki Bari","Fri, 10:30. Best in monsoon."),
 ("s-panna","Panna Meena ka Kund stepwell near Amer","Panna Meena ka Kund","08:00, before Amer opens. Free."),
 ("s-jaigarh","Jaigarh Fort above Amer","Jaigarh Fort","Ten minutes uphill from Amer. 100."),
 ("s-jantar","Instruments at Jantar Mantar, Jaipur","Jantar Mantar","Take the guide. Composite ticket."),
 ("s-nahargarh","Nahargarh Fort above Jaipur","Nahargarh","Sunset from the western bastion."),
 ("s-jalmahal","Jal Mahal on Man Sagar lake","Jal Mahal","Five minutes on the causeway."),
 ("s-citypal","Pritam Niwas Chowk, City Palace, Jaipur","City Palace, Jaipur","The four painted seasonal doorways. 300."),
]
out = out.replace("@@SIGHTS@@", "\n".join(gal(*s) for s in SIGHTS))

FOOD = [
 ("f-laalmaas","A north Indian mutton curry","Laal maas","Red from Mathania chillies, not tomato.","Tribute, Udaipur"),
 ("f-dalbaati","Dal baati churma on a plate","Dal baati churma","Baked wheat balls, ghee, sweet churma. One plate between two.","Both cities"),
 ("f-kachori","Kachori, a fried Indian snack","Pyaaz kachori","08:00, straight out of the pan. Get the mawa one too.","Rawat, Jaipur"),
 ("f-ghewar","Ghewar, a disc-shaped Rajasthani sweet","Paneer ghewar","Monsoon is literally the ghewar season.","LMB, Johari Bazaar"),
 ("f-gatte","Gatte ki sabzi with chutney","Gatte ki sabzi","Gram-flour dumplings in yoghurt. Better in Udaipur.","Anywhere in Mewar"),
 ("f-thali","A Rajasthani thali with many small bowls","Unlimited thali","Sixteen bowls, refilled until you stop them.","Natraj, Udaipur"),
 ("f-lassi","A lassi served in a cup","Lassi in a kulhad","Thick enough to stand a spoon in. Check the shop number.","Lassiwala, MI Road"),
 ("f-chaat","Golgappa and pani puri street food","The whole court","Twenty stalls, one entry fee. Graze, do not order a meal.","Masala Chowk, Jaipur"),
]
out = out.replace("@@FOOD@@", "\n".join(dish(*f) for f in FOOD))

MISSES = [
 ("k-chittor","Vijay Stambha tower at Chittorgarh Fort","Chittorgarh",
  "The largest fort in India, 280 hectares, two hours up the line from Udaipur. Close enough to taunt you.","Needs a sixth day"),
 ("k-ranakpur","Carved marble pillars at Ranakpur Jain temple","Ranakpur",
  "Fourteen hundred and forty-four marble pillars, no two carved alike, under twenty-nine halls of ceiling.","Plan B buys it"),
 ("k-chandbaori","Chand Baori stepwell at Abhaneri","Chand Baori",
  "Thirteen storeys and 3,500 steps into the ground in perfect symmetry, on the Jaipur to Agra road.","Half a Jaipur day"),
 ("k-pushkar","Ghats at Pushkar lake","Pushkar",
  "The only Brahma temple in India and fifty-two ghats round a small lake, on the Ajmer line.","Use the spare leave day"),
 ("k-balloon","A hot air balloon over Rajasthan","Balloon over Amer",
  "Sky Waltz flies the ridge at first light, and mid-September is roughly when the season opens.","11,000 and a 05:00 alarm"),
 ("k-jodhpur","Mehrangarh Fort above the blue city of Jodhpur","Jodhpur and Jaisalmer",
  "Mehrangarh, the blue city, and a living fort in the Thar. Western Rajasthan is its own five days.","A separate trip"),
]
out = out.replace("@@MISSES@@", "\n".join(miss(*m) for m in MISSES))

assert "@@" not in out, "unsubstituted placeholder: " + re.search(r"@@[^@]*@@", out).group(0)
pathlib.Path("/Users/navneetsn18/udaipur/index.html").write_text(out)
print("built:", len(out.encode()) // 1024, "KB")
print("images:", out.count("<img "))
