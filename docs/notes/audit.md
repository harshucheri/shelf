# Card audit, 29 Dec 2026

Scope: all 214 carded products. Four checks per card, in this order, stopping at the first failure:
1. Still on sale at the source the card cites, at roughly the carded price.
2. The rating count still exists and still clears the bar.
3. The card still carries the deciding fact its own gate asks for.
4. Where the card rests on a maker claim, that claim is still on the maker's page.

**The door is 4.2 with a real sample.** A thousand ratings is the comfortable figure, not the threshold. Narrow
categories will never reach a thousand and that is not a reason to empty them.

**Nothing is removed without the parent seeing the reason first.** Removal is the owner's standing authorisation, but a
card removed for a stale price is a card that comes back, so each removal is proposed with the source that now disagrees.

## Rules that came out of this audit (also in shelf-rules.md)

- **A rate figure says which of three it is:** printed dose (arithmetic allowed, name the input), printed pack size
  (price over pack size, always allowed), or assumed habit (no money total; give pack price and size and say the running
  cost follows use). Check: `python3 docs/notes/rate-sweep.py`, `--habit` to narrow.
- **A patch is verified by reading the cards, not the shape.** After every apply run checkproof, shelf-sweep,
  blurb-sweep, rate-sweep, then render the affected pages. Patches carry whole card bodies and undo local fixes.
- **The price check pins the variant first.** Open the card's own URL, set the selector to the size, pack or colour the
  card names, then read the number. If it cannot be pinned, the price is unverified and the card keeps what it has.
- **The count check looks at the maker's site as well as the marketplace.** Oral-B's iO9 shows 4.4 from 9 on Flipkart
  and 4.3 from 834 reviews on oral-b.co.in; the card cites the maker and says the marketplace listing is thin.
- **Read countLabel before ratingsNote.** Lane 2 added countLabel to say whose count it is; the two fields were written
  in different passes and the newer one wins when they disagree.

## Batch 1: oral care, dental, mattresses, toppers, luggage, fragrance, honey, both purifiers (45 cards)

Corrected and pushed: Philips AC3221/63 purifier Rs 17,799 to Rs 17,999 (c2c9fb7). Oracura OC450 Rs 3,949 to Rs 4,499
with its contradictory proof line fixed and the OC200 comparison moved to Rs 2,200 less (7efdc75); the FamilyCare name
and the oc450-lite URL are one product, confirmed from Oracura's own page titles.

Verified unchanged: Xiaomi purifier Rs 10,999 with its printed 360 m3/h CADR; Manuka Health Rs 2,689.50 at iHerb with
8,061 reviews; DADEV Rs 258; AT Hemis Rs 2,799; Kamiliant Rs 1,699; Mokobara Rs 6,999; uppercase Rs 2,280; NEESH Rs 2,950;
STIM toothpaste Rs 199; Curaprox CS 5460 Rs 625 and Be You Rs 1,200; Philips HX6807 Rs 5,144 at 1mg; SleepyCat Original
Rs 6,549 with 4.85 from 8,436 reviews on the maker page; Duroflex Back Magic Rs 13,166; STIM interdental Rs 230 for the
10-brush pack (the page opens on the 6-brush pack at Rs 180).

Unverified, card untouched, because the page could not be pinned to the card's variant: AT Circurity 68 cm check-in
(the page opens on the 55 cm cabin at Rs 4,085), Wakefit Elevate 8 inch queen (opens on 6 inch), SleepyCat Ortho 5 inch
queen (opens on 6 inch at Rs 9,099), Saffola honey (Flipkart rate limit, three attempts).

## Personal care (64 cards)

Corrected: Colgate Visible White Purple 120 g, Rs 172 to Rs 237, with its spec rows (MRP Rs 250, Rs 198 per 100 g),
05e17f3. The proof line already said Rs 237 while the body said 172, which is why checkproof never fired.

