# Lake to Sandstone

A five-day Udaipur, Chittorgarh and Jaipur itinerary for four travellers,
Wed 16 – Sun 20 September 2026, built to fit four days of leave.

Three come overland from Delhi on the Tuesday night; one flies into Udaipur on the
Wednesday and out of Jaipur at 19:00 on the Sunday. No car and no flights between
cities — every crossing is a train or a bus, and all three long ones run overnight,
so all five daytimes are spent somewhere worth being.

Single static page, no build step, no dependencies. `index.html` is the whole site.

## What it does

- **Day-by-day itinerary** with timings, costs and a written alternate for every slot.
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
