# Udaipur to Jaipur

A five-day trip for four people, 16 to 21 September 2026, moved by three trains.
Three come out of Delhi on 20473 Chetak Express; one flies into Udaipur on the
Thursday morning and home from Jaipur at 19:00 on the Monday. The cities are
joined by 12982, which leaves Udaipur at 00:25.

Single static page, no build step, no dependencies. `index.html` is the site.

## The shape of it

The page is a timetable, not an essay. Six sections, in the order you need them:
pick a plan, read the trip, book the tickets, check the cost, see what you are
skipping, pack.

**Plan A** takes the 00:25 on Friday night: two days in Udaipur, three in Jaipur.
**Plan B** takes it on Saturday: three days in Udaipur including Kumbhalgarh and
Ranakpur, two in Jaipur. About Rs 1,400 a head more.

Both plans use the identical five bookings. The only ticket that differs is the
*date* on 12982, because a 00:25 departure belongs to the following calendar day.

## Design notes

White ground, one pink accent, committed light theme. The pink is not arbitrary:
Jaipur was painted this colour in 1876 and never repainted, so the page takes its
palette from its own subject. A single second hue, a deep green, means only
"Plan B" and is never decorative. Every text colour passes WCAG AA on the ground.

Choosing a plan highlights it rather than hiding the other, so you can always see
what you traded away. Detail lives in native `<details>` rather than behind
toggles, so the page prints and searches whole.

Motion is scroll-driven CSS with an `IntersectionObserver` fallback. There is no
scroll listener anywhere, and everything collapses under `prefers-reduced-motion`.

## Images

Thirty-two photographs of the actual places and dishes, sourced from Wikimedia
Commons via its API, each verified to resolve and each carrying real alt text and
a credit. Full attribution list is in the page footer. `build.py` and
`template.html` in the scratchpad regenerate the page from `manifest.json` if the
image set needs changing.

One caveat, stated in the footer too: the photograph shown for laal maas is an
Odia mansha tarkari, because Commons has no free image of laal maas itself. Every
other photograph is of the place or dish it names.

## Running it

Open `index.html`, or `python3 -m http.server 8000`.

## Numbers

Train timings are checked against published timetables. Fares and entry fees are
September bands, not live inventory, so treat them as good to about 15%.
Reconfirm every PNR before booking.
