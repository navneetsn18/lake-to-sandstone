# Lake to Sandstone

Two five-day Udaipur and Jaipur itineraries for four travellers,
Wed 16 - Mon 21 September 2026, moved entirely by rail.

Both plans use the same bookings: 20473 Chetak Express out of Delhi Sarai
Rohilla at 19:40 Wednesday, a Thursday-morning nonstop into Udaipur for the
one coming from Bengaluru, 12982 out of Udaipur at 00:25, 12016 Ajmer
Shatabdi home from Jaipur at ~17:35 Monday, and a 19:00 flight to Bengaluru.

**Plan 1** takes the 00:25 on Friday night: two days in Udaipur, three in Jaipur.
**Plan 2** takes it on Saturday night: three days in Udaipur including
Kumbhalgarh and Ranakpur, two in Jaipur. About Rs 1,400 a head more.

The only ticket that differs is the *date* on the 12982 booking - a 00:25
departure belongs to the following calendar day.

Single static page, no build step, no dependencies. `index.html` is the whole site.

## What it does

- **Day-by-day itinerary** with timings, costs and a written alternate for every slot.
- **Two plans**, toggled on the deck; the itinerary, checklist and budget all follow.
- **A what-you're-missing panel** under the two plans: what the chosen plan costs you,
  what could still be bolted on, and what is honestly another trip.
- **Three budget modes** — shoestring, balanced, splurge. Switching one rewrites the
  itinerary and recosts the ledger live.
- **A rain plan.** Every outdoor slot has an indoor twin; the weather toggle swaps them.
- **Ranked option matrices** for every transport leg, trains and buses only.

## Motion

Scroll-driven CSS animations (`animation-timeline: scroll()` / `view()`) do the work
off the main thread, with an `IntersectionObserver` fallback where that isn't supported.
The accent colour interpolates from Pichola blue to Jaipur rose across the scroll.
Everything collapses under `prefers-reduced-motion`.

## Running it

Open `index.html`. That's it.

```
python3 -m http.server 8000
```

## Numbers

Fare bands and entry fees are drawn from published rates, not live inventory.
Good to roughly 15%. Reconfirm flights, the Chittorgarh cab quote and monument
timings before booking anything.
