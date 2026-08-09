# Lake to Sandstone

A five-day Udaipur and Jaipur itinerary for four travellers, 15–20 September 2026.
Three arrive from Delhi by overnight bus; one flies in from Bengaluru.

Single static page, no build step, no dependencies. `index.html` is the whole site.

## What it does

- **Day-by-day itinerary** with timings, costs and a written alternate for every slot.
- **Three budget modes** — shoestring, balanced, splurge. Switching one rewrites the
  itinerary and recosts the ledger live.
- **A rain plan.** Every outdoor slot has an indoor twin; the weather toggle swaps them.
- **Ranked option matrices** for all three transport legs.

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