Verified unchanged on maker stores: OraCura 10% nHA Rs 375, Himalaya mouthwash Rs 150, Minimalist anti-dandruff Rs 374,
SoulTree licorice Rs 1,400.

Unverified on maker stores: Minimalist B12 moisturiser (card Rs 359, page Rs 189), Minimalist maleic bond shampoo (card
Rs 198, page Rs 187 against Rs 220), Arata styling gel (card Rs 449, page Rs 404 against Rs 449), Oracura OC200 and Arata
styling cream (pages would not fetch).

Marketplace, price present as carded so consistent but not variant-pinned: Colgate Gentle Enamel Rs 179, Colgate kids
paste Rs 251, Colgate Strong Teeth Rs 507, Oral-B floss Rs 129, Nurpi tongue cleaner Rs 238, Minimalist salicylic serum
Rs 249, Chemist at Play vitamin C Rs 569.

Marketplace, price absent from the page and needing a pinned read: AGARO Cosmic Plus (card Rs 1,799, no price returned),
Sensodyne Repair & Protect (card Rs 418, page Rs 569 against a Rs 599 MRP, pack not stated in the block read), Colgate
MaxFresh 600 g (card Rs 352, page Rs 621 against Rs 654, which reads like a pack-size difference), Plum vitamin C 20 ml
(card Rs 402, no price returned), Re'equil 50 g (card Rs 581, page Rs 582 - one rupee, leave it). Rate-limited: Colgate
Total Advance Health, Minimalist niacinamide.

## Food and pantry (26 cards)

Exact price present: Saffola oil Rs 712, Anveshan ghee Rs 1,336, Farmley trail mix Rs 698, Farmley berry Rs 259, Rage
Coffee Rs 591, Blue Tokai Rs 700, Devan's Rs 550, Tata coriander Rs 80 (check the unit: page shows Rs 100 for one pack).

Variant-confused, card untouched: Indus Valley coconut oil (card Rs 508, page opens at Rs 132 to Rs 263), Happilo almonds
(card Rs 1,092, page Rs 308 to Rs 425), Farmley almonds (card Rs 1,079, page Rs 270 to Rs 539), Wonderland pistachios
(card Rs 1,409, page Rs 492 to Rs 1,195), Farmley chia (card Rs 139, page Rs 275), Toffee Coffee (card Rs 820, page
Rs 759 to Rs 799), Araku (card Rs 670, page Rs 2,680 bundle), Saffola honey (page opens on a small pack).

No price returned by a fetch: Subko, Third Wave, Jaypore Olives, Organic India tulsi, AGARO.

## Spot checks outside the named categories (health, baby)

Exact price present: MuscleBlaze multivitamin Rs 359, MuscleBlaze omega-3 Rs 629, hk vitals D3+K2 Rs 389, Dettol first
aid Rs 537, Moov Rs 512, Volini spray Rs 395, Tynor belt Rs 1,057, Pampers pants Rs 779.
Price absent: Revital H (card Rs 337, no price returned), Tata 1mg fish oil (card Rs 345, page Rs 283 to Rs 298).

## Open questions

**Duroflex Back Magic Pro Plus, 4.6 from 17.** The maker page prints no count, its judge.me widget is script-only so a
fetch returns nothing, and the Flipkart listing found under that search is the Back Magic Pro Duropedic, a different
mattress. "Seventeen is the only sample" is a claim and needs the widget read in a browser. **Blocked on 29 Dec:** the
cloud browser pool was full at 5 of 5 across all configs. This is the first thing to do when a slot frees.

**SleepyCat latex topper (4.56 from 229), Shuddhta litchi (4.8 from 59), Oral-B iO9** all stay: real samples at the bar,
and the iO9 card already carries the maker's 834-review count.

## What remains

About 140 cards in bedroom and bedding, cleaning and laundry, desk and stationery, electricals and power, fitness, health
and wellness, kitchen, pets, travel and outdoor, tools and hardware, and the large appliances. Work them in that order,
variant pinned on every price, and append findings here as each category closes.
