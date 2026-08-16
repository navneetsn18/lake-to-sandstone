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

Choosing a plan highlights it rather than hiding the other, so you can always see
what you traded away. Detail lives in native `<details>` rather than behind
toggles, so the page prints and searches whole.

Motion is scroll-driven CSS with an `IntersectionObserver` fallback. There is no
scroll listener anywhere. Everything collapses under `prefers-reduced-motion`,
and both light and dark are complete palettes rather than inversions.

Images are picsum stand-ins with descriptive seeds and an HTML comment above each
naming the real subject, so swapping in actual photographs is one line per shot.

## Running it

Open `index.html`, or `python3 -m http.server 8000`.

## Numbers

Train timings are checked against published timetables. Fares and entry fees are
September bands, not live inventory, so treat them as good to about 15%.
Reconfirm every PNR before booking.
