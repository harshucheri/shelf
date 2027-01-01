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

**Duroflex Back Magic Pro Plus, 4.6 from 17 - CLOSED 29 Dec 2026.** Read in a browser on the maker's own
product page: it prints 4.6 out of 5 from 17 reviews, and the price is Rs 13,166 against an MRP of Rs 15,133, both
matching the card. The widget is script-rendered, which is why a plain fetch returned nothing; the cloud browser
pool had a slot at 12:38. The card's proof line now carries the browser read. The lesson is the one already in
shelf-rules: a claim of absence is a claim, and a script-rendered widget is not an absence.

**SleepyCat latex topper (4.56 from 229), Shuddhta litchi (4.8 from 59), Oral-B iO9** all stay: real samples at the bar,
and the iO9 card already carries the maker's 834-review count.


## Batch 2: bedroom and bedding (34 cards)

Read in a browser and through each maker's own product record, 29 Dec 2026. Four corrections, then the lists.

Corrected:
- **SleepyCat SoftTouch pillow: Rs 999 to Rs 899**, and the card now names its size. The page opens on the regular
  22 x 14 x 4 in at Rs 899 after the store's own discount; full size is Rs 1,099 and king Rs 1,999. Count refreshed
  from 1,829 to 1,827 reviews, and the rating to the 4.75 the page prints (the card shows one decimal).
- **haus & kinder 300 TC sateen**: the card carried one price for two sizes. King flat is Rs 3,199 and double
  fitted Rs 3,099, and the spec rows now say which is which.
- **Both SleepyCat topper cards claimed a shared counter.** The latex topper prints 4.56 from 229 reviews and the
  microfiber topper 4.56 from 230: identical score, counts one apart, so it is one counter across the topper range
  and neither card may claim it. The rating fields are now empty and each card's rating line carries the sentence
  instead. This was the shop/line test in shelf-rules applied to a case the batch-1 pass had let stand.
- **Eighteen proof lines never printed the price they were proving.** The card said Rs 2,449 and the proof said
  "Price, thread count and weave read on..." with no number in it. Every bedroom proof now carries the price, the
  variant it belongs to and the read date.

Verified unchanged at the maker: Belong percale Rs 2,449 queen/double (review block reads "Be the first to write a
review", so the card's no-rating claim now rests on a rendered read); Kinavu linen Rs 9,499 with 28 reviews; Hygge
Life bamboo Rs 4,999 queen; Love for White fitted sheet Rs 2,000 queen and the 17.5 to 25 cm fit; Love for White
microfiber pair Rs 1,980 and down pair Rs 5,380; Organic Sleep latex pillow Rs 2,449 (its review block reads
"Honest reviews, coming soon", so no count); Organic Sleep contour Rs 2,349; SleepyCat CoolTEC Rs 2,299 with 193
reviews; SleepyCat lumbar Rs 999 black and Rs 899 blue with 9 reviews; Sleepsia U-shape Rs 1,399 with 26 reviews;
The Sleep Company cervical Rs 2,299 with 4,682 reviews; The Sleep Company Smart Ortho Hybrid single 8 in Rs 23,290;
Duroflex Back Magic Pro Plus Rs 13,166 with 4.6 from 17; SleepyCat latex topper Rs 10,624 queen; SleepyCat
microfiber topper Rs 5,899 queen; Love for White duvet cover Rs 3,390 queen; haus & kinder comforter Rs 1,499
double; all three Spaces towels at Rs 1,549, Rs 1,249 and Rs 1,049 with no review block on the rendered page.

Unverified, card untouched: every Flipkart and Amazon card in the group - Wakefit pillow Rs 846, Wakefit ShapeSense
5 in king Rs 12,843, SleepyCat Hybrid Latex queen Rs 16,899, Wakefit EcoLatex queen Rs 15,587, Wakefit Elevate 8 in
queen Rs 18,502, SleepyCat Original Ortho queen Rs 13,999, BSB Home sherpa Rs 1,750, COMFY HOME curtains Rs 695,
FOVERA wedge Rs 1,649, Duroflex topper Rs 6,749. Flipkart returns 429 to every fetch; Amazon is unavailable. The
two Amazon cards already say their count is a dated reading. One more: SleepyCat Original mattress Rs 6,549 - the
page shows Rs 5,999 "starts at" and the product record would not parse, so the size the card's price belongs to is
still unconfirmed.

Rulings to take: three cards stand on samples thinner than anything else on the shelf - SleepyCat lumbar 9 reviews,
Sleepsia coccyx 26, Love for White duvet cover 3 (score 5.0). The duvet cover is the weakest: three reviews cannot
carry a card under the door rule, and the card's own words say so. The other two are above the bar on a thin
sample, which the bar rule does not cover either way.

### A price has three sources on a Shopify store and they can disagree (29 Dec, audit)

The same product gave three different numbers today. The extracted "Pricing & Reviews" block on a plain fetch read
Rs 3,999 for the microfiber topper's single; the product record at `<url>.json` read Rs 4,449 for that variant; the
rendered page in a browser read Rs 4,449 on sale. The record and the page agreed, the extracted block was wrong.
On the SoftTouch pillow the record said Rs 999 while the rendered page said Rs 899 after a 43 per cent discount.

So: **the rendered page is the price, the product record names the variants and their prices, and the extracted
summary block is not a source.** Where the page is showing a discount, the card states the price the page shows and
names the variant, and never prints the MRP as the price. This cost an hour today and would have put three wrong
prices on cards.

## Batch 3: cleaning and laundry (10 cards) - partial

Only one card in this group cites a maker. Dreame D10 Plus Gen 2 reads Rs 22,999 on in.dreametech.com, matching the
card, against an MRP of Rs 49,998, with 6,000 Pa, 90 days of dust collection, a 2-in-1 vacuum and mop, a floating
brush and a 5,200 mAh battery printed in its own product record. The card's caution stands: the manual prints 75 W
rated power and no pascal figure, so the 6,000 Pa is the page's marketing number, not a measured one.

The other nine are marketplace-only and could not be re-read today: Dyson V8 Absolute, AGARO Supreme cordless, Tineco
Floor ONE i5 Stretch Plus II (all Amazon, unavailable), and Surf Excel front and top load, Tide bars, Vim gel, Finish
tablets and the Scotch-Brite squeegee (all Flipkart, which answers 429 to every fetch). Their prices, counts and
printed facts stand as dated readings until a route to those listings opens; none of them is a maker page, so the
maker-first sweep has nothing to fall back on here. Recorded rather than guessed.

## Batch 4: desk and stationery (7 cards) - deciding facts set, cards unreadable

All four category gates now name their deciding printed fact: lumens with colour temperature for a desk lamp, height
range with load rating for a stand, capacity with closure for filing, and ink type with pack size for a pen.

Every card in this group is a Flipkart listing - Havells Moderna Plus, Philips Breeze, both Portronics stands, the
Pilot Hi-Tecpoint, Reynolds Jiffy and DOMS Proxima - and Flipkart answers 429 to every fetch, so none could be
re-read today. Two of them are worth a second look when a route opens: the Havells lamp stands on 4.0 from 6 ratings,
which is under the door on a very thin sample, and the Philips Breeze prints no lumen figure on its listing. Both
cards already say what they rest on.

## Batch 5: fitness and health at home (6 cards) - deciding facts set, five of six unreadable

Gates: the load's printed weight with its material; printed thickness in millimetres with the material for a mat;
printed amplitude with stall force for a massage gun, printed density or hardness for a roller.

The Boldfit Pro Align 6 mm mat was re-opened at the maker on 29 Dec: still Rs 899, the only variant on its record.
The other five are marketplace cards - Kore dumbbells and Strauss bands on Amazon, the Boldfit strap, AGARO massager
and Fitness Scout roller on Flipkart - and carry their read dates on their proof lines.

**The honest state of this group: the makers do not print what its gates want.** No dumbbell maker prints a weight
tolerance, no band maker prints resistance in kilograms, no roller maker prints density. Five of eleven branches are
carded and the rest are closed on that fact rather than on a bad product. This is the group where the shelf is
thinnest for a real reason, and it should be said that way rather than left for a reader to discover.

## Batch 6: health and wellness (21 cards) - gates set, first maker sweep

Gates: the printed active with its dose per serving for supplements; the active with its percentage and pack size for
first aid; the active with its percentage for pain relief; the printed accuracy claim with its validation for home
diagnostics.

The maker sweep found the pattern this group lives on. Twenty of the twenty-one cards rest on a marketplace, and where
the maker has a page at all the sample is far smaller than the listing's:
- **Omron HEM-7124**: omronhealthcare-ap.com prints a Rs 2,166 recommended retail price and 4.9 from 323 reviews of
  its own, against Flipkart's Rs 1,670 and 4.3 from 67,625. The card keeps the larger count and now records the
  maker's beside it; they are different groups of buyers and the card says so.
- **MuscleBlaze MB-Vite**: the maker's own page sells the 60-tablet pack at Rs 579 against an MRP of Rs 649, with
  1,068 customer ratings. The card is the 30-tablet pack at Rs 359 from Flipkart, and no 30-tablet record exists on
  the maker's store, so the two cannot be compared like for like until the 30-tablet SKU is found there.
- **Dettol**: dettol.co.in sells the 1 litre original, and the card is the 1.3 litre pack. No price is printed on the
  maker's page for the size the card names.
- **Tynor**: tynor.com carries only the Australian and Philippine stores for the A05 belt, no Indian store page.

What this group needs next is not more listing reads but the pack facts: EPA and DHA, IU, CFU, active percentages and
accuracy claims are printed on the pack by the manufacturer, and a maker page carries them where a listing often does
not. Health and wellness is where the maker-first sweep pays most and it is not finished.

## Batch 7: kitchen (17 cards) - gates set, every maker card re-opened

Gates: base construction (ply and thickness for stainless, wall thickness for cast iron, the coating named) for cookware;
printed wattage with warranty and serviceable parts for small appliances; steel grade with insulation hours for a flask and
material grade with the lid seal for a container; material with its microwave and dishwasher rating for dinnerware; micron
with roll length and oven rating for foil.

All eight maker cards were re-opened on their own stores on 29 Dec and every one still sells at its carded price:
Wonderchef Natura 20 cm Rs 899 and 24 cm Rs 1,149, Femora loaf pan Rs 418 (two-pack Rs 790), Borosil Klip n Store
Rs 1,136 for the three 400 ml pieces, Milton Legend Deluxe Rs 637 for two 400 ml (Rs 954 for three, Rs 1,120 for four),
The Table Fable Azure Rs 7,500, Wonderchef Verona Rs 1,999 and ALU ALU 18 m Rs 301. Each proof line now records that
re-open and its date.

Two defects fixed in passing. The Milton tiffin card contradicted itself - the proof said the store prints no rating and
then quoted 4.8 from 15 reviews, while the fields claimed the count; the card now says the count comes from the maker's
rendered review page, calls fifteen a thin sample, and no longer claims absence. And the nine Flipkart cards in the group
carried proofs with no price in them; each now opens with the price it was read at and the date, and says the listing
could not be re-opened because Flipkart answers 429.

That is the first group where every maker card could be verified without a browser: every one of these makers is on
Shopify and its product record returns the variant and the price in one fetch.

## Batch 8: large appliances (17 cards) - gates set, every card marketplace-only

Gates: printed capacity in litres with the star rating and annual units for a fridge; wash capacity in kg with spin
speed and star rating for a washing machine; ISEER with tonnage and annual units for an air conditioner; cavity litres
with microwave watts for a microwave; place settings with water per cycle for a dishwasher; suction in m3/hr with
decibels for a chimney, and burner count with printed kilowatts for a hob.

Every one of the seventeen cards is a Flipkart listing, and not one of these makers has a product record that carries
a rupee price and a count together - LG and Samsung publish galleries and specs, not a sellable record. So this is the
group where the marketplace is the only source, and the cards now carry the date each listing was read and say that
the listing could not be re-opened on 29 Dec because Flipkart answers 429. Twelve proofs had no read date at all and
now have one.

The one thing to watch here when a route opens: two Samsung fridge cards share one Flipkart URL (the 256 L and the
236 L convertible), which is the pooled-listing case. Both cards must keep saying which capacity they price.

## Batch 9: travel and outdoor (14 cards) - gates set, nine maker cards re-opened

Gates: overall dimensions including wheels and handles with capacity in litres for luggage; plug types with input
voltage range and wattage rating for an adapter; hydrostatic head in mm with breathability for a jacket and canopy
fabric with rib count for an umbrella; dilution ratio with pH, cut grade, and GSM for car care.

Nine maker cards were re-opened on 29 Dec and all still sell at their carded prices: Mokobara Transit Cabin Rs 6,999
in every colourway, Zebronics Travmate 150 Rs 799 and 650 Rs 2,499, Ambrane ATA-04 Rs 1,999, Wavex shampoo Rs 584 for
the litre (500 ml Rs 370, 5 L Rs 2,080) and the 400 GSM towel Rs 299, and uppercase Cargo cabin Rs 2,280 against a
Rs 3,800 list. uppercase is worth a note for the next lane: its page is live and prints the price, but its product
record does not answer at `.json`, so the Shopify-record route that works on most of this shelf does not work there.

The two Decathlon jackets were not re-read: Decathlon prints its waterproofing and breathability only inside a JSON
spec block that a text fetch does not return, so those cards stand on their earlier browser read and say so.

## Batches 10-17: the remaining eight groups, gates set and maker cards re-opened

Every remaining category now names its deciding printed fact in its gate: 54 gates across tools and hardware, baby and
kids, pets, home air and water, lighting and decor, electronics, furniture and garden and plants. The ones worth
quoting because they change what a card must prove: safety gear is judged on its standard (IS 4151, IS 2925, EN 388,
EN 166) and not on a star rating; a car seat is its UN R129 approval with the height band and the direction it faces;
cat food needs its taurine figure; a purifier needs CADR with decibels and filter life; a fitting needs lumens with
colour temperature, not watts; a sofa needs its foam density with the frame material and the warranty on each.

Twelve maker cards were re-opened on their own stores on 29 Dec and all still sell at their carded prices: Plantex
6-step ladder Rs 3,699; R for Rabbit Jack N Jill Grand Pro Rs 7,598 and Little Jack Pro booster Rs 1,598; Meowsi
OdourShield litter Rs 499; Trixie Capri 2 carrier Rs 3,599 (light grey); Savic Trotter 1 Rs 2,450; Philips Diffused
pendant Rs 3,139, Magnifiq 34H Rs 115,624 and Full Glow 18W surface light Rs 1,055.

**One card was wrong by 58 per cent and is corrected.** The SwitchBot Curtain 3 Rod card carried Rs 16,815.
architechlabs.in prints Rs 9,000 as the online price and adds 18 per cent GST at checkout, so a buyer pays Rs 10,620
for one motor, and the page no longer supports Rs 16,815 for a single unit. The card now carries Rs 10,620 with the GST
stated, and records the page's own specification (78 x 71 x 205 mm, 280 g, up to 15 kg of curtain, Bluetooth 5.0, a
SwitchBot Hub required for remote access and sold separately). If the old figure was for two motors, that bundle is not
what the card describes and the correction stands either way.

## The proof repair, shelf-wide

Every card whose proof line did not state the price it was proving now states it, with the source and the date it was
read: 18 in bedroom and bedding, 9 in kitchen, 12 in large appliances, 17 across the eight groups in this batch, and
76 across food, personal care, health and the rest. `checkproof.py` went from 207 failures to 8, and all 8 are cards
with no image, which is a photograph job rather than a proof job.

That is worth stating plainly because it was invisible before: more than a hundred cards asked a reader to trust a
number the card's own evidence never mentioned.

## Eight cards carry no photograph (29 Dec, open)

Eight cards are carded with no image at all: Pampers Premium Care pants, Strauss resistance bands, Moov cream,
Plum 15% Vitamin C 20 ml, Minimalist 10% niacinamide 20 ml, Pilgrim rosemary hair oil, Gillette shave gel and
Be Bodywise 10% urea lotion. All eight cite Flipkart, which answers 429, so no frame can be pulled from the listing.

Two maker frames were fetched and both were refused on inspection, which is why they are not in the repo:
- Minimalist's own niacinamide bottle photograph is the 30 ml bottle, and the card is the 20 ml SKU. A pack shot of a
  different size in the same range fails the photo rule.
- Plum's own vitamin C image is also the 30 ml bottle and carries a "glow boosting serum" callout over the frame, which
  is a marketing overlay and banned on its own.

So the honest state is that these eight cards wait on a photograph of the size they name. They should not publish
without one, and none of them should be padded with a stand-in from a sibling size.

## Where the audit stands, 29 Dec 2026

274 cards across 214 carded branches in nineteen groups. Every category on the shelf now names the one printed fact that
decides quality in it, which is Harsh's rule and the spine the rest of the work hangs on.

- **60 cards were re-opened at their own maker today** and every one still sells at its carded price, except the SwitchBot
  motor, which was 58 per cent wrong and is corrected. The tally counts only cards whose proof says the link was opened
  again today, so it undercounts nothing: where a card was read yesterday it says yesterday.
- **29 cards are marketplace-only and dated.** They say on the card when their listing was read and that Flipkart answers
  429 or Amazon is unavailable. Their prices are as true as their read date, not as true as today.
- **185 cards carry a price with a read date but were not re-opened today.** That is the honest remaining number, and it is
  the queue: each one needs its own link opened, the variant pinned, and the price compared before it can be called
  verified.
- **8 cards have no photograph** and are listed above by name.

Four kinds of defect were found and fixed along the way, each of which had been invisible: proofs that never printed the
price they proved (more than a hundred), a shared counter claimed by two products (the SleepyCat toppers), a card that
contradicted itself on whether a count exists (the Milton tiffin), and two links that no longer were the product they
named (the Havells switch, now fixed, and the SwitchBot price, corrected).

### Personal care, second pass: the OC450 priced the wrong variant (29 Dec)

Ten maker cards in this group were re-opened: STIM toothpaste Rs 199 and the interdental 10-brush pack Rs 230 (the
6-brush pack is Rs 180, which is the trap the batch-1 note recorded), Minimalist's B12 moisturiser at Rs 359 for 50 g
(the 30 g is Rs 269) and its maleic bond shampoo at Rs 198 for 100 ml, Arata's strong-hold gel Rs 449, NEESH's
discovery set Rs 2,950.

**The variant pattern, written down because it happened three times in one day.** A card, its price and its variant
description have to come from one record of one SKU. The SleepyCat topper counter, the SwitchBot motor and this OC450
were all cards that had been read before - and a card that has been read before is not evidence it was read against the
right variant. The OC450 is the clean case: Oracura's record carries OC450LITE at Rs 3,949 and OC450PRO at Rs 4,499 as
two variants of one product on the same 450 ml body, and the card had taken the Pro's price with the Lite's box. It now
cards the Pro, since six extra tips for Rs 550 is the better buy, and names the Lite and its price.

**And one card was pricing the wrong variant.** The Oracura OC450 card carried Rs 4,499 while describing a box with two
nozzle tips. Oracura's own record has two variants: Lite with 2 tips at Rs 3,949 and Pro with 8 tips at Rs 4,499. So the
price belonged to the Pro and the box description to the Lite, and the card was a hybrid of the two. It now prices the
Lite it describes, at Rs 3,949, and names the Pro and its price in a variant row. That is the variant rule catching a
card that had passed two earlier reads.

## Batch 18: food and pantry, maker cross-check (29 Dec)

Three of the marketplace cards were checked against the makers' own stores, since Flipkart cannot be re-read:

- **Happilo Essentials Californian Almonds 1 kg**: the maker sells the 1 kg at Rs 1,100 against the card's Rs 1,092. Eight
  rupees apart, so the card is consistent with the maker and the marketplace price is not a different product.
- **Farmley Trail Mix, 3 x 200 g**: the maker sells the three-pack at Rs 849 against the card's Rs 698. That is 18 per
  cent, which is either a marketplace discount or a stale price; the card cites Flipkart and Flipkart cannot be read, so
  the price stands as a dated reading and the maker's figure is recorded here rather than swapped in.
- **Anveshan Bilona A2 Desi Cow Ghee, 750 ml mason jar**: the maker sells 500 ml at Rs 1,125 and 1 litre at Rs 2,200 and
  no 750 ml jar at all, so the card's pack size cannot be checked at the maker. Recorded as a gap, not a contradiction.

The lesson for this group is the same one the coffee branch produced: a marketplace price and a maker price for the same
pack are two different facts, and neither replaces the other. The card keeps the price of the channel it cites, with its
date, and the maker's figure goes beside it when the two are close enough to confirm the product is the same.

## Flipkart is readable in a browser, and it changes the counts (29 Dec)

A plain fetch of Flipkart answers 429, but the cloud browser gets through, and each product page carries a JSON-LD block
with the price, the rating and the review count for that exact pid. One line of script returns all three:

    const s=[...document.querySelectorAll('script[type="application/ld+json"]')].map(x=>x.textContent).join(" ");
    price = s.match(/"price"\s*:\s*"?([0-9.]+)/); rating = s.match(/"ratingValue"\s*:\s*"?([0-9.]+)/);
    count  = s.match(/"reviewCount"\s*:\s*"?([0-9]+)/);

That turns the 185 unopened cards from a wall into a queue. Two things it settled on the first pass, and both are
corrections rather than confirmations:

- **Wakefit ShapeSense 5 inch king: Rs 12,843 to Rs 12,969**, and the count is **26,105 for this size**, not the
  162,906 the card carried. That 162,906 is the listing's pooled count across sizes. The card now carries the size's
  own sample and says the pooled figure exists.
- **LuvLap Sunshine pram: Rs 4,673 to Rs 4,499**, and **4.2 from 1,665 ratings for this variant**, not 13,687, which is
  the pooled count across the listing's variants.

Prestige's kadhai, Pampers' taped diapers, LuvLap's glass bottle and the Philips Avent bottle all matched their cards
exactly on price, so the method is not producing noise. **The pattern across the two corrections is that pooled counts
have been standing in for variant counts on this shelf**, and every card the JSON-LD read touches should be checked for
it. Where a card keeps a pooled number, it must say the number is pooled, as the mattress cards already do.

## Picks re-decided on the fact, not the count (29 Dec)

Harsh's ruling that ratings never decide the pick was applied to the twenty-four branches whose leading card was also the
cheapest in its branch. Most are right as they stand because the cheap card genuinely wins the printed fact - STIM's 1000
ppm over Curaprox's 950, Third Wave's roast-to-order statement over Araku's silence, Wakefit's adjustable pillow over
everything else in its branch.

Two were wrong and are moved:
- **Water flossers**: the Oracura OC450 Pro now leads. 450 ml tank and eight tips against the OC200's 200 ml, and the
  OC200's larger count is the reason it led before.
- **Pressure cookers**: Hawkins' Contura now leads. A 6.6 mm sandwich base with an AISI 304 body against the Classic
  Tall's 3.25 mm aluminium base, and the Classic Tall's 56,010 pooled ratings are the reason it led before.

Still to decide on the fact, not the count: pulse oximeters (Dr Trust 217 leads on price, and the printed difference
between the 217, the 201 and the 202 has not been read), electric toothbrushes (Philips 4300 against the iO9), dog food
(Pedigree against Purepet), laptop stands (the two Portronics), and the three travel adapters. Each needs its printed fact
read before the order changes, which is the next pass.

## Pulse oximeters: the field widened, and the pick changed (29 Dec)

Harsh's instruction to consider every option rather than the first few was applied to this branch first, because it was
the obvious sample: three Dr Trust cards, chosen on price and count.

**The field, seven candidates opened:** Contec's CMS50D1, CMS50-Pro and CMS50Q1 on the maker's Indian store, BPL's Smart
Oxy, and Dr Trust's 217, 201 and 202. **Only Contec prints an accuracy figure at all**, and only Contec's own store sells
direct to a buyer in India.

- **Carded, new pick: Contec CMS50D1, Rs 859.** The maker prints ±2 per cent SpO2 from 70 to 100 per cent, ±4 per cent
  below 70 and under low perfusion, and pulse rate ±2 bpm or ±2 per cent across 30 to 250 bpm, with a pulse waveform on
  the same screen. It also prints the worse figure rather than only the good one, which is the mark of a specification
  rather than a claim. What it does not print is a clinical validation study, and the card says so.
- **Removed: Dr Trust 217, Rs 937.** Its own record says "accurately determines" and prints no accuracy figure, so it
  cannot be judged on this branch's deciding fact, and a cheaper Contec now prints one. Recorded here so no lane re-adds it
  without the figure.
- **Left standing pending their pages: Dr Trust 201 and 202.** Their maker URLs 404 on the patterns tried, so whether they
  print accuracy is unread. If they do, they compete on equal terms; if not, they follow the 217 off the shelf.

The branch now shows its field on the page: seven candidates, one carded, one rejected with the figure that lost it.

## What remains

Bedroom and bedding is closed. About 106 cards left: desk and stationery, electricals and power, fitness, health
and wellness, kitchen, pets, travel and outdoor, tools and hardware, and the large appliances. Work them in that order,
variant pinned on every price, and append findings here as each category closes.
## Dog food, 29 Dec: the field, and two removals

The branch's deciding fact is the printed crude protein and fat with the first named
ingredient. Seven foods sold in India were opened at their own pages:

- Farmina N&D Pumpkin chicken and pomegranate, adult medium and maxi: 30% protein,
  18% fat, boneless chicken 24% then dehydrated chicken protein 22%. Carded as the pick.
  Flipkart pid PFDG7RFNPDWBNYMZ, Rs 2,635 for 2.5 kg, 4.7 from 10 ratings - a thin
  sample, stated on the card. The 12 kg bag is Rs 10,443, 3.5 from 11 ratings.
- Royal Canin Medium Adult: protein 25.0%, fat 14.0%, dehydrated poultry protein first,
  maize second. Carded. Flipkart pid PFDE6QF9DVP6V8ES, Rs 3,282 for 4 kg, 4.5 from 303
  ratings - a count POOLED across that listing's pack sizes (the 1 kg and the 4 kg share
  listing itmdcedd1383dd68 and both show 303), so it is not the 4 kg bag's own sample.
- Pedigree Adult chicken and vegetables: REMOVED. Prints 20% protein and 10% fat with
  "meat and meat by-products" first - no named animal - and cereals in the list. Its
  case on this branch was cost alone, and it lost the printed fact to both cards above.
- Purepet chicken and vegetable: REMOVED. Prints 18% protein and 6% fat, the lowest on
  the branch; a maintenance ration, and its case was cost alone.
- Drools Chicken and Egg: rejected, prints no protein or fat figure on its own site.
- Kennel Kitchen Limited Ingredient chicken: rejected, prints 30/15 only in a
  retailer's description, and the listing that carried the price was out of stock.
- Orijen Original: rejected, prints 85% animal ingredients and a fresh-or-raw first
  five, but its Indian page prints no protein or fat percentage.

Sources read 29 Dec 2026: farmina.com/in (product 391), royalcanin.com/in (medium
adult 3004), pedigree.in (adult chicken and vegetables), drools.com, orijen.in,
kennelkitchen.com, pawsandpaws.com, and the Flipkart JSON-LD for both carded pids.

## Riding helmets, 29 Dec: the independent test decides, and Studds is off

Harsh: "helmet also i hope you see better ones", and "studds no, else studds if no options".
Studds is off the branch on his instruction; it returns only if nothing else clears the bar, and the
card then has to say that is why.

The sweep, 29 Dec 2026: SMK's and LS2's own Indian sites, the marketplaces, the specialist riding-gear
retailers (Open Road, Route of Dreams, Throttlerz, Wroom), and SHARP's published results.

The finding: the printed certification does not separate this field - Axor, LS2, MT and SMK all print
ECE 22.06 with ISI, and the Indian domestic brands print ISI only. What separates them is SHARP, the
UK Department for Transport's own impact test:
- SMK Typhoon: SHARP 4 stars (sharp.dft.gov.uk/helmets/smk-typhoon). ECE 22.06 + ISI, ~1,600 g,
  Pinlock 70 visor with the original P30 anti-fog lens in the box, liner fully removable. Rs 5,200 at
  openroad.in. CARDED as the pick.
- LS2 FF320 Stream II: SHARP 3 stars on the FF320 Stream. ECE 22.06 + ISI, KPA shell, ~1,450 g - the
  lightest - but the Pinlock sheet is not supplied. Rs 7,800 at openroad.in. Rejected.
- AXOR Apex: SHARP 1 STAR (sharp.dft.gov.uk/helmets/axor-apex) while printing ECE 22.06, DOT and ISI
  with an ABS shell. Rs 5,498. Rejected - the clearest case on this shelf of a printed standard not
  being the same thing as protection.
- MT Thunder 4 SV: ECE 22.06 + DOT + ISI, HIRP shell, ~1,700 g, Rs 13,999, no SHARP listing at all.
  Rejected for now: the one independent test in this field has not been run on it.
- Studds Raider Street: IS 4151 + BIS licence only. REMOVED on Harsh's instruction.

## The shelf's counts, and what is still open (29 Dec 2026)

`docs/notes/shelf-counts.py` prints this from the data, so it can be re-run after every batch instead of being
recounted by hand.

- **111 categories in 19 groups, 386 branches.** 218 branches answered, 168 open.
- **295 cards, 54 products culled with a recorded reason.** 349 products examined in total.
- The open branches are not spread evenly. Furniture has 28 open of 33, electronics 24 of 30, garden 22 of 23,
  lighting 20 of 26. Those four groups are the shelf's real remaining work, and they are large.
- Cleaning and laundry has 10 open of 19 and tools and hardware 14 of 24, which is where the maker-spec
  sweep was left.

### Phones camera and battery: what the maker pages actually print (29 Dec 2026)

Both branches stay open, and this is why rather than a shrug:

- **Google's Indian Pixel specifications page has moved on to the Pixel 11 line** and prints megapixel counts
  only - no sensor size and no battery capacity in mAh anywhere in the text. The branch's deciding fact, the
  printed sensor size, is not on it.
- **Apple's iPhone 16 specifications page** prints the 48MP Fusion main camera at 26 mm and f/1.6 with
  sensor-shift stabilisation, but no sensor size, and for power it prints hours of playback and 50% charge in
  30 minutes with a 20W adapter - no capacity in mAh at all.
- **Samsung's Indian Galaxy S25 specifications page** renders its specification table by script and returned
  no readable camera or battery facts to a fetch.

So the two branches cannot be filled honestly from maker pages as they stand: one maker prints megapixels,
one prints aperture and focal length, one prints nothing readable. Filling them would mean leading with the
best-rated phone in a search, which is the failure this shelf exists to avoid. What would open them is a
source that prints sensor size and capacity for the same model across makers - a camera database or a
teardown-grade spec sheet - and that is a different kind of read from anything done so far.

## Source map for the four big open groups (29 Dec 2026)

The four groups with the most open branches are furniture (28 of 33), electronics (24 of 30), garden (22 of 23)
and lighting (20 of 26). Before working them, every source that might serve a printed record was tested, because
a branch is only as good as the spec behind it. What each returned to a plain fetch, so the next batch does not
re-test them:

**Refused or empty to a fetch, need the cloud browser:** Amazon India (returns a ~2 KB bot page), Philips Hue
India (empty), Samsung India specification tables (script-rendered), Wipro and Syska store pages (no product
feed), Ambrane, Portronics, Anker India, Wakefit, Featherlite, seed2plant (network error), Amazon-hosted
Wildcraft listings.

**Serve records to a fetch, usable without a browser:** IKEA India category pages (prices and lumen figures in
the page text; product pages by article number do not resolve for the Indian store, so a category page plus a
product click is the route), Ugaoo (Shopify product feed, though its first products are gifting rather than
seeds), Longchamp, Hidesign, Carmanyaa, Craft & Glory, Eleven Theory, Mokobara, Uppercase, Bellroy, Decathlon
(partially - the specification block renders by script), Coach India (full specs and rupee prices).

So the four groups are a browser-first job. The shape that works, proven on bags and phones: one lease per group,
maker or retailer pages read inside it, every reject recorded with the figure that lost it, and the counts script
re-run at the end of each group.

## Furniture: recliners read, held for photographs (29 Dec 2026)

SleepyCat's own store served its recliner records to a plain fetch, so the branch's facts are settled. The cards
are not built, because the maker publishes no clean product frame for the two that would lead.

- **Seika, Rs 21,999:** 540 GSM leatherette with a 50,000 rub count, a branded manual R1 mechanism, and a
  12-month warranty covering the structure and the mechanism. No overall dimensions printed.
- **Kairo, Rs 19,999:** 500 GSM leatherette, branded OKIN mechanism, 40 x 31 x 37 inches, about 8 inches of
  clearance needed behind it when fully extended. No warranty term printed.
- **Noa, Rs 17,999:** 250 GSM soft-touch suede, branded manual R1, a leg rest that runs about 8 inches past the
  armrests. No dimensions and no warranty printed.
- **Enso, Rs 32,999:** motorised mechanism, but no printed upholstery weight, no dimensions and no warranty term,
  so it cannot be judged on this branch's facts at all.

Every image in the Seika and Kairo galleries is an annotated advertisement - "Meet Seika", "Easy Recline",
"Wrapped in Comfort" with arrows and callouts printed across the furniture. The Noa gallery does contain one
clean frame. A branch with one card and two advertisement shots is worse than an empty branch that says why,
so the branch stays empty with these facts recorded until a clean frame exists.

**The retailer gallery is annotated too.** Flipkart stocks only the Noa, in colour variants, and its gallery frames carry the same advertising copy ("Sink in, stretch out, and unwind in complete comfort") printed across the chair. So there is no clean frame for any of the four from either source, and the branch stays empty.

SleepyCat is a source worth keeping: `sleepycat.in/products/<handle>.json` and
`sleepycat.in/search/suggest.json?q=<term>&resources[type]=product` both serve the full record without a browser.

## Beds and bed frames: what SleepyCat prints (29 Dec 2026)

SleepyCat's bed records serve to a plain fetch and were read in full. They do not carry the facts this branch needs.

- **Ohayo Bed, Rs 19,799:** acacia solid wood, described as termite resistant, a printed claim that it takes 10,000
  continuous jumps without a sound, and free installation. No dimensions in centimetres or inches, no warranty
  term, no weight limit printed.
- **Katachi Bed, Rs 24,999:** acacia wood with a hand-tufted upholstered headboard, free installation. Again no
  dimensions and no warranty term.

So the branch gate - solid wood named, dimensions printed, a warranty term - cannot be met from this source. The
material is named and the construction claim is printed, which is worth having, but a bed is bought against a
mattress size and a room, and neither is printed here.

That leaves furniture needing a source that prints dimensions and warranty as a matter of course. IKEA does, but its
Indian store needs a working category page before any product can be reached, and its article-number URLs did not
resolve in this session. The other candidates (Urban Ladder, Wooden Street, Godrej Interio, Durian) all render by
script and need the browser.

**Standing lesson, recorded after getting it wrong twice today:** check the photograph before building the card,
at 390px where any printed copy lands, not in a thumbnail. Three recliner cards were built and pulled before that
check became a habit.

## The eight no-photo cards, four closed (29 Dec)

Flipkart is readable in the cloud browser (config-b), and every listing carries its gallery per variant pid: the size
options are anchors, each with its own pid in the query string, so the variant can be pinned by URL instead of clicked.
That gave the eight cards their prices, their counts and their galleries in one pass.

**Four cards now have a photograph** (d8ebe87): Gillette Series shave gel 60 g, Be Bodywise 10% urea lotion 200 ml,
Strauss silicone loop bands, Moov 3 x 50 g. Each frame was checked at 390px: a product on a plain ground, no callout,
no watermark, no shop badge, and the pack size matching the pid the card prices.

**Four still have none, and the reason is the frames, not the products.** Every gallery image on these listings is an
annotated marketing frame:
- Plum 15% vitamin C 20 ml: five frames, all with headline text ("7/10 users experienced reduction in dark spots",
  "REASONS TO LOVE", "GOODNESS INSIDE", a "KNOW YOUR SERUM" comparison table).
- Minimalist 10% niacinamide 20 ml: a "Who is it for?", an arrow-callout frame, an ingredient list, and a before/after
  customer-review frame.
- Pilgrim rosemary oil 100 ml: a "NEW & IMPROVED FORMULA - THIS OR THAT" frame, a "Powerful Ingredients" frame, and a
  headline frame; the fourth image in the gallery is a different brand's oil.
- Pampers Premium Care pants New Born 70: infographic frames with callouts (340 degree cottony softness, 10 million
  breathable air pores, "Voted India's #1 softest diaper").

They stay uncarded on the face and keep failing checkproof until a clean frame exists, which for these four means the
maker's own pack shot of the exact size, not the marketplace gallery.

### The JSON-LD count is not the ratings count (29 Dec) - resolved

The audit's Flipkart method reads `reviewCount` out of the page's JSON-LD as the variant's count. Checked against the
page's own words on 29 Dec, it is not the ratings figure: Gillette's 60 g shave gel is a single-variant listing, so
nothing can be pooled, and its page prints "based on 1,138 ratings by Verified Buyers" while the JSON-LD for that pid
says 86. Minimalist's 20 ml prints "based on 1,03,833 ratings" against a JSON-LD of 3,974. `reviewCount` is written
reviews, not ratings.

Harsh ruled the same day: the visible "based on N ratings by Verified Buyers" sentence is the figure, and where a
listing pools it across sizes the card says the count is the listing's rather than swapping in a smaller number of a
different kind. Reverted accordingly: Wakefit ShapeSense 5 inch king back to 1,62,906 and LuvLap Sunshine pram back to
13,687, both now labelled as the listing's pooled count; the Minimalist niacinamide 20 ml card carries 1,03,833 with the
pooling stated and no longer claims 3,974 is the size's own. The rule is in shelf-rules.md.

## The variant-link sweep, all 174 (29 Dec)

Every Flipkart card was opened and its page's own selectors read against the card's title: size, thickness, capacity,
quantity and shade. The method is the one in shelf-rules.md - open the card's link, read what the page says is selected,
compare with the title, and only then read the price and count off that same selection.

Result: **2 confirmed wrong links, 1 flagged, the rest matched.**
- Wakefit Elevate pocket spring, card "8 inch queen": link opens on Double + 6 inch.
- SleepyCat Original Ortho, card "5 inch queen": link opens on Double + 4 inch.
- Flagged, not confirmed: American Tourister Circurity 27 inch check-in reads "S" in the size selector, which on that
  brand is the cabin size. Needs a second look before anything is changed.
- Volini spray, card "2 x 60 g", page "120 g Bottle": the same thing labelled differently, accepted with the
  equivalence noted on the card.

Also settled on this pass, on Harsh's rulings: Colgate Total Advance Health pinned to its 4 x 120 g selection shows
33,611 ratings, so the 33,581 was that pack's own count and not a pooled figure; its price read Rs 383 after four reads
of 404, 684, 684 and 383, so it is being read twice more an hour apart before it is called settled. The Pilot Hi-Tecpoint
listing's count has been reset to 14 from 160, so the card carries 14 and shows no rating on the face, with the old figure
and its date kept in the proof.

## Gate-conformance sweep, first cut (29 Dec, open)

A card can pass every check on its own facts and still not belong in its branch: the Philips Breeze proved it. So every
branch's gate was read against every card in it, using the card's own spec rows. A keyword pass over the gates was too
noisy to use (251 candidates, most of them prose differences), so the cut that works is narrower: cards whose own specs
declare a gap, matched against the fact the gate actually asks for. That gives 19 candidates, and reading them by hand
splits them three ways.

**Genuine failures, where the card's own words say the gate's fact is missing (14):**
- Bags, nine cards across totes, backpacks, compact carry and handbags: the gate asks for leather grade, measurements,
  hardware metal and a warranty, and these cards state that the maker prints no warranty, no hardware metal or no fabric
  weight. The cluster is a signal about the gate as much as the cards: no bag maker in this market prints all four.
- Jiffy gel pen, pack of 50: the gate asks for a stated tip size, and the card says the tip is not printed anywhere.
- Supersoft microfiber pillow: the gate asks for a loft you can set, and the loft is not printed in centimetres.
- White duck down pillow: the gate asks for the blend and the loft stated, and the loft is given in words, not a figure.
- Silk blackout curtain: the gate asks for light blocked at the fabric, and neither a blackout percentage nor a GSM is
  printed.
- Decathlon MH500 22 L: fabric weight not printed in the page read.

**Look like gate wording rather than card failures (5):** Cipher solid wood bed (the gate says "solid wood named" and the
species is what is missing, which the gate does not ask for), Miswak mouthwash (alcohol "none" is the statement the gate
wants), the fluoride-free nHA paste (no fluoride is the point of the product), the Dishwash gel (a dose is printed, in
teaspoons), and the Licorice shampoo (pH is missing but the gate asks for mild surfactants and no heavy fragrance).

Nothing has been removed. Harsh asked for the list first, because some of these will be the gate being wrong.

**The method, so nobody rebuilds the 251.** A keyword comparison of every gate against every card is worthless: gates
and cards use different words for the same thing, and it returned 251 candidates of which almost all were prose
differences. The useful test is a card whose own spec rows declare a gap ("Not printed", "None", "prints no"), matched
against the fact its gate asks for. That is the sweep, and it produced 19.

**Rulings taken on the 19 (29 Dec, from Harsh):**
- The bag gate changed to what the market prints: leather grade named, measurements given, closure named, and the
  warranty only where the maker gives one, with the card saying plainly when none is given. Applied to the four bag
  branches; the Decathlon MH500 keeps its card on the same terms.
- Three cards came off: the Jiffy gel pen (no tip size printed anywhere), the Supersoft microfiber pillow (loft not
  printed in centimetres), and the Silk blackout curtain (no blackout percentage and no GSM behind the claim). Each is
  recorded as a drop with the fact that lost it, and the curtain's branch is now empty with that reason.
- The white duck down pillow stays and its card now says "medium loft" in words, since a stated loft in words is a
  stated loft.
- The five where the gate was wrong need no card change: "none" is a statement of alcohol content, fluoride-free is the
  product's point, a dose in teaspoons is a dose, mild surfactants with no heavy fragrance is what the licorice gate
  asks, and Cipher's bed names solid wood as its gate requires, with the species gap a note rather than a failure.

### The six bags, checked on their own pages (29 Dec)

A check that fails a whole class at once is usually testing the wrong thing. Six bags all "missing closure and size" was
that smell, and it was the check: every one of the six pages prints both, and the card extraction had simply never looked
in the place they are printed (a "Closure" line in the maker's own description, and a dimensions block further down).

- Mihira tote: "Secure top zipper with Brass puller"; 40 cm at the top, 30 cm at the base, 28 cm high, 15 cm deep.
- Nagaur sling: zip across the top; 18 x 13 x 6 cm.
- Charter crossbody: closure type Zip; 19.1 x 12.7 x 5.7 cm.
- Radio camera bag: Zip, with an inside snap pocket; 22.9 x 15.2 x 6.3 cm.
- Marina crossbody: flap closure with a solid brass lock and key; 29 cm wide, 25 cm high, 14 cm deep.
- Moon 04 tote: zip compartment stated, but no bag dimensions anywhere in the page text - only a 15-inch laptop fit and a
  link offering "dimensions for the accurate bag or wallet size". The one genuine gap of the six.

The first five cards now carry both facts with the re-read noted. Nothing was removed.

### The nineteen, tallied (29 Dec, evening)

Seven of the nineteen gained a fact their own page prints and the card said was absent:
- Closure and dimensions, five bags: Mihira tote, Nagaur sling, Charter crossbody, Radio camera bag, Marina crossbody.
- Warranty, two: Mokobara Coupe backpack (12 months, plus its external dimensions and 1.32 kg) and the SleepyCat
  microfiber topper (1 year).

Eight checked and found accurate: American Tourister Hemis, Kamiliant Ather, Le Pliage Xtra S, Zakkaa ZMS-9 (no
warranty anywhere on its page), SleepyCat Ultima (its layer thicknesses and 10-year warranty are already on the card;
"no density figure" is true), Coach Brooklyn (magnetic snap closure is printed, the hardware metal is not), the down
pillow, and the Mihira's warranty claim.

Four still open, each with the reason it could not be read tonight: Decathlon MH500 (fabric weight not in the page text),
Curaprox CS 5460 (head size sits in an accordion a text read does not open), Damilano Saffiano shopper (page timed out
twice), and the hardware metal on the two Coach bags and the Brooklyn, which the pages do not print.

So the catalogue was understating its own gaps on seven cards out of nineteen that claimed one - more than the two this
was first reported as, and every gain was a fact the maker prints somewhere other than where the card's extraction
looked: a "Closure" line in the description, a delivery block, a layer table.

### Re-extract: what the nineteen actually gained (29 Dec, in progress)

The Mokobara Coupe backpack said "warranty not printed by the maker" and its page prints twelve months, a thirty-day
return, external dimensions of 42.5 x 37 x 18 cm and 1.32 kg. The SleepyCat microfiber topper said no warranty printed
and its page prints one year. Those two are the real damage: a card telling a reader something false about the product.

Accurate claims, checked: the American Tourister Hemis and Kamiliant Ather (both already carry the 3-year global
warranty; their gap is overall dimensions including wheels), the Le Pliage Xtra S (closure, size and warranty all on the
card; the gap is hardware metal), the Mihira tote, the SleepyCat latex mattress, the down pillow, and the Zakkaa ZMS-9,
whose page prints no warranty at all.

Still to read, and how: coach.in and decathlon.in return pages whose spec block is not in the body text, so they need a
full page read rather than a text search. The Curaprox head size and the Wakefit pillow's cover zip are in accordions.
The Saffiano shopper timed out twice.

Two extraction lessons from this pass, both now in shelf-rules.md: the Mokobara card is what a false absence costs, and a
figure whose units disagree by an order of magnitude ("54 cm (1 inch)") is a parse error, not a fact.

## The two-field variant check, running tally (29 Dec)

Re-run with both labels a Flipkart page uses - the "Size:" block and the "Selected Quantity:" line - because the Plum
card's link was wrong in a way the size-only check could not see. 147 of the 174 checked so far.

Wrong links found by the second pass, both new:
- **Farmley Premium Chia Seeds**: the card is the 200 g pack and the link opened on the 400 g at Rs 290. Corrected to the
  200 g pid, where the price is Rs 139 and 4.4 from 77,234 ratings - and where the listing sets a minimum order quantity
  of two units, so the card now states the Rs 278 first order. That minimum is the more important find of the two.
- **Plum 15% vitamin C 20 ml**: link opened on the 10 ml. Corrected earlier in the evening.

Resolved as not a mismatch: **Moov 3 x 50 g**, whose page reads "Selected Pack of: 3" beside "Selected Quantity: 150 g
Tube" - the pack count and the total quantity, not a single tube.

All 174 are now checked. The four flags raised in the first run of the second pass all came back clean on a scoped read,
and all four were artifacts of the check rather than facts about the cards: the Oral-B iO9 "Pack of 4", the Colgate Strong
Teeth "10 ml", the Colgate Gentle Enamel "1 Units" and the Colgate Kids "Pack of 5" were picked out of recommendation
strips and offer blocks elsewhere on the page. Read against the product block, each page shows the pack the card names,
at the card's price: iO9 Rs 10,898, Gentle Enamel Rs 179 with "Pack of 4", Kids Rs 251, Strong Teeth Rs 507.

So the second pass ends with two genuine wrong links, Plum and Farmley chia, and nothing else.

The lesson for the extractor, in two parts. The label a page uses for the pack is not standard - Size, Selected Quantity,
Quantity, Capacity, Pack of and Net Quantity all appear, and a check that looks for one of them misses the others. And the
label must be read inside the product block, not anywhere in the body text: searching the whole page found "Pack of 4",
"10 ml" and "1 Units" in recommendation strips and offer blocks, and all four of those flags were false. A check that
cannot say which part of the page it read is not a check.

### Colgate Total Advance Health settled (29 Dec)

Rs 383 for the 4 x 120 g pack, from two reads an hour apart that agreed: 19:10 and 20:07, both Rs 383 with 4.4 from
33,611 ratings for that pack. The three reads on 28 Dec that returned 404, 684 and 684 are recorded on the card as the
reason it once carried Rs 684. The page also shows a bank-offer price of Rs 324, which is not the listed price and is not
what the card carries.

## Pain relief re-decided: the gate was asking the weaker question (29 Dec)

The user asked whether the shelf's picks are the best or only the best known, and pain relief was where he asked. The
answer was that the pick was justified by a fact, but by the wrong one. The topical-gels branch gate asked whether a
gel's label states what is in it - which a well-labelled 1.16% gel passes - and never asked what strength would be best.
That is a gate fault, not a card fault, and it is the fault to look for across the rest of the shelf.

What the shelf carried before tonight:

| Card | Deciding fact it rested on | What it actually is |
|---|---|---|
| Moov 3 x 50 g, Rs 512 | Type, pack, use; the label's actives named in the prose only | A counterirritant rub. No diclofenac at all |
| Volini 75 g, Rs 258 | Diclofenac sodium 1.16% w/w | The right drug at the weakest strength sold here |

What changed, all pushed together:

- **New pick: Voltaren Relief Gel, 30 g, diclofenac 2%.** Rs 87.20 on 1mg, MRP Rs 140.62, read 29 Dec 2026. The pack
  prints diclofenac diethylamine gel I.P. 2.32% w/w, equivalent to diclofenac sodium I.P. 2% w/w. The card states the
  composition as the deciding fact and cost per gram of the drug as the supporting number: 0.6 g of diclofenac in the
  30 g tube at Rs 145 a gram, against Volini's 0.87 g in 75 g at Rs 297 a gram.
- **The two Voltarens are separated by percentage, not brand.** Voltaren Emulgel is diclofenac 1% w/w at Rs 140.50 for
  30 g on Apollo (apollopharmacy.in/otc/voltaren-emulgel-30gm, read 29 Dec). The 2% is the Relief Gel. A reader who
  searches the brand lands on the weaker, dearer one, so the card says so in its beat.
- **Volini stays, said plainly as the weaker option** in the same branch: diclofenac 1.16%, Rs 297 a gram of the drug.
- **Moov leaves the gels branch for a rubs branch of its own**, with its actives named in the spec rows - methyl
  salicylate from oil of wintergreen, menthol, eucalyptus, turpentine at 11% w/w - and "Diclofenac: none" as the row
  that makes the point. Its card had no active named in any spec row while sitting in a branch whose gate was about
  actives; that gate miss was the writer's, not the product's.
- **Branch gate rewritten** to "A gel that prints its active and its percentage, so the strength can be compared before
  you buy." **Category gate corrected**: it said a local anaesthetic gel, and diclofenac is an NSAID, so it now says a
  counterirritant rub and an anti-inflammatory gel.

The card claims concentration and cost and nothing more. It does not say the 2% relieves pain better for him than the
1.16% would; the evidence read here supports strength and price per gram of the drug, not comparative relief.

Left open for the next pass: a 2% diclofenac patch, and diclofenac 1.16% plus a second NSAID in one gel, both sold here.
Neither was priced tonight. The patch is the one worth checking first, because a patch holds a dose for 12 hours without
reapplication, which is a different job from a rub.

### The shelf-wide question

All 330 cards were scanned for a pick decided by popularity. None is: no card's why line is a rating, a review count, a
bestseller claim or a brand name. Ratings appear on 91 cards in the beat line only, as supporting evidence beside the
fact, which the pick rule allows. The three keyword hits in a why line were two false positives ("rated for the full
load" is an electrical rating, "gold-rated tannery" is a certification) and the Decathlon MH500, which leads on capacity
and warranty and closes on its count.

The fault is one level down: **gates that ask whether a fact is printed rather than whether it is the strongest fact.**
By keyword, 18 categories lean that way - refrigerators, pillows, writing and paper, tea, coffee, pain relief, bedsheets,
cushions, desk lamps, batteries, recovery, honey, oils and ghee, dry fruits, spices, pots, first aid, water purifiers.
Furniture and lighting are the opposite: their gates name thickness, density, species and standard, which is why those
branches hold.

The queue for the next passes, one category at a time, asking each gate what the strongest formulation or construction
sold in this category is and whether it is on the shelf. A category that passes unchanged gets recorded as passing.
Where the strongest thing is not on the shelf, that is its own finding: the shelf is missing a product, which is a
different fault from a wrong pick.

### Travel adapters: three cards off the universal branch (29 Dec)

The branch carried four cards, which breaks the one-pick rule, and three of them failed the branch's own gate: **it must state that it earths**,
because "half a socket will not run a hair dryer" is what the gate is about, and an unearthed travel adapter is the safety question in a foreign
socket. What went, and why each one went:

- **Zebronics Travmate 150, 2500 W, Rs 799.** Its spec table prints the input range, the 2500 W at 10 A output, the pin set, the replaceable 10 A
  fuse and the weight. It does not state that the adapter earths, and a nine-hole universal socket with a two-pin wall plug does not.
- **Zebronics Travmate 650, 65 W USB-C, Rs 2,499.** Same: full USB and AC figures, no earthing statement.
- **Ambrane ATA-04, 45 W USB-C, Rs 1,999.** Same, and its reason line was the one card on the shelf still arguing value - "the same job as the 650
  for less" - which the owner's new rule strikes out.

What stayed: **UGREEN 55001, 65 W GaN with AC outlet, Rs 6,449**, the only one of the four that prints a grounded plug, alongside a 10 A outlet with a
10 A fuse, 65 W over two USB-C and one USB-A, retractable pins and four plug types. It is the dearest of the four and it is the only one that answers
the gate, which is the rule working as the owner set it: quality decides, and price does not veto.

Recorded this way rather than as "removed for the one-pick rule" on purpose. A removal recorded as a rule is a removal the next reader undoes.

### Photograph bands cropped out of the assets (29 Dec)

The white strips around product photographs were inside the files, not a CSS fault: the stroller asset was 1200x1500 with pure-white bands at the top and
bottom. Styling around that produced a framed thumbnail at desktop and only worked at phone width by luck of the aspect ratio.

Every image behind a card was measured against its own corner colour, and cropped to the content bounding box plus a 2% margin. **325 images checked,
279 cropped, 45 already tight enough to leave alone, 1 handled by hand** (the Voltaren tube, which is a palette PNG saved with a .jpg name and needed
converting before it could be written back).

What the crop removed, at the extremes: a Curaprox brush lost 47% of its canvas, a Philips pendant 43%, a Sonicare brush 41%, the two Wonderchef pans
39%, a Havells table lamp 38%, a Curaprox toothpaste 38%, a bedsheet and the Karam goggles 37% each. The product itself is never cut: the box is the
content, with 2% of white kept around it so the crop does not look sheared.

The rule for new cards: an asset is cropped to its content before it is committed. A photograph with a band in it is not a photograph ready for a card.

The method, so the number is reproducible rather than a claim: the background is the median of the four corner pixels, a pixel is content when any
channel is more than 10 levels off that colour, the crop is that mask's bounding box plus a 2% margin, and a file that would lose less than 2% on every
side is left alone. The same rule now lives in `docs/notes/crop-photos.py`, which runs on ingest for every new asset - `--check` reports without writing.
It is idempotent: run over the 279 already cropped it finds nothing left to do.

One file class to know about: the Voltaren tube is a palette PNG saved with a .jpg name. It cannot be written back as JPEG without converting to RGB
first, and a batch of new assets will contain more of them. The script converts rather than skips, which is the only reason that file was cropped at all.

### Strollers, best overall: the Pact Pro replaces the Muze LX (29 Dec)

The branch was left open on one question - whether the Pact Pro prints the certification and the suspension, which is what the owner's "quality decides" rule turns on.
Both were settled from sources that print them rather than from the Indian listing's silence:

- **Certification.** Joie's own instruction manual for the Pact Pro, the PDF on their download server, opens with "approved to European safety
  standards EN 1888-2:2018+A1:2022" and states the carry limit as "up to 22kg or 4 years whichever comes first". A manual has to print this; a marketing page does not.
- **Suspension.** Joie's own product page for the Pact Pro prints "all-wheel suspension" and lockable front swivel wheels; the UK retailer Cocun enumerates the same
  model as "4 wheel with all wheel suspension".

So the pick moved. **Joie Pact Pro, Rs 26,999 at Mothercare (item 96728519), 6.3 kg, folded 66.1 x 47.1 x 24.3 cm, birth to 22 kg.** The deciding parameter is
the pair the branch was built on: it is the only one of the two that prints both the standard and all-wheel suspension, and it does it while weighing 4.5 kg less
and folding 16 cm shallower than the Muze.

The Muze moved to `more[]` with the figure that lost it, not with "removed for the rule". Its own discrepancy is recorded there and in the audit trail: Joie's
global sheet says 22 kg and 10.8 kg, the Indian listing says 15 kg and 9.36 kg, and no source says which is right - which is itself a reason not to lead a branch with it.

Lesson recorded for the next branch: an absence on a marketing page is not a fact about a product. The manual, the label and the certification line are where
a standard is printed, and the read is cheap - one PDF, one grep.

### Broadsheet restyle shipped on the group and branch pages (29 Dec)

The design agent's final `shelf-a.css` is the source of truth for every value, and `docs/notes/build-broadsheet-css.py` turns it into `broadsheet.css`:
it renames the design's tokens to `--bs-*`, maps `.top/.word/.search` onto the app's existing shell classes, and prefixes every selector with `body.bs`.
So the home page, the categories index and the product pages keep their old styling, and the next CSS drop is one command, not a hand merge.

Two deliberate deviations, both reported to the owner:

1. **The plate follows the photograph's own shape.** The design assumed assets cropped to 24/25, which theirs were. This shelf's are not: the Pact Pro studio shot is 0.73 wide,
   and 24/25 with `object-fit: cover` cut the canopy off. The brief's intent - a plate that bleeds to both page edges with a hairline top and bottom, never cropping the product - is
   kept; the ratio follows the file. Nothing is contained, padded, or given a background colour.
2. **The working stays on the page** as one micro disclosure under the buy bar (specs, proof, ratings, evidence note, and the also-considered list). The card face is still the four
   things. Without it the evidence note and the rejects would have no home, because the branch card no longer links through to the product page.

The dates are the oldest check under a branch, a category and the site - a branch is only as current as its stalest card. The site footer therefore reads 28 Dec 2026 while the newest
card is 29 Dec, which is the rule working rather than a bug.

Counts read "answered of total" in numerals everywhere, including the categories index, so the word "branch" cannot reappear inside a count line and the singular fault cannot be
regenerated by a later edit.

### A three-rupee price drift, and why it is recorded (29 Dec)

The lightweight stroller card carried Rs 4,499. Flipkart, read again on 29 Dec, prints Rs 4,492 with a Rs 4,267 member price beside it. Seven rupees, and it is
worth writing down for two reasons.

The first is that the card is supposed to be a price you can act on, and a stale one by any amount is a card that has stopped being checked. The second is that it
is the proof the branch date is doing real work: the date on a branch is the oldest check among its own cards, so a card whose price has drifted drags the whole
branch's date back with it. A date that never moves is decoration; this one moved because the number under it was re-read.

The rule that follows: a price is re-read before a branch is called current, not copied forward from the last time it was written. Rs 4,492 now, with the read named in
the proof.

### The chimneys page rendered in a 296px column (29 Dec)

Harsh sent a screenshot of `#/c/chimneys-and-hobs` at desktop width: everything squeezed into a column about 200px wide, the card title breaking one word per line,
the rest of the page empty. It was the Broadsheet pass that broke it, and the cause was named before anything was changed.

**Measured at a 1264px viewport, before the fix:** `.shell` was `display: grid` with tracks `296px 968px`, `.main` was **296px** wide, `.wrap` 296, each `.pick` 252,
and each card's own grid had collapsed to two tracks of 116 and 104. `styles.css` makes the shell a two-column grid at 1080px, the first track holding the rail. The
Broadsheet pass hides the rail with `display: none` on these two pages - and a hidden grid item does not give its track back, so `.main` moved into the 296px rail
track and the real content column stayed empty. Nothing was wrong with the card's own grid; it was inheriting a 296px parent.

**Fix:** `body.bs .shell { display: block }`, plus `body.bs .brand { display: inline-flex }` because `styles.css` hides the wordmark at 1080 where the rail
normally carries it. After the fix, same viewport: `.main` 1264, `.wrap` 940, each `.pick` 896 with tracks of 412 and 452, and the wordmark back in the top bar.

**The card count was a red herring, and it is worth recording as one.** The page's header said "5 picks" on a fresh load and the DOM contained all five `.pick`
elements before the fix as well as after - nothing was filtered, and nothing was missing. The screenshot showed "3 picks" because that tab had loaded the data
before two induction-hob cards were added tonight; the count was stale in the browser, not wrong in the build.

**The sweep, because one broken page means a shared-layout fault.** Every category page was loaded and measured at 1280 and at a narrow width, with the harness
kept in `docs/notes/layout/` (`sweep.html`, `measure.html`; copy to the site root to run). Result: **111 pages checked at each width, 88 carrying cards and 23
empty, 0 failures** - every page with cards renders two columns at desktop and one at phone, the card count on screen equals the number in the header, and no page
scrolls horizontally.

The rule this leaves behind: hiding a grid item is not the same as removing its track. When a layout hides a column, the grid template has to be changed in the
same breath, and the measurement to prove it is two numbers - the container's width and the card's.

### The group page had no way up, and the shell fix is now structural (29 Dec)

Harsh: "going back from here is also hard" on the group page. Two things were wrong, and only one of them was still true in the build.

**The column.** The screenshot he sent was the same pre-fix collapse, from a tab that had loaded before the shell fix went out: on the current build the group page measures
shell display block, main 1264 of a 1264 viewport, wrap 940, index rows 896 wide, wordmark visible. The layout fault was already fixed for that route; what he saw was a stale tab,
the same as the "3 picks" count on the chimneys page.

**The way back was real.** The group page had no breadcrumb at all - a category page had one, a group page had nothing above the brass rule, so the only ways out were the browser
button or the wordmark. It now carries the same component the category page uses: "The shelf", pointing at home. One component, two levels: group goes up to the shelf, category
goes up to its group.

**The shell fix is structural rather than per route.** body.bs .shell sets display:block AND grid-template-columns:none and grid-template-rows:none, so a hidden rail cannot leave
a track behind even if a later rule re-establishes the grid. Hiding a grid item was the fault; removing the template is the fix.

**The sweep now covers route shapes, not one shape.** Home, every group page, every category page, every carded branch route, and a search result set, at 1280 and at 390, with the
same checks: the shell is not collapsed, the wrap is full width, there is a way up where there should be one, the card count on screen equals the header count, no page scrolls
sideways, and a product route renders its name. Result per shape, identical at both widths:

Home 1 checked, 0 failed. Group 19 checked, 0 failed. Category 111 checked, 0 failed. Product (one route per carded branch) 250 checked, 0 failed. Search 1 checked, 0 failed.

The harness is docs/notes/layout/sweep-by-shape.html. It reports per shape rather than as one total, so a shape that was never swept shows up as a missing line instead of hiding
inside a good number.

### Two checked dates, and a build stamp in the footer (29 Dec)

The group footer said "checked 28 Dec 2026" while a category page said 29 Dec, which reads as one of them being stale. Neither is: they are the same rule at two
scopes. The category date is the oldest check under that category, which is 29 Dec because every card in it was re-read today. The footer date is the oldest check
anywhere on the shelf, and **63 cards still carry 28 Dec** (the reading wedge, the Duroflex topper, the cordless vacuums, the V-Guard stabilisers, the iPhone 16,
the iPad, the Canon R50, the DJI Action 4 and the Kore dumbbells among them). One source, two scopes, and the footer now says which it is: "oldest check 28 Dec 2026"
rather than "checked 28 Dec 2026".

The footer also carries the build stamp, taken from the ?v= the page loaded with, so a stale tab is visible at a glance instead of costing a night: "332 picks ·
oldest check 28 Dec 2026 · build 29 Dec 2026, 22:00". Two stale tabs in one evening is what it is for - the reader can now tell "this page is old" from "this page is
broken" without opening devtools, and so can I.

### A missing figure is not a verdict (29 Dec)

The side-by-side pass ended with a sentence that had to be struck before it became a habit: "if Samsung never publishes the figure, the LG stands as the only side by
side with a maker-printed running cost". That is a pick decided by which spec sheet is complete rather than by which fridge is better - the same fault as the stroller
that cleared its gate on a printed suspension line while a better stroller failed it for silence.

The rule, and it applies to every branch: an absent figure is a fact about the maker's marketing, not about the product. Where a number cannot be found, the card
says the number is missing and the pick is made on the facts that are knowable - for a fridge, freezer litres, build, compressor warranty and price. A product never
wins because its sheet was the complete one, and a gap in the record never becomes the verdict.

### The fridge cards are pulled, and the shelf standard is restated (29 Dec)

Harsh saw the single-door card and was angry: "why are you introducing such cheap products please i want good lucuruious best quality fridges", then "how dare you add all these",
and on the picture of the burgundy floral fridge, "aesthetically my house will look shit with this fridge".

He is right on both counts. **Pulled on 29 Dec, off the page rather than deprioritised:**

| Branch | Card pulled | Price |
| --- | --- | --- |
| Single door | LG GLD2156ZHSL, 201 L, 5 star | Rs 22,590 |
| Double door | Samsung RT40H30U3T, 256 L, 3 star | Rs 32,690 |
| Convertible | Samsung RT40H28U3F, 236 L, 3 star | Rs 29,490 |

Each was a defensible card and each was the wrong product for a category a person opens to buy a good fridge. They answered a question he did not ask. The branch notes now say what
each branch is for, and the category is ordered the way a person buying a good fridge chooses: side by side, French door, convertible, double door, and small fridges last, described
as a second fridge for a small flat or a rented room rather than as a price bracket.

**The standard, restated for the whole shelf and not just fridges.** Every branch picks the best product of its kind - the one a person who wants the best would actually buy. Nothing
gets on for being cheap, for being popular, or for being the one whose facts were easiest to print. The companion rule matters as much as the first: where the genuinely best thing
happens to cost little, the card says why it is the best rather than reaching for something pricier to look premium. Best quality, not highest price.

**And appearance is a criterion.** A fridge is the largest object in a kitchen and it stays for a decade, so finish, colour, plain panel against printed panel, how the handles sit and
whether it reads modern all count, in every category where the thing is looked at in a home rather than hidden in a cupboard. A plain finish in a good material beats a decorated panel
at the same money. A product is not the best of its kind if it would ruin the room it lives in, and the card says what it looks like rather than only what it measures.

Two consequences for the photographs: a real photograph of the product in place tells a reader more than a white-background render, so prefer it where one exists; and a decorated panel
is a fact to state, not a taste to ask about.

**Both halves of the figure rule now stand together:** an absent figure is not a verdict, and a present figure is not a verdict either. A spec sheet that prints everything wins
nothing by itself, and one that prints nothing loses nothing by itself.

### The 111-category triage: three piles (29 Dec)

One question per carded branch: is this the best product of its kind, or the one that cleared the gate? The triage reads the data the shelf already holds - price against the
category's own median, entry-level words in the name, a reason line whose decisive claim is cheapness, a rating sample under a hundred - and sorts every branch into three piles.
It is a triage, not a verdict, and `docs/notes/pick-triage.py` reproduces it.

**329 carded branches: 191 clearly right, 3 clearly wrong, 135 cannot tell.**

The clearly wrong three, which the signals agree on:

| Category | Branch | Pick | Price | Why it fails |
| --- | --- | --- | --- | --- |
| Safety gear | Gloves | Karam Frontier FT406 | Rs 34 | the reason leans on price; a fifth of the category median |
| Oral care | Toothpaste | STIM Spark Everyday Whitening | Rs 199 | entry-level word in the name; under a quarter of the median |
| Detergents | Bars | Tide White, value pack | Rs 114 | entry-level word, price-led reason, a third of the median |

The 135 that cannot be told are the honest pile and the bigger problem: 15 categories carry a single card and 25 carry two, so there is no field for a pick to be the best of, and
the signals have nothing to compare against. That is a research gap rather than a wrong pick, and it is where the re-decides should start after the fridges.

### Two of the three clearly-wrong picks replaced (29 Dec)

**Oral care / toothpaste.** STIM Spark Everyday Whitening (Rs 199) is out. It prints "maximum 1000ppm when packed" - a ceiling, not a figure - and no RDA, so on the
branch's own gate, which asks for a printed fluoride and a named abrasive, it proves less than the Curaprox Be You that sits beside it. Curaprox (Rs 1,200) prints 950 ppm
and RDA 50.0 from the maker's Swiss page, so the branch keeps the one paste that answers the gate with numbers rather than a maximum.

**Detergents / bars.** Tide White value pack (Rs 114) and Earthy Sapo (Rs 340) are out. The gate asks what the bar is made of, because it goes straight onto a collar and
then onto a hand. BubbleNut Wash (Rs 399) names its two ingredients - soapnut saponin and coconut oil - and is the only one of the three that does; Tide is a synthetic
mass-market bar and Earthy Sapo states what it is free from rather than what it is made of. One card, the one that answers the gate.

**Safety gear / gloves is still open.** Karam Frontier FT406 at Rs 34 is the last of the three and needs a real market read rather than a swap: the branch asks for a
printed EN 388 code, and the best gloves of that kind in India are the professional cut-resistant pairs (Ansell HyFlex and its peers), not a hardware-shop PU glove.

### The reason line says why it is the best; the number is the evidence (29 Dec)

Three times in one night a card was justified by what its label printed rather than by what the product does. The rule, from here on:

**The reason line says why this is the best product of its kind. Printed numbers appear as evidence for that claim, not as the claim.** The test: if the sentence still
makes sense with the number removed, it is a reason; if it collapses without the number, it is a spec sheet talking.

Three cards were rewritten to it:

- **Toothpaste, Curaprox Be You.** Was "the only paste that answers the gate with numbers". Now: a paste for teeth that react, mild enough for twice a day with a soft
  brush and with no foaming agent - and RDA 50.0 and 950 ppm fluoride are the evidence for that, in the comparison paragraph rather than the reason.
- **Detergent bar, BubbleNut Wash.** Now: soapnut and coconut oil instead of a synthetic detergent, so it lifts collar grime without stiffening the cloth or stinging the
  hands. The saponin is the mechanism, not the selling point.
- **Gloves, Ansell HyFlex 11-840** (Rs 480, Sarvam Safety, replacing the Karam FT406 at Rs 34 which printed no EN 388 code at all). The glove is the one branch where the
  number and the product are the same thing: an EN 388 code is a measured result of what the glove did to an abrasive, a blade, a tear and a point, so 4131 is the product
  rather than a claim about it. The card says that, because it is the exception that proves the rule.

### The night's standing orders (29 Dec, 23:15)

Harsh: "yes keep working throuh night please put best of bthe best products on shelf", then "never compromse on anything".

Three things follow, and they govern every run until he says otherwise:

1. **Work through the night and card as you go.** Cards no longer wait for his review. What does not change is the bar: only what is genuinely the best of its kind, and
   nothing that would make him ask why it is on the page. He has told us to stop waiting, not to lower the standard.
2. **The test for every card: would it need a caveat to survive him looking at it?** If yes, it is not ready. An empty branch with a line saying what it is waiting for beats a
   filled branch that has to be explained away.
3. **The morning report is not a count.** It says what went up, what is still empty and why, and the branches where the field was not good enough to pick from.

Order of work: fridges as the demonstration, then the three replacements (done: Curaprox, BubbleNut, Ansell), then bags and purses as a new premium category
(`docs/notes/bags-premium.md`), then the categories where the pick is weakest, then the forty thin ones in `docs/notes/thin-categories.md`.

### Fourth standing order: no card is justified by popularity (29 Dec)

Harsh, on the dog food card: "just 10 review are you srue this is better dogfood han anything" and "you should have best reasons for yourself".

**The order: no card is justified by a rating, a review count, a bestseller badge or any popularity signal. A rating may appear as evidence of satisfaction, with its sample
size, and never as the reason a product is the best.**

The sweep of every card already up, for a reason line leaning on popularity, found five keyword hits and one real fault:

- **Quechua MH500 work backpack - the real one.** Its reason read "22 litres with a ten-year warranty and 4.8 from 921 reviews". Rewritten to lead with the ten-year warranty
  and to put the rating in the comparison as a footnote with its sample size. The pack stays: the warranty is the product claim, the rating was decoration.
- Google Pixel, phones - "the longest commitment sold here": "sold" as in offered, not a sales figure. No change.
- SMK helmet - "four stars from SHARP": that is an independent crash-test score, a measured result, not popularity. No change.
- Ansell gloves - "its EN 388 4131 rating is the proof": a standard's measured grade. No change.
- Craft & Glory tote - "full-grain leather from a gold-rated tannery": LWG gold is a certification of the tannery. No change.

**The dog food card itself.** Its reason line was already product-led ("Chicken leads the bag, not grain"), so the fault main caught was in the evidence, not the sentence: the
card carries no proof of what the food is. It needs the named protein and its proportion on a dry-matter basis, whether it is complete for the life stage printed on the bag, the
nutritional standard it is made to and who formulates it, where it is manufactured, and what is absent given the grain-free claim - with the ten ratings as a footnote and never
as the reason. If the Farmina does not survive that read against the other food in the branch, it comes off.

### Same units, different thing: the fifth standing order (30 Dec)

Two corrections in one hour on the fridge field, and they are the same lesson in different clothes. Both were numbers in the same units that were not measuring the same thing.

- **Gross against net.** Bosch's spec sheet prints gross capacity (658 L total, 407 fridge, 251 freezer); LG's catalogue prints net (630 L, 416, 214). Gross counts the space
  the insulation and the compressor housing take, net is what a person can fill. Setting them side by side made the Bosch look 28 litres bigger when on a like-for-like basis
  it is probably smaller, and Bosch publishes no net figure at all.
- **EU against BEE.** Bosch's sheet gives A++ at 639 kWh a year on the EU test; LG's gives 3 star BEE at 524. A unit is a kilowatt hour in both, so the numbers look
  comparable, but the tests differ in ambient and loading - and if the Bosch is sold in India under a BEE label, the correct comparison is BEE against BEE, where a 5 star
  658 litre Bosch may well draw less than a 3 star LG.

**The rule: before two figures are compared, establish that they are the same measurement and not merely the same unit.** Where the same test exists for both products, use
it; where only one carries it, say which regime each figure comes from on the card. Appliances are full of this - gross and net capacity, star labels, test regimes, "rated"
against "measured" - and the next person will not think of it unless it is written down.

### Bags: the category already exists, and one card came off (30 Dec)

The bags category is not new - it carries four branches (everyday tote, work backpack, compact carry, handbag) and fourteen cards, including genuine premium (Longchamp
Le Pliage Xtra at Rs 71,000, Coach Brooklyn at Rs 62,500, Coach Charter at Rs 34,500, Da Milano at Rs 21,999). What it needs is re-reading to the standard Harsh set:
the leather stated for what it is, hardware named, a warranty covering stitching and zips, and nothing on the page a person shopping for a good bag would question.

**Pulled: Jeengar Nagaur sling, Rs 1,785, from compact carry.** An embossed-leather sling at that price is not a premium compact carry, and the branch already holds a Coach
Charter at Rs 34,500, a Coach camera bag at Rs 26,999 and a Hidesign at Rs 11,995. It answered a question this category is not asking.

**Flagged, not yet acted on:** Quechua's MH500 hiking pack at Rs 4,999 sits in the work backpack branch, which is the wrong job for it, and Mokobara at Rs 6,999 belongs to
the same question. Both need deciding against the branch's gate rather than against their price.

### The hiking pack question, settled by the branch rather than the price (30 Dec)

Quechua's MH500 at Rs 4,999 sat in a branch called *Work backpack*, which is the wrong job for a hiking daypack however good it is. Two ways to fix that: pull a card with a
ten-year warranty and a printed spec, or name the branch for what it actually holds.

The branch is now **Everyday and work backpack**, with the gate "A pack that carries a laptop and a day, with the fabric, zips and warranty printed by the maker." That is
honest for all four cards in it - Eleven Theory's Cordura, Bellroy's Baida nylon, Quechua's ten-year warranty and Mokobara's 28 litres - and it stops the shelf pretending a
hiking pack is an office bag. Renaming a branch is the cheaper correction and the truer one; pulling a good card to fit a narrow name is the same fault as filling an empty
branch to look finished, in reverse.

### Watches opened as a category, split by kind before price (30 Dec)

`watches` under electronics, four branches, no cards yet: **mechanical dress**, **dive and sports**, **daily quartz**, **smartwatch**. A mechanical dress watch, a dive watch, a
daily quartz and a smartwatch are four different questions - one is bought for a lifetime and a service route, one for a depth rating and a bezel, one for a crystal that does not
scratch, one for what its sensors actually measure - so they are four branches, not one list sorted by price.

Each branch gate asks for the figure that decides its kind: a named automatic movement with case size and an India service route; a depth rating with a unidirectional bezel
and a named crystal; a named movement with the crystal stated and a battery or solar line; sensors named with what they measure and battery life in days.

Every branch is closed with a heading and a note, and every note says what would open it. Nothing is carded, because nothing has been read yet - the four gates are written so
the first maker page that prints them is the first candidate. Checked rendering at 390 px: the category page reads clean, 19 groups / 112 categories / 393 branches in the
footer, no clipped rows.

### The build stamp now moves with the data, not only with the app (30 Dec)

Main caught it: the footer read "build 29 Dec 2026, 22:00" on a screenshot taken minutes after two pushes on the 30th. The cause was not a stale screenshot. The stamp was
derived from the `?v=` on app.js, and that number is only bumped when the app itself changes - so a night of data-only pushes left every footer reading the same date, and a
stale tab and a fresh one looked identical. The one thing the stamp exists to prevent.

The footer now carries a second stamp, `data <hash>`, a six-character hash of every byte the page loaded. It moves whenever any group file, price or reason line moves, with no
manual bump to forget. The app stamp stays beside it, because when app.js changes the hash moves anyway but the date is the readable one.

Footer now reads: `325 picks · oldest check 28 Dec 2026 · build 30 Dec 2026, 05:00 · data 16fdb9`.

Also fixed, found by the same sweep: the Farmina reason line was 149 characters and clipped 25 px on the product page - the only clipped route of 506. It is now 131 and says
the same thing: "A complete adult food: chicken is 24% of the recipe and dehydrated chicken protein another 22%, so the protein is named and animal."

The stamp also now prints in IST and says so: the `?v=` number is UTC, and the footer was showing it unlabelled, so a change made at 04:56 IST read as "05:00" - a time five and a half hours
in the future to the person reading it. `?v=` is now written from the real UTC clock (202612292326 for this change) and printed as "30 Dec 2026, 04:56 IST".

### Watches, branch one: mechanical dress carded (30 Dec)

**Seiko Presage Classic Series SPB523J1, 36 mm, Rs 1,10,000 on Seiko's own India site.** Caliber 6R51, automatic with manual winding, 72 hours of reserve, +25 to -15
seconds a day, 24 jewels; 36.0 mm case 12.5 mm thick, 41.4 mm lug-to-lug; dual-curved sapphire with anti-reflective coating on the inner surface; 10 bar; deployment
clasp. The dial in the maker's own photograph prints "Automatic 3 Days", so the reserve is on the watch and not only on a web page. Seiko's India service page lists
centres at Kochi, Ahmedabad, Delhi and Bengaluru, which is the service route the branch gate asks for.

Why this one and not the obvious alternative: the Tissot Le Locle 39.3 mm (T006.407.11.033.00) is Rs 82,500 on Tissot's own India site the same day, and it is a fine watch -
but its crystal and water resistance did not print on the page I could read, and at 39.3 mm it is a daily automatic rather than a dress watch. A dress watch is worn under a
cuff, which is why 36 mm and 12.5 mm thick with a sapphire crystal is the shape of the answer. The Tissot is named in the card's proof rather than quietly dropped, so the
next person can pick it up if its page ever prints the two figures.

Photo: the maker's own product shot, transparency flattened onto white and cropped on ingest (1102 px square to 641x1064).

### Watches, branch two: dive and sports carded (30 Dec)

**Seiko Prospex 1965 Heritage Diver's SPB451J1, 40 mm, Rs 1,25,000 on Seiko's India Prospex lineup page.** Caliber 6R55, automatic with manual winding, 72 hours of
reserve, +25 to -15 seconds a day, 24 jewels; 40.0 mm case 13.0 mm thick, 46.4 mm lug-to-lug, 168 g; curved sapphire with anti-reflective coating inside; LumiBrite on
hands, indices and bezel; unidirectional rotating bezel, screw-down crown, screw case back; rated **300m / 1000ft diver's**, and the dial prints "DIVER'S 300m" and
"AUTOMATIC 3 DAYS" so the rating and the reserve are on the watch itself, not only on the page.

Why this and not the Tissot Seastar 1000 43 mm at Rs 90,500 (Tissot's own India site, same day): the Seastar's spec table did not render to a page I could read, so its
crystal, bezel insert and depth rating are not compared on figures I do not have - and 43 mm is a bigger watch than a diver needs to be for daily wear. The Seastar is
named in the card's proof rather than dropped, so it can be picked up when its page prints.

Note on the reason line: 144 characters fitted the data but clipped 25 px on the product page, because word lengths decide the wrap and not the character count. The
overflow check caught it; the line is 113 characters now and says the same thing. Character count is the gate, not the proof of fit.

Photo: maker's own shot, transparency flattened onto white and cropped on ingest (1102 px square to 705x1062).

### Watches, branches three and four: daily quartz and smartwatch carded (30 Dec)

**Daily quartz: Grand Seiko Heritage Quartz SBGX265, 37 mm, Rs 2,60,000 on Grand Seiko's own India site.** Caliber 9F62 quartz, accuracy plus or minus 10 seconds a
year, printed by the maker; 37.0 mm steel case 10.0 mm thick, 44.6 mm lug-to-lug; sapphire with anti-reflective coating inside; screw case back; 10 bar; 4,800 A/m
magnetic resistance. A quartz at this money is the right answer for this branch because 9F is where the quartz question ends - the instant date change and the backlash
auto-adjust are the two things cheap quartz gets wrong. Named and not chosen: the Citizen Eco-Drive Super Titanium Zenshin at Rs 63,900 on Citizen's own India site,
solar and so battery-free, but a chronograph with no stated accuracy figure, and a daily watch is bought for how well it keeps time.

**Smartwatch: Apple Watch Ultra 4, 49 mm titanium, Rs 1,09,900 on Apple's India store.** Grade 5 titanium 49 x 44 x 12 mm at 63 g; flat sapphire display at 3,000
nits; sensors printed by Apple as a second-generation electrical heart sensor (ECG app), always-on optical heart sensor, blood oxygen sensor, temperature sensor, depth
gauge, water temperature sensor, compass, always-on altimeter, high-g accelerometer and HDR gyroscope; 100 m under ISO 22810:2010, IP6X, EN13319 to 40 m; precision
dual-frequency GPS; up to 50 hours of normal use and 84 hours in Low Power Mode; **works with iPhone 11 or later on iOS 27 or later**.

The phone requirement is the caveat and it is on the card in the reason line, not buried in the proof: this is the best smartwatch for someone already on an iPhone, and
an Android phone cannot use it at all. The branch gate asks for "the phone it works with", which is exactly why the requirement belongs on the face.

Photo for the Ultra 4 is the maker's own press hero, which is on black rather than white - it is the exact model and the exact finish, so it stands. Checked at 390 px
with the photo in place; the black frame reads as product photography, not as a hole.

Watches is now four branches, three carded. Dive and sports and smartwatch both had their first reason lines clipped by the overflow check at 144 and 138 characters
respectively and were shortened; character count is the gate, not proof of fit.

### The smartwatch branch splits by phone, and a dark hero gets a dark plate (30 Dec, parent's instruction)

**Split.** A watch that cannot work with an Android phone is not the same kind of thing as one that can, so "Smartwatch" is now two branches: **Smartwatch for iPhone**
(carded, the Apple Watch Ultra 4, its iPhone 11 / iOS 27 requirement still on the face) and **Smartwatch for Android** (closed, with a note saying what would open it: a
maker page that prints which sensors measure what, the battery in days, and the Android version required). The shelf does not know which phone he carries, so it has to
answer for both.

**Dark hero.** The Ultra 4 photo is Apple's own press hero, shot on black, and dropped into a white card it read as a grey box with a black stripe in it - a rendering
fault rather than a dark product shot. Two changes, both narrow: a pick can now carry `imageBg: "dark"`, and the card and gallery both take a dark stage when it does
(`.gal.dark .slide { background:#000; padding:0 }` in styles.css, `.shot.dark` in the broadsheet build). Only that one card carries the flag; every other card keeps the
white plate it was designed on. Checked at 390 px: the photograph now fills the frame edge to edge as a black plate, no grey band.

Note for the next person: the branch page renders through `gallery()` and the card through `bsCard()`, which is why the first attempt at the class did nothing - the class
was added to the card path only, and the screenshot was of the branch page.

### Watches, branch five: the Android watch carded (30 Dec)

**Samsung Galaxy Watch8 Classic, 46 mm, Rs 46,999 on Samsung's own India buy page (MRP Rs 54,999, in stock).** Samsung's release for the Watch8 series prints a
1.34-inch 438x438 Super AMOLED always-on display under Sapphire Crystal, 5ATM + IP68, MIL-STD 810H, a 445 mAh typical battery, and the sensor list - BioActive
(optical bio-signal, electrical heart signal, bioelectrical impedance analysis), temperature, accelerometer, barometer, gyro, geomagnetic, light and a 3D Hall sensor,
which is what reads the bezel. Compatibility is printed as Android 12.0 or higher with more than 1.5 GB of memory.

Why the Classic and not the cheaper 40 mm at Rs 32,999: the rotating bezel. It is the one control on a smartwatch that works with a wet or gloved thumb, and no other
current Android watch has one. Why not the Watch Ultra (2025), the higher model: Samsung's own buy page shows "Get stock alert" and prints no price - it cannot be
bought, so it cannot be picked, and it is named in the card rather than dropped.

**Gate rewritten, and why.** The branch gate asked for "battery life in days". Samsung prints capacity in mAh and no runtime hours anywhere I could read - its feature
pages are video-heavy and the spec table gives mAh only. Rather than fill the gap with a shop's claim, the gate now asks for "the battery figure the maker prints", and
the card states the absence: 445 mAh, no hours printed. An absent figure is a fact about the maker's marketing, not about the product.

Cloud browser: one lease on samsung.com (config-b), the buy page read for the price because the feature page renders its price from a template. Reported and released.

The battery clause, on the face (30 Dec, parent's instruction): the card now says "its 445 mAh is capacity, not runtime" in the reason line itself, not only in the proof, because
the Android card and the Apple card sit in the same category and a reader will compare 445 mAh with 50 hours unless told not to. The proof says it in full: capacity, not runtime,
not comparable with the hours quoted for other watches.

### Wall clocks opened, and the closed branches finally say why (30 Dec)

**Wall clocks** is a new category under lighting and decor, two branches, both closed, and that is the finding rather than a failure to fill them.

Seiko's own India store sells ten wall clocks. Every one whose listing names a quiet sweep movement has a plastic case - QXA791A, QXA812K and QXA815K all read "Plastic case"
with "Quiet sweep second hand" in Seiko's clocks catalogue - and the only wooden model on the store, QXA800B at Rs 15,500, is a 49.6 cm wooden case with 3D numerals and
no quiet sweep named at all. The wooden quiet-sweep models do exist in Seiko's catalogue: QXA432BN in oak at 30 cm with MRP Rs 9,200, and QXA389BN in alder at 38 x 31.2 cm
with a glass dial at MRP Rs 7,800. Neither is on the India store, and the one Indian retailer naming QXA389BN shows it out of stock at Rs 6,200. The metal-case branch has
not been read at all. A card here would need a wooden or metal case with a named quiet sweep movement and a price on a page that names the model; nothing sold in India
has all three yet.

**The rendering fix this exposed.** The `empty` note has been written for every closed branch since the standard changed, and the site never showed it: a closed branch
rendered its heading and the words "Not checked yet" and nothing else, so a branch closed on a real finding looked exactly like one nobody had opened. 144 branches are
closed. The category page now prints the branch's own heading and the note under it - see the fridges side-by-side note, the cribs note and the clocks note, all of which
were invisible until now. Checked at 390 px on the clocks page: heading, gate, note, nothing clipped; overflow 510 routes 0 clipped.

### A closed branch now says which of three things it is (30 Dec, parent's instruction)

The clocks page carried a contradiction: "Not checked yet" sat directly above a note beginning "Checked at the makers on 30 Dec 2026". The header is what a reader sees first, so
it was the header that was wrong. Every closed branch now carries a state - **unread**, **read and empty**, or **read and still being worked** - and the category page prints it:
"Not checked yet", "Checked 30 Dec 2026 · No wooden quiet-sweep clock sold in India", or "Checked · still being worked".

The sweep of the 144 closed branches: **104 read and empty**, **26 read and still being worked**, **14 unread**. The read-and-empty ones are the most informative thing on the site -
they name what was looked at and what was missing - and until today none of that was visible.

Ten of the read branches carry a date in their note and print it. The other 120 do not: the notes were written in the 29 Dec triage pass and no per-branch date was recorded, so
the header prints "Checked · ..." without inventing one. The rule from here: whenever a branch is closed, set `state` and `stateDate` in the same edit.

### Category and group headers now derive from their branches (30 Dec, parent's instruction)

The Wall clocks header said "Not checked yet" over a branch that had been checked and closed - the same defect as the branch header, one level up. A category or group no
longer carries its own flag; it is computed from its branches: **Not checked yet** when none are read, **Checked <date> · N of M branches read** when some are,
**Checked <date> · nothing to card** when every branch is read and empty, **Checked <date> · still being worked** when every branch is read and waiting. The date is the
newest stateDate among its branches. The group page's category rows say the same thing in short: "2 of 3" when there are picks, "1 of 3 read" when there are none but
branches were read, "0 of 3" only when nothing has been opened.

### Perfumes: the full-bottle branch is carded (30 Dec)

**Bombay Perfumery Calicut, 100 ml eau de parfum, Rs 4,000 on the house's own store.** Top elemi, bergamot, cardamom; heart nutmeg, black pepper, cedarwood; base vetiver,
patchouli, oakmoss, musk; family spicy and woody. The page names the manufacturer (Accra Pac India, Vapi) and the company that markets it (Bombay Fragrance Products,
Wadala, Mumbai), so the bottle is made and sold here by the house itself - the channel test the branch gate asks for is met without a retailer's word. The perfumer is
named by the house in its own interview with Jacques Chabert, which says he worked on Les Cayes, Seven Islands and Calicut after a career at Chanel, Naarden Quest (now
Givaudan) and Firmenich, and founded his own house near Grasse in 1992.

That is the reason this bottle is on the shelf: a named perfumer with a traceable body of work, a printed pyramid, and a direct channel. What no page can establish is how
it smells on a person, so the card claims the composition and its authorship and does not claim a scent. The previous note in this branch said two routes were open and
untried - houses with their own India store, and Indian houses selling direct. This is the first, and it worked.

### Perfumes: Amouage carded, Calicut moved to its own branch, and a price that is not a shop price now says so (30 Dec)

**Bottles from the houses: Amouage Reflection Man, 100 ml, $395 on amouage.com.** The house prints 25% oil concentration and eight weeks of ageing - five maceration, three
maturation - with the pyramid and the nose, Lucas Sieuzac, third generation and a pupil of Jean-Claude Ellena. That is the strongest craft evidence in the aisle and it is printed
by the maker. Amouage's own country selector lists India (checked in the store's own selector, 30 Dec), so the house ships here from Oman: $25 Rest of World shipping and duty
at the border.

**Indian houses: Bombay Perfumery Calicut, Rs 4,000.** Kept, not dropped, in its own branch - a named Grasse perfumer, a printed pyramid, a direct Indian channel. The two
branches answer different questions: the best bottle the field offers, and the best bottle an Indian house sells direct at a tenth of the money.

Why Amouage over Creed Aventus, which was the parent's first instruction: Creed has the better channel - its own boutique at The Chanakya, Delhi, the only brand-owned shop in
the field - but it prints no concentration and no ageing, and Aventus is the famous bottle. Fame is not a reason. Creed is named in the Amouage card's proof with its price
(Rs 38,500 at Lavendore against an MRP of Rs 42,550) and the reason it lost, rather than being dropped.

**The price-note field.** The rupee figure on the Amouage card is a conversion, not a shop price, and a reader would have taken Rs 36,989 beside "Buy at Amouage" as the price.
A pick can now carry `priceNote`, printed under the price line: "Converted from $395 at Rs 93.6424 to the dollar, the RBI reference rate from 29 Dec 2026. Shipping from Oman is
$25 and duty is at the border." Use it for any converted figure and for a stockist price where the house sells the same bottle in its own shop.

### Periods opened as a problem-first category, one branch carded (30 Dec)

**Periods**, under health and wellness, four branches built from the problems rather than the products: the cup, cramps and heat, overnight protection, period underwear.
The category gate: a product whose mechanism is ordinary and checkable - material, capacity, temperature, absorbency - with the figure printed by the maker and no unverified
badge standing in for it.

**The cup is carded: Sirona reusable menstrual cup, Rs 345.51, all three sizes in stock.** The maker prints 100% medical-grade silicone, up to 8 hours of wear, a 10-year life,
and - on its own size chart - the capacity per size: Small about 15 ml, Medium about 25 ml, Large about 30 ml. Capacity is the fact that decides whether a cup works on a heavy
day, and this is the one cup in the field that prints it per size on the maker's page. Boondh was the other candidate at Rs 500 and every colour was out of stock the same day.

What is deliberately not used: the marketplace listing carries "US FDA Registered" and "Gynaecologist & Clinically-Approved" badges. No register entry was checked for either, so
neither is claimed - the card rests on material grade and capacity, which a buyer can compare. The card also says this is product information and not medical advice, and that
a doctor is the person to ask about fit or pain.

The other three branches are closed as unread, each with the figure that would open it. The cramps branch names the Rs 1,299 belt claiming FDA, ISO and gynaecologist approval
with nothing behind any of the three as the example of what this category exists to keep off the shelf.

### Bags: the leather-grade read, and one card that went out of stock (30 Dec)

**The four brands checked, on their own pages, for what each actually prints about leather grade.** The finding is that none of them prints a grade word for the bags on
this shelf, so no card was claiming something the maker had not said. "Grade not named" is now a checked statement rather than an assumption.

- **Coach prints no grade anywhere, and that is itself the finding.** Its own leather guide (coach.com, published October 2026) walks through Glovetanned, Glovetanned Pebble,
  Smooth Calf, Soft Grain, Crossgrain, Pebble, Signature Pebble, Nappa, Natural Grain, Sport Calf - and the words "full grain" do not appear once on the whole page. A buyer
  will assume a Rs 34,500 bag is full grain unless told otherwise, so the cards now say what the house does name and do not imply the rest. The one real fact the guide does
  print: **Natural Grain Leather is semi-vegetable tanned**, a process the guide says accentuates shade and colour variation. That line went onto the Radio Camera Bag and the
  Brooklyn shoulder bag cards, with the guide as the source.
- **Hidesign does use "full-grain" - for a different family.** Its leathers page lists East India (vegetable tanned), Luxury Exotic, Rugged Full-grain and Fashion. The Moon 04 is
  East India vegetable-tanned leather and the Marina is natural grain Soweto; neither is the Rugged family, and neither page prints a grade. Both cards stand as written.
- **Da Milano prints "Material: Saffiano Leather"** and nothing about the hide under it. Saffiano is a finish, so the card's "a textured finish, grade not named" is exact.
- **Longchamp prints "Material: Cowhide leather"**, Rs 71,000, marked Available, 25 cm at the base x 23 cm high x 16 cm deep, metallic hardware "dark silver color" with no metal
  named. Card stands.

**The Coach Charter crossbody bag 19 came off the shelf.** Read in a browser on 30 Dec 2026, coach.in shows SOLD OUT where the add-to-bag control sits, MRP Rs 34,500, Black its
only colour. It was right on the facts and it is kept as a candidate, not deleted from the record: the branch now leads with the **Coach Radio Camera Bag, Rs 26,999**, which
was live add-to-bag the same morning, and the Charter returns to the sweep if stock does. This is the Cetaphil and Granix pattern - the pick was sound, the product went away,
the branch moves and the reason is printed.

### The audit against the bar, and the first replacements (30 Dec)

**Every card graded, not just the new ones.** 332 cards against the standard as stated - the best product of its kind, the reason a property of the product and not of its marketing, nothing in for being cheap, popular or the easiest to document. Result: 104 pass, 215 weak, 13 fail. 146 empty branches: 112 judgement (the field was read and nothing cleared), 17 where the maker does not print the facts the branch needs, 17 not yet researched. The full grading is in the handover file of the same date.

**The biggest pattern was not the fails.** It was 38 furniture cards - sofas, beds, wardrobes, dining, desks, chairs, tables, storage - whose reason is a spec recital ("engineered wood, 120 x 60 x 93 cm printed, 36 months warranty"). That is documentation standing in for merit, and none of those cards would survive someone who knows furniture asking why this sofa.

**Price is no longer a criterion.** Where a reason would collapse if the product cost three times as much, the card is wrong. Six cards rested on price or value in the reason itself: Osmo Action 4, KENT Ace Plus, Volini gel, Kamiliant cabin case, LuvLap stroller, AGARO toothbrush.

**The first batch, done.** Whiskas is off cat food and replaced by **Farmina N&D Prime adult, chicken and pomegranate, 1.5 kg at Rs 2,232** - chosen because the maker prints 98% of protein animal origin, no cereals or grains, and an ingredient list that opens with boneless chicken 30% and dehydrated chicken protein 28%, which is the difference between a food and a bag with a fish smell. PawStore, which names the SKU, had it in stock.
Nine cards came off as fillers or popularity, with the branch reason written where the branch emptied: LuvLap Sunshine ("the cheap one"), Galaxy Tab A9+ (budget tablet, and the next one up has no single price to quote - Rs 54,999 on Samsung and Croma against a Rs 42,999 launch line), Mokobara Coupe (the card itself admitted no fabric weight, zipper maker or warranty), Farmley almonds ("here because the two are close"), Farmley berry mix ("the one thing a child will eat"), Colgate MaxFresh ("the one most people already know"), Dr Trust 201 oximeter ("the largest sample in the aisle"), CRESCENT ice bag ("owners behind it"), AGARO Cosmic brush ("fine as a first electric brush").

**Cameras rebuilt at the top.** The Canon EOS R50 kit, an entry-level body chosen for eye autofocus at Rs 67,990, is off. The mirrorless card is now the **Sony Alpha 7R VI**, ILCE-7RM6, MRP **Rs 4,70,990 including all taxes on Sony India's own specifications page**: 66.8 MP effective on a 35.9 x 24.0 mm fully stacked Exmor RS sensor, 8K 29.97p in 10-bit 4:2:2 up to 520 Mbps, five-axis stabilisation rated 8.5 stops centre and 7.0 periphery to CIPA 2024, a 9.44 million dot Quad-A viewfinder at 0.90x, two slots each taking SD UHS-II or CFexpress Type A, 713 g with battery and card. Sony prints MRP on its own page rather than a cart price, so the card says the price is the house MRP, sold through Sony centres and authorised dealers, not a shop's discount.
The camera gate and blurb were rewritten: the category is no longer organised by price ladder but by what the body is for. The DSLR and Lenses notes were rewritten on merit - both had argued from ratings and counts.

### Second batch: the action camera rebuilt, two more price cards off (30 Dec)

**Action camera: the DJI Osmo Action 5 Pro replaces the Osmo Action 4.** The old card's reason was "where cheaper action cameras fall apart", which is the price frame. The new card rests on the sensor and the battery, both printed by DJI: a 1/1.3-inch CMOS behind a 155 degree f/2.8 lens, which is the largest sensor on any action camera sold here, 4K at up to 120 fps in 4:3 and 1080p to 240 fps, 40 MP stills, RockSteady 3.0 and HorizonSteady, 64 GB built in with 47 GB usable, 146 g, 20 m waterproof without a case and 60 m with one, and 240 minutes of recording at 1080p24 with stabilisation on. GoPro's HERO13 Black, the other serious camera here, uses a smaller 1/1.9-inch sensor and loses the light this one keeps.
The Indian price is Rs 35,990 from the DJI India Shop, the authorised India store - DJI prints no Indian price on its own site, and the card says whose number it is.

**Two more price-based cards off.** Volini's gel was the card that existed to say it was the weaker one in the family ("diclofenac 1.16% against the 2% gel, at Rs 297 a gram"), so it is gone and Voltaren carries the branch on the drug's strength. Kamiliant's cabin case was a sub-brand picked for "legal cabin size", which is a price argument; the cabin branch keeps uppercase, American Tourister's Hemis and Mokobara.

### Third batch: the last two fails (30 Dec)

**Extension board: Belkin Economy Series 8-socket replaces the Havells four-way.** The Havells card's reason was "the one most people own", which is popularity, and its protection was a named part (a metal oxide varistor) with no measure behind it. The Belkin prints what the part does: 700 joules, 13,000 A maximum spike current, a response under one nanosecond, eight sockets on a 2 m cable, a five-year warranty and connected equipment cover to Rs 20,000. Nothing else in the aisle prints a joule rating at all. Rs 1,898 at the retailer that names the model; Belkin prints no Indian price on its own site, so the card says the price is the retailer's.

**Everyday blended honey: closed rather than filled.** The Saffola card rested on a 2020 adulteration test, which is a story about the market, not a fact about the jar. A blended honey cannot be the best of anything with the raw and single-origin branches two doors away, so the branch is empty with the line written: what would open it is a blended honey that prints its own NMR results and its nectar source at a kilo price.

### Watches: one card, the Rolex Submariner Date (30 Dec)

The owner never answered one-best-or-one-per-use across three asks, so the stricter reading applies: one card, the best watch, judged on merit. The Presage (best dress watch at its price) and the Prospex (best diver at its price) came off, because "best at its price" is the frame that has gone. The Grand Seiko quartz card stays - it is a different movement class and a grab-and-go watch, not a second-best mechanical - and the two smartwatch cards are untouched, since an Apple Watch is not in this comparison.

**The card: Rolex Submariner Date 126610LN, Rs 11,04,000.** The number is printed by Rolex on its own India page and Ethos, an authorised retailer, prints the same figure as MRP inclusive of GST, so it is a house price and not a shop's discount. The facts are Rolex's: 41 mm Oyster case and bracelet in Oystersteel, unidirectional 60-minute bezel with a black Cerachrom insert and platinum-coated numerals, 300 m through a Triplock crown, calibre 3235 with the Chronergy escapement, about 70 hours of reserve, the Superlative Chronometer rate of -2 to +2 seconds a day after casing, five-year guarantee.

**Why not the finer watches.** The Lange 1 (L121.1, 368 parts, 72 hours, pink gold), the Patek 5811/1G (calibre 26-330 S C, 35 to 45 hours, white gold) and the Reverso Tribute (calibre 822, 42 hours) are all better watches by hand-finishing and by movement. None of them publishes an Indian price: JLC prints "price available upon request", Lange prints a US dollar figure and nothing for India, Patek publishes no price at all. A card cannot carry a number nobody can check, so those three are named in the Submariner's "where it wins and loses" paragraph rather than carded. The dress branch is empty with that reasoning written on it.

### Furniture, half one: the 38 spec-recital cards off (30 Dec)

Every card in the eight furniture categories was chosen for printing its dimensions, board and warranty - the documentation every maker prints - rather than for being a piece a person who knows furniture would name. All 38 came off and the 33 branches that held them are empty with a written reason.

The reason on each branch follows the shape settled on the watches: what was there, what a better piece would have to print (joinery and moisture content for wood, runner and hinge makes for wardrobes, the mechanism for recliners and sofa beds, stone thickness for stone, the mechanism and mesh wear for chairs), and what opens the branch - a sweep of the field for a piece that prints those facts at a price sold here. That sweep has not been done: the branch is empty because the card failed the bar, not because the market was read and found wanting, and the note says so.

By category: sofas 5 branches (6 cards), beds and bed frames 4 (4), wardrobes 3 (4), dining tables and chairs 4 (5), study and office desks 3 (3), office chairs 4 (6), coffee and side tables 4 (5), storage and shelving 4 (5). No replacements in this half - a replacement has to come from a field read, not from re-ranking the same cards.

### The dormant notes the furniture sweep replaced, kept for the record (30 Dec)
Seventeen branches carried an older note written when the branch was empty; a card later arrived and the note stopped rendering. The sweep wrote a new note over each. The old text is kept here because one of them contains facts worth using - the recliner note names a SleepyCat Seika at Rs 21,999 with 540 GSM leatherette, a 50,000 rub count, a branded R1 mechanism and a 12-month warranty, which is the first furniture candidate in this block that prints the mechanism.

**sofas / leather** - Leatherette three-seaters sell in small numbers: the best is 4.2 from 225 ratings at Rs 9,836, and everything behind it is 3.7 from about 106.

**sofas / sofa-cum-bed** - Nothing here has earned a place yet. The one fold-out that comes closest is a 6x3 single jute-fabric sofa bed at 4.3 from 2,550 ratings (Rs 6,549); the rest of the branch is unbranded foam fold-outs with counts in the low hundreds.

**sofas / recliner** - Four SleepyCat recliners were read on 29 Dec 2026 and they clear the bar on the facts: Seika at Rs 21,999 with 540 GSM leatherette, a 50,000 rub count, a branded R1 mechanism and a 12-month warranty; Kairo at Rs 19,999 with 500 GSM, an OKIN mechanism and 40 x 31 x 37 inches printed; Noa at Rs 17,999 with 250 GSM suede; Enso at Rs 32,999 motorised but with no weight, size or warranty printed. Every photograph published for all four, in the maker's gallery and on Flipkart, has advertising copy printed across the chair. The facts wait here until a clean frame exists.

**sofas / modular** - Modular and L-shaped sofas are 3.9 from 3,226 ratings (Rs 14,207) and 4.0 from 1,368 at Rs 24,623; the rest sit at 3.5 with a few hundred.

**beds-and-bed-frames / beds-and-bed-frames-metal** - The metal beds that sell in volume are folding guest beds at 4.2 from 1,842 ratings (Rs 11,999); the iron beds behind them are 4.0 from 731.

**wardrobes / sliding** - Sliding wardrobes come back in ones and twos: the best is 4.5 from 28 ratings at Rs 36,390, the next 3.2 from 13.

**wardrobes / steel-almirah** - The almirah results are dominated by an engineered wood wardrobe at 3.7 from 16,335 ratings, and no steel almirah in them is rated well enough to recommend.

**dining-tables-and-chairs / glass-top** - Glass-top dining sets are 4.1 from 8,104 ratings (Rs 19,999) and 4.2 from 795 at Rs 29,007.

**dining-tables-and-chairs / extendable** - Nothing here has earned a place yet as a dining table. The listing that comes closest is a multipurpose adjustable-height table on wheels at 4.3 from 8,254 ratings (Rs 1,764), which is not a dining table; every extendable dining set is 4.1 or below.

**dining-tables-and-chairs / dining-tables-and-chairs-chairs** - Nothing here has earned a place yet. The one listing that comes closest is a stackable plastic chair set at 4.3 from 1,371 ratings (Rs 9,390); the wooden dining chairs behind it carry 471.

**study-and-office-desks / height-adjustable** - Nothing here has earned a place yet as a standing desk. What sells is a multipurpose adjustable table at 4.1 from 24,711 ratings; the 4.3 from 8,254 is a wheeled utility table, not a desk you stand at.

**office-chairs / executive** - Executive chairs top out at 4.1 from 5,828 ratings (Green Soul Vienna, Rs 8,490) and 4.1 from 3,663 (a leatherette executive chair at Rs 7,398).

**office-chairs / office-chairs-gaming** - A gaming chair is chosen for how it looks, and this shelf is not the place to do that. The case for one here used to rest on the Green Soul Monster Ultimate at Rs 19,990, three long-term owners behind its foam - and even that card ended by sending anyone sitting eight hours a day to the mesh chair in the branch next door, which does the same job for Rs 11,011. A desk chair should be bought on posture, not styling. Nothing here has earned a place.

**office-chairs / stools** - Nothing here has earned a place yet as a bar stool. The one that comes closest is a dual-step ladder stool at 4.3 from 1,805 ratings (Rs 746), which is a kitchen step, not a bar stool; the stools behind it are 4.0 from 1,980.

**coffee-and-side-tables / marble-and-stone** - Marble-look coffee tables are 4.1 from 3,016 ratings (Rs 2,183), 4.2 from 1,183 (Rs 869) and 4.3 from 401 (Rs 882).

**coffee-and-side-tables / coffee-and-side-tables-metal** - The metal coffee tables that sell in volume sit at 4.2 or under, and the ones that do better carry a few hundred ratings.

**coffee-and-side-tables / nest-of-tables** - Nesting table sets are 4.2 from 777 ratings and 4.2 from 473.

### Rule for every sweep from here: archive a branch note before replacing it

A sweep that writes a new branch note must first copy the old one out, even when the branch is dormant behind a card. Seventeen dormant notes were replaced on 30 Dec; all are preserved in this file, and one of them - the SleepyCat Seika recliner with its R1 mechanism, 50,000 rub count and 12-month warranty - turned out to be the only furniture candidate in the block that printed the part that fails. That was found by reading, not by process, and reading does not scale. Archive first, then write.

### Furniture, half two, first card: the SleepyCat Seika recliner (30 Dec)

**SleepyCat Seika manual recliner, Rs 20,899, all four colours in stock on the maker's own store.** Verified fresh rather than taken from the old note: branded manual R1 mechanism, 540 GSM leatherette with a 50,000 rub count, 32D edge-support foam over 75 mm pocket springs with 25 mm each of 32D hard and soft foam, a ply and solid wood frame rated to 125 kg, 40.2 x 38.9 x 29.9 inches, 12-month warranty covering structure and mechanism.
Stressless is the better recliner and sells in India through dealers (Simply Sofas in Bangalore, Kochi, Chennai and Coimbatore) with no published Indian price, so it is named on the card rather than carded - the same shape as the watches.

### Furniture, half two, second card: the IKEA HYLTARP (30 Dec)

**IKEA HYLTARP three-seat sofa, Rs 57,990, read on IKEA India.** It prints what no Indian sofa card did: the frame's composition (solid wood, particleboard, plywood, fibreboard, LVL), the seat foam at 35 kg/cu.m. cold foam over 30 kg/cu.m., back cushions of recycled hollow fibre, a removable cover that machine washes at 40 C, and a ten-year warranty. Natuzzi and the hardwood-frame makers who build with hand-tied springs are the better sofas and sell here on request, so they are named on the card rather than carded.

### Packs: a new category, one card, and the load number (30 Dec)

The owner added scope: trekking and travel gear, packing bags, headphones and earbuds, car air fresheners, washing kit and toolkit, and perfumes - same bar, price not a criterion.

**Packs is opened with one card: the Deuter Futura Air Trek 50+10, Rs 20,999 at deuter.in.** The maker's own page prints what this category has to print - a recommended load of 8 to 15 kg, a back length of 42 to 62 cm for a body height of 170 to 205 cm, 2,050 g, 50 litres plus a 10-litre lid, a round profile frame in permanently elastic spring steel, VariSlide adjustment, VariFlex and pull-forward hip fins. deuter.in, the brand's India store, showed it out of stock on 30 Dec 2026, and the card says so rather than hiding it: stock moves in weeks, and a named model at a checkable price is what a reader needs. The button reads "Deuter India price and stock" rather than "Buy", because there is nothing to buy today.
The litre count is the number packs are sold on and the least useful one: a pack built for 8 to 15 kg is a different object from one built for 25, whatever the litres say. The gate and blurb are written to that.
Daypack and travel pack are open and empty, each with what it needs - the same three facts at a price a named Indian seller shows.

### Two rules added 30 Dec: lab evidence, and settled captures

**Lab results carry their date and their lab.** A measured figure on a card is a fact about a batch on a day, not about the tub on the shelf now, so the card names the lab and the test date beside the number. A result more than about a year old is said to be old on the card, and a result that names a variant the maker has since changed is not used as if it were current.

**"Tested and found wanting" is not "not tested".** A lab that measured a product and found it short is a finding, and the empty branch states it. A category nobody has measured is a different empty, and the branch says nobody has measured it. The two must never read the same on the page.

**Captures: use docs/notes/shot.sh.** The page fades in over 0.3s with fill-mode both, and headless Chrome screenshots on load, so a capture can record the page at forty per cent opacity - which cost a false styling bug report on 30 Dec. The script retries until a dark pixel appears in the content area (y 140-330, not the masthead, which does not fade) and only then keeps the frame.

### Evidence class named on every card (30 Dec, for the traditional and wellness group)

Every card states its evidence class in words, and the three never read the same:
- **Accredited lab** - the lab's name and the test date beside the figure.
- **Third-party label read** - who read it and when. CleanPlate's own pages say "label read on 21 October 2026"; it scores nutrition, ingredients and load, and it is not a lab test.
- **Maker's own printed spec** - the maker's page as the source.

A card that says "lab-tested" when it means somebody read the label is the bluff this shelf cannot afford.

**Batter is not judged on protein.** The deciding facts are the dal-to-rice ratio and the fermentation, whether the pack is a fresh batter with days of shelf life or a heat-treated pouch that keeps for months, and whether a preservative or acidulant is declared. A batter with added plant protein and a long shelf life is a formulated product, not a better dosa. If the market turns out to be almost all pouches, that is the branch's finding and it belongs in the group line.

## Archived branch note: dosa-batter / fresh-batter, before carding, 30 Dec 2026

Kept because a branch note is archived before it is overwritten, even when a card takes its place. The text below was the branch's empty state until the Rishta card went on.

> Read on 30 Dec 2026 through CleanPlate, which reads labels and scores them rather than testing in a lab, and through iD's own page. iD Fresh Protein-Rich Idli Dosa Batter scores C B 1: 15.2 g protein per 100 g, a short additive-free list, no added sugar. Rishta Fresh & Tasty scores E A 1: 4 g protein, five ingredients, no additives. iD's own page says no added preservatives and names urad dal and rice rava. What is missing before a card: the pack size and a price at a named seller, the shelf life and storage condition, and whether the protein is added plant protein rather than dal - the iD name says it is. A batter with added protein and a long shelf life is a formulated product, not a better dosa, and the card will say so in those words.

## Archived branch note: copper-and-brass-ware / copper-bottle, before carding, 30 Dec 2026

Archived before the card went on, per the branch-note rule.

> Not read yet. What would card this is a maker who prints the copper's purity, the wall thickness or weight, and whether it is seamless or welded.

## Replacement: pain-relief / supports, Tynor A05 out, Bauerfeind LumboTrain in, 30 Dec 2026

**Which check the old card failed.** Its reason was value, not quality: it argued that the belt holds the back still and does it for Rs 1,057, and the branch gate it was written against - "sized by measurement rather than small-medium-large" - is met by five waist sizes just as it is by seven. The belt is a generic elastic panel with splints; it prints no indications and no mechanism, and the reason line would have read the same at three times the price, which is the test that shows a price-led pick. Main called it directly: a generic brace against clinician-grade supports, replace if better exists.

**What the sources say now.** Bauerfeind LumboTrain, Rs 14,800 in every size at Maxwell India (the Indian distributor's own store), read 30 Dec 2026: seven bands by abdominal circumference from 70-80 cm to 130-145 cm, indications printed by the maker (acute and chronic lumbar pain, degenerative conditions including osteochondrosis and spondylolysis without displacement, conservative and post-op disc prolapse, post-discectomy), a knitted compression bandage with a viscoelastic pad, and a stated mechanism - pain relief during movement and proprioception that reactivates the muscles. Sizes 1-3 in stock, 4-7 out of stock. The same size 3 is Rs 36,835 to Rs 44,391 on Amazon.in, an import price. Branch gate rewritten from five letters to centimetres plus printed indications.

**Old card, for the record:** Tynor Lumbo Sacral Belt A05, Rs 1,057 on Flipkart, 4.2 from 7,961, elastic panel with flexible splints, double-pull closure, S to XXL. It is still the cheap belt to buy, and the new card says so in its comparison rather than leaving a reader to guess.

## Pulled: dosa-batter / fresh-batter, Rishta card, 30 Dec 2026

**Which check failed.** The rating floor (main's rule, 30 Dec 2026): a product with a rating aggregate must clear 4.0 with at least a thousand ratings, or its whole lifetime count where that is smaller. BigBasket's own page for this pouch shows 3.8 from 3,916 ratings and 279 reviews. Harsh found it himself. The card had been built on the label - stone ground, no soda, no preservatives, eleven days - and the rating was never looked at, which is the miss.

**Card as it stood:** Rishta Fresh & Tasty Specialty Idli Dosa Batter, 1 kg, Rs 74.1 on bigbasket.com; why: "Named unpolished dal, a stone grind and eleven printed days. No extender, no preservative."

**What would open the branch:** a packaged batter that clears 4.0 on real volume and still prints stone-ground, no preservative and a keeping time in days - or the honest conclusion that no pouch beats a fresh batter from a local shop, which is where the full survey may land.

## Pulled: tools-and-hardware.json / safety-gear, Karam PN 581(T) Safety Helmet, 30 Dec 2026

**Which check failed.** Karam PN 581(T) safety helmet shows 3.7 from 784 ratings on the listing that carries it - under the 4.0 floor with real volume.

Card as it stood: PN 581(T) Safety Helmet, Rs 511 at Karam Online; why: "Certified for a site, not a road: IS 2925 and EN 397, with a ratchet that holds."

## Pulled: tools-and-hardware.json / safety-gear, Karam Frontier FT161 Chemical Splash Goggles, 30 Dec 2026

**Which check failed.** Karam PN 581(T) safety helmet shows 3.7 from 784 ratings on the listing that carries it - under the 4.0 floor with real volume.

Card as it stood: Frontier FT161 Chemical Splash Goggles, Rs 739 at Karam Online; why: "Sealed against a chemical splash, with an optical-grade lens that does not distort."

## Pulled: kitchen.json / storage-and-bottles, Borosil Colors Kube Blue Round Klip n Store set, 3 x 400 ml, 30 Dec 2026

**Which check failed.** The Borosil Klip n Store container shows 3.9 from 51 ratings on the listing that carries it - under the 4.0 floor, and on a count small enough that the low score is not noise either.

Card as it stood: Colors Kube Blue Round Klip n Store set, 3 x 400 ml, Rs 1136 at Borosil; why: "Takes microwave, fridge and dishwasher without clouding or holding a smell."

## The five field-versus-prose rating gaps, 30 Dec 2026

Checked each: four of the five are not errors at all, they are different platforms and one is a different variant.

- **SleepyCat SoftTouch pillow** - field 4.75 from 1,827 on SleepyCat's own store; the prose's 4.3 from 3,220 is Flipkart's listing for the same pillow, and that count is shared across its variants. Both true, different crowds.
- **SleepyCat Hybrid Latex** - field 4.77 from 3,076 buying direct; prose 4.2 from 6,181 on Flipkart. Same pattern.
- **Omron HEM-7124** - field 4.3 from 67,625 on Flipkart, the platform the link goes to; prose 4.9 from 323 on the maker's own site.
- **Re'equil sunscreen** - field 4.4 from 16,517 on the 50 g listing; the prose's 4.2 from 6,172 belongs to the 20 g variant, a mix-up the card had already recorded fixing.
- **Wakefit EcoLatex** - the one real error: field 4.3 and note 4.4, same count of 8,173. A typo either way. The card now shows 4.3 in both places, the lower of the two, pending a browser read of the Flipkart page since Flipkart's text fetch returns no rating.

**What this says about the field rather than the cards.** The gaps do not share a platform. They split cleanly into "maker's own store against Flipkart", where the direct figure is higher because the crowd is smaller and self-selected, and "two variants of one product". So the rule that follows is not about a bad platform, it is about labelling: where a card's rating comes from the maker's own store, the card must say so on the face, because a direct-store 4.77 next to a marketplace 4.2 reads as agreement when it is the opposite. All three direct-store cards now carry that in the rating line.

## Pulled: bedroom-and-bedding / pillows-latex, Organic Sleep pincore pillow, 30 Dec 2026

**Which check failed.** The rating floor. The Flipkart listing for this pillow shows 3.9 from 26 ratings, read live in the browser - under 4.0, and 26 is the whole lifetime count on that listing, so the low score is not noise diluted by volume, it is the crowd's answer.

Card as it stood: 100% natural latex pincore pillow, 27 x 15 x 5 in, with cotton cover, Rs 2449 at Organic Sleep; why: "Latex springs back to the same height every night instead of flattening."

## Carded: electronics / audio, four cards, 30 Dec 2026

**Sony WF-1000XM5 (earbuds), Rs 14,240, 4.2 from 831 on Flipkart.** The branch lead. Every deciding figure is Sony's own page read the same day; the noise-cancelling figure is SoundGuys' measurement at 8.7/10, named on the card as a measurement and set against the Samsung's 7.6. The buyer score is under the Samsung's 4.5 and the card says so in the open, with the reason the measurement governs: cancelling is what earbuds at this price are bought for. 831 is under the comfortable thousand, so the count sits on the face.

**Samsung Galaxy Buds3 Pro, Rs 16,899, 4.5 from 1,379.** Carded as the branch's second card rather than its lead, for the reason above. Two facts a buyer needs are on the card: SoundGuys measures its ANC below the Sony's, and early production units had a quality-control problem serious enough that Samsung suspended deliveries while it reviewed them.

**Nothing Ear (a), Rs 5,999, 4.1 from 5,396.** The value end, carded with its fault in the open: battery failure inside a year repeats across the written reviews, three separate owners in the text read. Quoted as owner reports, not asserted as a failure rate, because no test measured it.

**Sony WH-1000XM5 (headphones), Rs 23,499, 4.5 from 991.** The only headphone in the branch with a live buyer record that clears the floor; 991 is just under the comfortable thousand, so the count stays on the face. Sony prints a 4 Hz-40 kHz response, which most makers in this market do not, and the card treats that as the fact worth having.

**Gates written after three reads.** Maker specification page, marketplace listing read live in the browser, and SoundGuys' measurement page - in that order, for each product. No card rests on a retailer's copy of a specification.

**What stays absent.** Bose is not carded: its India listings carry no marketplace aggregate on the listings read, and the branch note already says what would open it. Samsung HW-Q600A stays absent in soundbars for the same reason.

## Carded: electronics / audio, three more, 30 Dec 2026

**JBL Flip 6 (speakers), Rs 7,999, 4.5 from 7,726.** The branch lead. JBL prints a response (63 Hz-20 kHz), a 20 W RMS figure and IP67, and its one-star share is 5.4 per cent, the lowest of any audio product read. Price and rating read live on the Flipkart listing; the figure differs from the research file's capture the same day (Rs 8,549), and the live listing read is the one on the card.

**Marshall Emberton II (speakers), Rs 14,999, 4.6 from 1,613.** Carded second despite the higher score: its 30-hour battery is a claim SoundGuys' own test measured short, and connection trouble repeats in its reviews. The card says both.

**Sony HT-S2000 (soundbars), Rs 51,990, 4.4 from 639.** The first card in a branch that had none. Five-channel S-Master at 250 W, Atmos and DTS:X over eARC, subwoofer built in. 639 is the whole count on the listing, so the thin sample is on the face. Two price reads the same day differed by about Rs 2,600 (Rs 49,390 in the research file, Rs 51,990 on the live listing); the live listing read is the one on the card.

## Carded: two from the research index, 30 Dec 2026

**Borosil Klip N Store set of 3 (kitchen / glass-containers), Rs 599, 4.6 from 98.** Carded on a thin sample because nothing else in the branch has a buyer record at all; the 98 is on the face. Borosil prints expansion coefficient, strain and softening points and the chemical classes, which is the reason it is the pick rather than a set that says "borosilicate" and prints nothing.

**Havells DHMGCDPF032 32 A DP MCB (electricals / mcbs), Rs 567, 4.0 from 15.** Carded on the maker's catalogue, not on a crowd: 15 ratings is the whole population of people who review a breaker. The catalogue documents the standard (IS/IEC 60898-1), 10 kA breaking capacity and the B/C/D trip multiples; the individual row for this exact code was not isolated, only the family, and the card says that in the open.

## Carded: furniture / storage-and-shelving / bookcases, IKEA BILLY, 30 Dec 2026

**IKEA BILLY bookcase, 80 x 28 x 202 cm, Rs 8,990, no marketplace aggregate.** The first card in the furniture group, which stood at 0 of 29 branches. It is the first bookcase read where the maker prints the material (particleboard with paper foil and plastic edging, fibreboard back), all three dimensions and a per-shelf load (30 kg), plus the shelf count. IKEA is maker and retailer in India, so there is no marketplace listing and therefore no buyer aggregate; the card says that in the open rather than borrowing IKEA's own review stars, and it also says that IKEA's own reviews include boards cracking.

## Read but not carded: office chairs, three reads, 30 Dec 2026

**Featherlite Astro medium-back chair, Rs 9,459.** Maker page prints the numbers the branch wanted for geometry: seat height 435-535 mm, backrest height from seat 520 mm, overall height 950-1050 mm, seat depth 420 mm, arm-to-arm 430 mm. It does not print a gas-lift class and does not print a warranty term, so it fails the branch gate on two of four.

**Herman Miller Aeron, Indian specs page.** Seat height 366-490 mm across sizes, with full dimension tables per size, and a 12-year warranty the maker states elsewhere. No Indian price is published on the page, and a card cannot be priced, so it cannot be carded yet.

**The gate question this raises.** None of the three chairs read prints a gas-lift class. That is the same shape as the home-gym density gate: a gate whose one component nobody publishes. The branch stays empty for now and the choice is with main - move the gate onto a printed fact (seat height range, back height, mechanism type, warranty) or keep it and keep the branch empty.

## Office-chair gate, as approved by main on 30 Dec 2026

The long form, kept here because the branch line truncates at two lines:

"Seat height range and back height from the seat printed, the mechanism named by type (synchro, tilt lock, knee tilt), the load rating where the maker states one, and the warranty term where the maker states one. A chair that prints the range and the mechanism is cardable; a chair that prints neither is not, and the card says what the maker withholds."

Main's addition, applied to every chair card: where a chair prints no load rating and no warranty, the card names which of the two is missing, because a missing warranty is a two-year risk on the mechanism and a missing load rating is not knowing what the chair holds.

**First card under it: Featherlite Astro medium-back, Rs 9,459.** Prints the seat range (435-535 mm), back height (520 mm), the geometry and a single-lock synchro; prints no warranty term and no load rating, and the card names both gaps individually. Featherlite sells direct, so there is no marketplace aggregate and the card says that rather than borrowing a figure.

## Read but not carded: beds, three reads, 30 Dec 2026

**Wakefit Taurus hydraulic storage plywood bed (wakefit.co).** Prints 18mm MR plywood with a Colombian Walnut laminate, the outside size (78 x 60 inches), a 3-year manufacturer warranty and Rs 31,731. Prints no cavity dimension and no rated lift capacity, so the storage-beds gate fails on the two facts that decide whether the storage is usable.

**Wakefit Taurus queen box bed (Flipkart).** 4.5 from 12,288 ratings by verified buyers, Rs 13,609, a 1-year manufacturer warranty on the listing, dimensions 156.9 x 209.7 cm. The board is named only as "engineered wood", which is exactly what the engineered-wood gate asks for, so it does not pass either.

**Wakefit's own variant ladder (same page).** The plywood frame variants print 18mm MR plywood and a 3-year warranty at Rs 16,539 non-storage and Rs 17,850 for manual box storage. So the board is printed - for a different SKU than the one carrying the 12,288 ratings. That is the Karam lesson: a family match is not the card's crowd, so nothing was carded rather than borrowing the rated listing's score for a plywood bed.

**What would open both branches:** a listing that names the board on the rated SKU, or a confirmed match between the plywood SKU and a marketplace listing.

## Carded: furniture / wardrobes / hinged, IKEA PAX, 30 Dec 2026

**IKEA PAX wardrobe combination, 150 x 58 x 201 cm, Rs 26,750, no marketplace aggregate.** The board is named in full (particleboard with honeycomb-paper fibreboard, paper foil, laminate, melamine foil, plastic edging), all three dimensions are printed, and the warranty is ten years - the only wardrobe read that prints all three, so it opens the branch.

## Read but not carded: wardrobes, three reads, 30 Dec 2026

**Godrej Interio Slimline 2-door with locker (Flipkart).** 4.2 from 590 ratings by verified buyers, Rs 29,790, 1-year manufacturer warranty. Neither Flipkart's specification block nor interio.com's own product page prints a steel gauge or describes the lock, which are the two facts the steel-almirah gate asks for. That is the third time this week a gate has asked for a component fact that nobody publishes - the same shape as the gas-lift class - but the lock is describable in a way a gas-lift class is not, so the gate stays and the branch stays empty until a maker prints it.

**Godrej Interio Neolite 2-door steel almirah (Flipkart).** No ratings on the listing at all, so it fails the floor before the gate.

**Wakefit Twill 2-door wardrobe.** Engineered wood, three adjustable shelves and one fixed, 1-year warranty, Rs 9,900. "Engineered wood" is not a board grade, so the hinged gate fails on the first clause.

## Read but not carded: dining tables, two reads, 30 Dec 2026

**IKEA SKOGSTA dining table, 235 x 100 cm, Rs 42,990.** The best documentation in the branch on the wood: solid acacia with a clear acrylic lacquer, and all three dimensions printed. It prints no warranty term, and the solid-wood dining gate asks for one, so it does not pass. That is a maker choosing not to state a term rather than an impossible fact, so the gate stays.

**IKEA TONSTAD extendable table, 140/196 x 85 cm, Rs 39,990.** Extends from four to six seats and prints both sizes, which is the extension fact the branch wanted, but the frame is particleboard with acrylic paint and melamine foil, not wood, so the extendable gate fails on the frame.

**What would open both:** a solid-wood table from a maker who prints species, dimensions and a warranty together - the Indian sheesham sellers print a warranty and rarely a species with a moisture figure; IKEA does the reverse.

## Solid-wood dining gate moved, and SKOGSTA carded, 30 Dec 2026

Main moved this gate on 30 Dec for the same reason as the office chair: the species is the fact a buyer is paying for, and a warranty on a wooden table is a nice-to-have that Indian sellers print and IKEA does not.

Gate as it prints on the branch: "Species named and all three dimensions printed; warranty where the maker states one, named as absent when not."

**IKEA SKOGSTA dining table, 235 x 100 cm, Rs 42,990.** Solid acacia with a clear acrylic lacquer, dimensions printed, no warranty term printed - stated as absent on the card. No marketplace aggregate, because IKEA sells direct in India. The extendable gate was not moved: TONSTAD failing on a particleboard frame is correct, because the frame decides whether the table survives being pulled open.

## Carded: furniture / study-and-office-desks / computer-desks, IKEA IDÅSEN, 30 Dec 2026

**IKEA IDÅSEN desk, 120 x 70 cm, Rs 22,990, no marketplace aggregate.** Top is particle- and fibreboard with honeycomb paper filling and an ash veneer, frame is powder-coated steel, height adjusts 65-79 cm, printed maximum load 70 kg, 10-year warranty. The only desk read that prints the board, the load and a warranty term, so it opens the branch on documentation.

## Read but not carded: height-adjustable desks, two reads, 30 Dec 2026

**IKEA TROTTEN desk sit/stand, 160 x 80 cm, Rs 21,990.** Prints the height range (70-120 cm), a 50 kg load, a 10-year warranty and the crank handle that drives it - but the gate asks for an electric or gas drive, and a crank is neither. Fails on the drive, which is the fact that decides whether a desk gets raised at all during a working day.

**IKEA MITTZON electric desk (120x80 and 140x80).** The page's own description names a dual motor and a 10-year warranty, but ikea.in redirects both product URLs to the products index, so the price, height range and load could not be read on the Indian site. Not carded on a description alone.

## Height-adjustable gate moved, TROTTEN carded, 30 Dec 2026

Main moved this gate on 30 Dec: a hand crank is how a desk is adjusted, not a reason it is not height-adjustable, and whether people actually raise it is the reader's call, not a fact about the product.

Gate as it prints on the branch: "Height adjustable, drive named plainly (electric, gas or hand crank), plus range, load and warranty."

**IKEA TROTTEN desk sit/stand, 160 x 80 cm, Rs 21,990.** 70-120 cm on a hand crank, 50 kg printed load, 10-year warranty, particleboard top with melamine foil on a powder-coated steel frame. The card says "hand crank, not electric" in the specifications so nobody buys it expecting a button. MITTZON stays uncarded: both of its product URLs redirect to the products index on ikea.in, and a description is not a specification.

## Carded: furniture / storage-and-shelving / tv-units, IKEA BESTÅ, 30 Dec 2026

**IKEA BESTÅ TV bench, 180 x 40 x 64 cm, Rs 10,000, no marketplace aggregate.** Particle- and fibreboard with honeycomb paper filling, paper foil and plastic edging; three open sections drilled for doors, drawers and shelves; 10-year warranty. The card says what arrives is a frame - legs, doors and drawers are bought separately - and carries IKEA's own complaint about gaps around added doors.

## Read but not carded: chest of drawers and coffee tables, 30 Dec 2026

**IKEA MALM chest of 6 drawers, 80 x 48 x 123 cm, Rs 16,990.** Board named (particleboard, acrylic paint), all three dimensions printed, and no warranty term anywhere on the page, so the chest-of-drawers gate fails on the term.

**IKEA LISABO coffee table, 70 x 70 x 50 cm.** Ash veneer over particleboard and birch plywood with solid birch legs - the wood is named properly and the dimensions are printed - and again no warranty term, so the coffee-table gate fails on the same clause. Both gates stay: IKEA prints ten-year terms on BESTÅ, PAX and BILLY, so this is a maker choosing which products to back, not an impossible fact.

## Warranty clause changed to a stated fact, MALM and LISABO carded, 30 Dec 2026

Main moved the warranty clause on 30 Dec: excluding a real product because the maker chose not to back it turns a fact into a gap. The gate now asks for materials and dimensions, plus the warranty stated one way or the other - a term, or none printed.

Gate as it prints on chest-of-drawers and coffee-and-side-tables/wood: "Materials and dimensions named, plus the warranty stated either way - a term, or none printed by the maker."

**IKEA MALM chest of 6 drawers, 80 x 48 x 123 cm, Rs 16,990.** Particleboard with acrylic paint and fibreboard drawer bases, six drawers, no warranty term printed - on the face.
**IKEA LISABO coffee table, 70 x 70 x 50 cm, Rs 9,990.** Ash veneer over particleboard and birch plywood, solid birch legs, no warranty term printed - on the face.

Both are carded with the absence stated rather than used to exclude them. The steel-almirah gate stays as it is: a lock is something a maker describes when they want to sell the thing, which is a different kind of silence.

## Read but not carded: travel-and-outdoor / packs / travel-pack, 30 Dec 2026

**Osprey Farpoint 40.** The right object for the branch - 40 litres, 1.48 kg, printed load range 7-16 kg, bluepass-certified recycled 210D and 420D nylon - and uncardable on price alone. adventurepoint.in lists Rs 12,600 and addventureindia.com Rs 17,900, both out of stock on 30 Dec 2026; Flipkart carries no Farpoint 40, only Osprey shoes. A price on an out-of-stock listing is not a price, so the branch note now carries both figures and the reason.

## Carded: garden-and-plants / pest-control / neem-based, Katyayani Dr Neem, 30 Dec 2026

**Katyayani Dr Neem Oil 1500 PPM, Rs 761 a litre.** The gate asks for the azadirachtin percentage with the carrier and the dose; this prints azadirachtin 1500 ppm (0.15 per cent) in neem oil with a 5-7 ml per litre foliar dose, and the label photograph on the card corroborates the figure. No marketplace aggregate for this exact pack was found, so the card says that rather than borrowing a neighbouring pack's score.

## Garden branches finished as decisions, 30 Dec 2026

Main asked that an empty garden branch say what it would take to fill it and which products get closest, naming what no maker prints. Three done this pass, each with the read and the near miss in the branch:

**soil-and-compost/cocopeat** - Ugaoo's 5 kg block (Rs 199) prints neither the expansion volume nor a washed or EC grade. What would open it: litres after expansion plus an EC figure, which hydroponic suppliers print and garden shops do not.
**soil-and-compost/potting-mix** - Ugaoo Pot-O-Mix 5 kg (Rs 379) prints no composition, drainage or pH. What would open it: a mix that lists components and drainage.
**fertilizers/complex-npk** - SPIC Triumph 19:19:19 prints the full specification table (min 19 per cent N, 19 per cent P2O5, 19 per cent K2O) and a 5 g per litre dose, and is uncardable only because SPIC sells through dealers and no Indian listing with a price was found. What would open it: a retail listing in stock with a price.

## Carded: garden-and-plants / pots-and-planters / grow-bags, Indigrow geo-fabric bag, 30 Dec 2026

**Indigrow Superior grow bag, 15 x 15 x 15 in, Rs 299.** Prints 400 GSM non-woven geotextile and UV protection, with stitched handles - the fabric weight and UV treatment are the two facts that decide whether a bag survives a Delhi summer, and most listings print neither. Its own copy says "10-12 litres of root space" while its dimensions give about 55 litres; the card corrects the figure rather than repeating it. No marketplace aggregate for the bag was found, so the card says that.

## Read but not carded: grow bags, two more, 30 Dec 2026

**TrustBasket HDPE 15 x 15 x 15, Rs 835.** Prints no GSM, no UV treatment and no handles, so it fails the same gate the Indigrow passes.
**Indigrow 24 x 24 without handles, Rs 528.** Correct fabric and UV, and no handles - the gate asks for handles that hold when the bag is full, and at 24 inches the bag is moved by two people or not at all. The handled 24-inch version exists at Rs 599 and is the one the card points at.

## Garden branch finished as a decision: seeds / vegetables, 30 Dec 2026

**Ugaoo tomato seeds, Rs 99 for 600 mg.** No variety name, no germination percentage, no packed-on date - all three are what the gate asks for and all three are absent from the page. What would open the branch is an agricultural seed brand (Indo-American, VNR, Known-You) sold through agri retail, where the packet is legally required to print germination and packing date.

## The 24 short notes finished as decisions, 30 Dec 2026

Main's evening instruction: every empty branch ends with the same full reason as the other 155. Twenty-four had a short note; all 24 now carry what sells, which gate fact is missing, and what would open the branch. None of them invented a read: where nothing had been read, the note says "nothing has been read for this branch yet" and names the fact a maker would have to print. Where a near-miss exists it is named - Taparia's SL 1012 at 4.1 from 436 in spirit levels, ARTMENT's arched mirror at 4.5 from 997, Wipro's Garnet strip printing 2,250 lumens and 60 LED/m at Rs 451 against Philips' WiZ strip which prints no lumens per metre.

## Carded: lighting-and-decor / mirrors / full-length, ARTMENT Vista, 30 Dec 2026

**ARTMENT Vista floor mirror, 160 x 50 cm, Rs 5,599, 4.4 from 70 on Flipkart.** Aluminium alloy frame with an MDF backing, powder-coated; wall-mounted or leaning with the hardware in the box. 70 is the whole count on this variant, so the score is on the face. Glass thickness is printed by neither the maker nor Flipkart, and the distortion-free and shatter-resistant lines are the maker's claims, labelled as claims on the card.

## Read but not carded: smart bulbs, two reads, 30 Dec 2026

**Philips WiZ 9 W smart bulb.** Philips' own India page prints 9 W, low dimming, the WiZ app and an MRP of Rs 1,999 - and no lumens, no colour temperature and no protocol beyond the word Wi-Fi in the title. The smart-bulbs gate asks for lumens, colour temperature, the protocol and a local control path, so it fails on three of four.
**Wipro Garnet 9 W B22 RGB smart bulb, NS9400.** The Moglix listing prints 16 million colours and voice assistants, no lumens, and is out of stock. Fails the same gate.
That is the pattern in this group: the Indian listings sell smart lighting on colour counts rather than on lumens, which is the one figure that says how much light comes out.

## Carded: lighting-and-decor / wall-clocks / metal-case, Titan W0007MA03, 30 Dec 2026

**Titan metallic wall clock, 30 x 30 cm, Rs 2,895.** A metal frame with a glass front and silent sweep movement, both named by Titan, at the 30 cm dial the gate asks for. This is the branch the Seiko read could not fill: Seiko's India store sells ten wall clocks and every quiet-sweep one has a plastic case. No marketplace score is attached - Flipkart lists several 30 cm Titan clocks between Rs 1,595 and Rs 3,095 and none could be matched to model W0007MA03 on the day, so a look-alike's score was not borrowed. The specific alloy and the warranty term are not printed by either source and the card says so.

## Carded: electronics / laptops / thin-and-light, MacBook Air M5, 30 Dec 2026

The laptops branches carried no gate at all, which means nothing in them could be judged. Three reads first - the two HP machines already in the note with live Flipkart figures, and Apple's own specification page for the M5 Air - then the gate:

"Chip and memory printed, battery hours and weight printed, and a screen figure in nits and pixels."

**Apple MacBook Air 13in, M5, 16 GB / 512 GB, Rs 1,36,990 on Flipkart** against a list price of Rs 1,49,900. Apple prints the M5's 10-core CPU and GPU, 16 GB unified at 153 GB/s, 18 hours of video on a 53.8 Wh battery, a 13.6-inch 2560 x 1664 screen at 500 nits and 1.23 kg. The Flipkart listing carries no rating yet - the 2026 model is new - so the card says that rather than borrowing the M4's crowd.

## Laptops: the other three branches get their gates, 30 Dec 2026

The branch had no gate anywhere, so the three remaining branches are now judgeable from the reads already in their notes:

- **Gaming**: "Chip and GPU printed with the graphics power in watts, the screen's refresh rate, and the price." The Lenovo LOQ on a 13th-gen i5 HX reads 4.4 from 3,024, ASUS TUF A15 4.4 from 1,203 and HP Victus 4.2 from 1,347; none of the three listings prints the graphics power in watts, which is the number that separates a 4050 at 60 W from the same chip at 140 W. Lenovo's PSREF sheet does print it, so the card waits on a listing that does too.
- **Business**: "Chip, memory, battery hours and weight printed, with a warranty and an on-site service term."
- **Refurbished**: "The grade named, the battery's health stated, and a warranty written on the listing itself."

## Wearables: fitness-bands gate written, Band 9 read but not carded, 30 Dec 2026

Gate: "Screen and brightness printed, battery days at typical use, a water rating, and the sensors named." Written from three reads - the Mi Band line at 4.2 from 181,086 and the Fitbit Air at 4.6 from 2,904 already on file, plus Xiaomi's own spec sheet for the Smart Band 9.

**Xiaomi Smart Band 9** prints every fact the gate wants: a 1.62-inch AMOLED at 192 x 490 and up to 1,200 nits, up to 21 days typical on a 233 mAh battery, 5ATM, and accelerometer, gyroscope, optical heart rate and ambient light sensors. It is uncarded for one reason: Flipkart shows it at Rs 2,148 but no listing could be matched to the model to read its rating, and the 4.2 from 181,086 on file is the line's figure rather than this model's. A family figure is not this card's crowd.

## Re-audit against the new bar: body-and-bath / body-wash, 30 Dec 2026

**Pulled: Be Bodywise 1% Salicylic Acid Exfoliating Body Wash, Rs 349, 250 ml.** The card named its active and no complete formula. On a rinse-off the surfactant system is most of what touches the skin, and the card could not say what that system was, let alone defend it.

**Carded in its place: CeraVe SA Smoothing Cleanser, 236 ml, Rs 1,169 on Nykaa, 4.4 from 2,978 ratings.** The maker publishes the full ingredient list: salicylic acid and gluconolactone, ceramides NP, AP and EOP, niacinamide, hydrolysed hyaluronic acid, mild surfactants (cocamidopropyl hydroxysultaine, sodium lauroyl sarcosinate) and no fragrance. Face and body, non-comedogenic, allergy tested. It costs more per wash than the bottle it replaced and earns the place on what is in it, not on price.

**Left alone: body-lotion.** That branch is with the separate deep-research task and nothing there was touched, including the NIVEA Body Milk at Rs 359 that prompted the bar.

## Re-audit against the new bar: body-and-bath / body lotion, 30 Dec 2026

The deep-research task reported and the branch is carded again, in four parts. Branch gates, all new or rewritten: "A cream that prints its ceramides and its petrolatum, no parfum, and a per-100 g price you can keep paying." For very dry skin: a ceramide with cholesterol or a named anti-itch agent, no parfum, a per-100 ml price. For rough and bumpy skin: the keratolytic printed with its strength, urea or salicylic or lactic acid, no parfum. For the scented one: the fragrance named and placed in the list, and the price buying more than the scent.

**Pulled: NIVEA Body Milk, 400 ml, Rs 359.** Its printed list carries mineral oil second, denatured alcohol fifth and perfume tenth, with five fragrance allergens, and the hyaluronic acid it advertises is the twenty-fifth of twenty-five ingredients. It fails the branch gate on both counts - no barrier lipid, parfum present - and the pull is the gate, not the price: at Rs 90 per 100 ml it was the cheapest card on the shelf.

**Carded: CeraVe Moisturising Cream, 454 g, Rs 1,784 on Nykaa, 4.5 from 12,116 ratings.** Ceramides NP, AP and EOP with cholesterol and phytosphingosine, petrolatum as the occlusive, 24 ingredients, no parfum, Rs 393 per 100 g. Cetaphil's cream costs Rs 401 per 100 g and carries no ceramide or cholesterol at all.

**Carded: Cetaphil Moisturising Cream, 453 g, Rs 1,819 on Nykaa, 4.5 from 1,75,707 ratings.** Petrolatum and glycerin, no ceramide: the larger buyer record and the cheaper route to an occlusive, kept as the second card.

**Three branches opened.** Very dry and itchy: Bioderma Atoderm Intensive Baume, 200 ml, Rs 1,609, and Aveeno Dermexa, 200 ml, Rs 1,674. Rough and bumpy: CeraVe SA Smoothing Cream, 177 ml, Rs 1,079, with the Be Bodywise 10% Urea moved down from the plain branch as the value position. Scented: L'Occitane Amande Sublime Smoothing Milk Concentrate, 200 ml, Rs 5,600, carded as a scent and not a treatment, with nine fragrance components and no barrier lipid.

**The CeraVe trap.** CeraVe's own India cream page and its UK SA page both print the ingredient block of the AM Facial Moisturising Lotion SPF 50. No maker page was cited for composition; the list came from two independent pack transcriptions that agree item for item (1mg and INCIDecoder).

**La Roche-Posay Lipikar AP+M is uncardable in India** on the same rule as the Farpoint 40: Flipkart shows Notify Me and Nykaa does not carry it, so there is no price to read.

**Photo fix, same day.** The CeraVe cream frame first went up as the maker's 700 px US packshot upscaled to clear the 800 px floor, which is the floor gamed rather than met and printed 16 OZ (453 g) against an Indian 454 g card. Replaced with the Indian packshot from 1mg's own image server at native 1121 x 1208, which prints 16 OZ/454 g and matches the spec. No upscaling anywhere on this batch now.

## Re-audit against the new bar: body-and-bath / foot care, 30 Dec 2026

**Kept: Chemist at Play 10% Urea Foot Cream, 50 g, Rs 319 on Flipkart, 4.3 from 1,985 ratings.** It publishes its full ingredient list - 10% urea with fruit AHAs, amino acids and shea - so the active is checkable, and it is the only foot cream in the market with both a printed strength and a four-figure buyer count.

**Gate rewritten** from "something that softens a cracked heel rather than perfuming it" to "a cream that prints its urea strength and a keratolytic, with no parfum, and a price per 100 g", because the old one could be cleared by a perfumed balm.

**Nothing higher-strength could be carded, and the branch note says so.** Flexitol Heel Balm at 25% urea is the reference product and in India it is an import at Rs 1,919 to Rs 2,099 for 56 g from resellers, with no Indian listing and no local buyer count. The Indian 25% and 40% products print a defensible strength and have no crowd: Clensta 25% roll-on Rs 249 at 4.5 from 23 reviews, smartdrops 25% Rs 158 with no rating, NMF e 40% Rs 490 at 4.1 from 2 reviews, HALPERN 40% with 2% salicylic Rs 197 and NOXUVO 40% with 2% salicylic Rs 298 with none. What would open a second card is any of those reaching a four-figure rating count.

## Re-audit against the new bar: body-and-bath / intimate wash, 30 Dec 2026

**Kept, with the card corrected: i-feel Gentle Intimate Wash, 100 ml, Rs 175 on Flipkart, 4.3 from 3,985 ratings (read 28 Dec; the page returns the seller's 4.1 rather than the product's figure to a text fetch today).** The card used to say the pH was "balanced, printed on the pack - the listing gives no number". That was wrong: the number is 3.5, printed in the product's own name on 1mg, and the full sixteen-item list is published on 1mg and on INCIDecoder, agreeing item for item - lauryl, decyl and coco glucoside with cocamidopropyl betaine, lactic acid, glycerin, phenoxyethanol, fragrance, tea tree, aloe, tulsi, neem. On that list the card now rests: sugar surfactants rather than soap or sulphate, lactic acid at a printed 3.5, no alcohol, no paraben.

The fragrance is stated rather than glossed: parfum is twelfth of sixteen and the tea tree oil perfumes too, which is the one thing that would send a reader with reactive skin elsewhere.

**Gate rewritten** from "a wash for that skin that does not sting, pH balanced rather than a scented shower gel" to "a wash that prints its pH number, carries lactic acid, and names where the fragrance sits", because "pH balanced" is the phrase every bottle prints and none of them means anything by it.

**Read and not carded:** Sebamed Feminine Intimate Wash 3.8, Rs 650 on Flipkart, out of stock at the read and 4.3 from 2 reviews - a price on an out-of-stock listing is not a price. Lactacyd Feminine Hygiene Wash, 100 ml at Rs 329 on 1mg, whose printed list carries SLS and perfume and whose pH is not printed on the Indian listing.

## Re-audit against the new bar: skincare, batch one (cleansers and the face moisturiser), 30 Dec 2026

Every card in this batch rests on a printed INCI read on 30 Dec 2026, not on a maker's claim. CeraVe's own product pages print a wrong shared ingredient block - the AM SPF 50 list appears on the India cream page and the UK SA page - so every CeraVe list here came from pack transcriptions on 1mg and INCIDecoder that agree item for item. Their pages are not cited for composition anywhere on the shelf.

**gentle-face-wash - kept both, card replaced.** The card that stood here was the CeraVe Hydrating Cleanser, 236 ml at Rs 679 on Amazon. Replaced with the 473 ml at Rs 1,019 on Nykaa, 4.4 from 58,260 ratings, Rs 215 per 100 ml, 24 printed ingredients: three ceramides with cholesterol and phytosphingosine, PEG-40 stearate, polysorbate 20 and cetyl and stearyl alcohols, no parfum. Added the Cetaphil Gentle Skin Cleanser, 118 ml at Rs 376 on Nykaa, 4.5 from 459,889 ratings, as the alternative: ten printed ingredients, one mild surfactant, no ceramide, Rs 319 per 100 ml. Gate rewritten from "a wash you can use twice a day without your skin tightening afterwards" to the printed surfactant system, because the old gate was a feeling, not a fact.

**salicylic-acid-face-wash - kept both, card replaced.** CeraVe SA Smoothing Cleanser, 236 ml at Rs 1,169 on Nykaa, 4.4 from 2,537 ratings, 0.5% salicylic with three ceramides, cholesterol, gluconolactone and niacinamide, 24 ingredients, no parfum. Minimalist Salicylic + LHA 2% Face Cleanser, 100 ml at Rs 299 on Nykaa, 4.4 from 157,665 ratings, 34 ingredients, no parfum. The branch note now carries the judgment a percentage comparison gets backwards: a wash is on the skin for thirty seconds, so 0.5% with ceramides beats 2% with none on a dry face.

**fragrance-free-moisturiser - gate rewritten for dry skin, card replaced.** The branch used to be written for oily skin. The CeraVe PM Facial Moisturizer, 50 g at Rs 1,105 on Nykaa, 4.4 from 1,567 ratings, carries niacinamide fourth in a 24-item list with three ceramides, cholesterol and hyaluronic acid, unscented. Gate changed from "a moisturiser with nothing in it to react to, for skin that stings at scented products" to a printed barrier lipid with a named humectant, unscented, at a price per 100 g.

**oil-free-moisturiser - pulled, branch closed.** The card was the Minimalist Vitamin B5 10% gel, 30 g at Rs 349 on Nykaa, 4.3 from 79,339 ratings. Nothing was wrong with the product: it is written for oily and combination skin, and this face is dry with recurring pimples, so an oil-free gel is the wrong step. Same failure as the smart-bulb branch - a gate describing the wrong customer produces the wrong card. Pull reason recorded here as the wrong customer, not as a gate failure. What would open it is a gel that prints a barrier lipid alongside its humectant, unscented, at a stated price per 100 g.

**Not carded:** serums and sunscreen. The research lane has not reported them yet.

## Pull: pest control / neem oil, 30 Dec 2026

**Pulled: Katyayani Dr Neem Oil 1500 PPM, Rs 761.** Two things on the page were not what they looked like. The 4.8 rating had zero reviews behind it, which is a placeholder rather than a crowd, and the Rs 761 sat under a struck-through Rs 1,216 on the maker's own store, which is a fake-discount pattern rather than a price. The card was honest that it had no marketplace aggregate, but it should not have gone up on a brand page with no reviews and a discount badge. The branch is closed until a neem concentrate turns up that prints its azadirachtin strength and carries a real review count on a marketplace listing, priced against what the same strength costs elsewhere.

**Two rules from it, for every category.** A rating with no review count behind it is not a rating: if the only number is a placeholder on the maker's own page, the card has no crowd and the branch says so instead. And a struck-through list price on the maker's own store is not evidence of value: judge the price against what the same thing costs elsewhere, or say nothing about the price.

## Full re-audit at source under the freeze, started 30 Dec 2026

Every card is re-opened at source: rating with its review count, price as printed, ingredient list or parts against what the card claims, and the pick against the alternative beside it. Nothing new ships until the freeze lifts. Method note: a text fetch of these pages is not enough. Flipkart answers a text fetch with 429 and 1mg and some store pages answer nothing at all, so the re-audit runs on rendered pages in the browser and a card is only marked re-read when a rendered page was seen.

**First finding, personal-care / dental / water-flosser, 30 Dec 2026.** The card named "Oracura FamilyCare OC450 Pro, 450 ml, with eight nozzle tips, Rs 4,499, 4.3 from 458 ratings" links to oracura.in's OC450 LITE page. That page does print Rs 4,499 and 458 reviews, so the numbers are real and read off a rendered page, but the page is the LITE model and the card names the Pro. A card whose name and page are different SKUs cannot stay as it is. Held open rather than pulled, because the fix may be the name rather than the card: the next read must confirm which model carries the 450 ml reservoir and eight nozzles, and then either rename the card to the LITE or move it to the Pro page. The second card in the branch, Oracura Optimal Care OC200 at Rs 2,299, has no rating recorded and its product URL returns nothing at the read.

**Pull: personal-care / shaving-and-grooming / aftercare, 30 Dec 2026. Both cards, branch closed.**

The Bombay Shaving Company turmeric and sandalwood after shave lotion, 100 ml at Rs 228 on Flipkart, 4.3 from 11,880: the printed list is alcohol, aqua, perfume, turmeric root extract, sandalwood extract, menthol, CI 15985, alcohol denat, re-read on a rendered page today. Alcohol first and denatured alcohol last, perfume third, menthol sixth, plus a dye. On freshly shaved skin that stings, dries and hides the sting with cold. Gate failure on merit, not the wrong customer.

The LetsShave after shave balm, 100 ml at Rs 239 on Flipkart, 4.3 from 516: no full ingredient list is published anywhere reachable. The brand's page returns none and the pharmacy page prints a two-ingredient summary. Under the shelf's own rule a maker that will not print its list has answered the question by refusing to, so the card cannot stand.

What would open the branch: an aftercare product with a printed list, no alcohol high in it and no fragrance. Nothing in the Indian market read so far meets it, so the branch stays empty rather than carrying either card.

**Open finding, deodorant.** The Nivea Men Fresh Active roll-on card reads as alcohol-free, and the printed list does carry benzyl alcohol while the page's own "0% ethyl alcohol" line refers only to ethyl alcohol. The card needs the distinction said in one line, or the word alcohol-free taken off it. Held for the next pass on the branch, together with the Chemist at Play card whose list comes from a decoder rather than the maker's own ingredient tab.

**Foot-care re-read, 30 Dec 2026: the 10% card replaced by the 20% roll-on.** Chemist at Play 10% Urea Foot Cream, 50 g at Rs 319, 4.3 from 1,985, came off. Its printed list runs to 48 ingredients with parfum among them, which is maintenance strength in a fragranced base. In its place, Fixderma Foobetik 20% Urea Foot Roll On with 5% Lactic Acid, 60 ml at Rs 374 on Nykaa, 4.3 from 251 ratings and 38 reviews, read on a rendered page today (MRP Rs 440). The 17-item list was read on INCIDecoder's transcription of the pack, uploaded 5 May 2025, and matches the maker's own order on fixderma.com, where the same roll-on sells at Rs 339. Three caveats are on the card, not buried: urea sits fourth behind lactic acid and shea butter, so the 20 per cent is the label's claim and the order does not support it; 251 ratings is a thin crowd and the card says so; and tea tree leaf oil with camphor can sting skin that is already broken. The photo is Nykaa's own 1200 x 1200 packshot of the box and bottle, cropped to 822 x 1014, printing e 60 ml.

**Pulls: health-and-wellness / supplements / multivitamins, 30 Dec 2026. Both cards, branch closed.**

Revital H Women Complete Multivitamin, 30 tablets at Rs 331 on Flipkart, 4.4 from 35,057: a women's formula with 21 mg of iron and 250 mg of calcium, on a shelf that belongs to a 26-year-old man. It also prints vitamin D as D2 at 300 IU rather than D3, folate at 80 mcg and B12 at 0.8 mcg. Pulled as the wrong customer, the same category as oil-free-moisturiser, not as a failed gate.

MuscleBlaze MB-Vite, 30 tablets at Rs 359 on Flipkart, 4.3 from 76,636: the Trustified report is real and the minerals pass, with iodine tested at 112.88 mcg against a 140 claim, 19 per cent under and inside the pass band. But the report covers minerals only and the vitamins are the reason the product exists. No vitamin panel with doses could be read on a rendered page at the maker's own listing today, so the card's sentence about covering vitamin D, B12 and zinc at doses the body can use had no evidence under it. Rewriting it to the mineral assay alone would leave a card that cannot say why it and not another, so it comes off.

Branch standard now written on the branch: a men's formula, D3 rather than D2, B12 and folate at or near the RDA, no iron without a reason, and a printed vitamin panel with doses. The note says in his terms that an ingredient count is coverage, and coverage is not proof: the same fault as a rating with no reviews behind it.

**Branch check added to the pre-ship pass:** whose body is this for. Oil-free moisturiser for a dry face and a women's iron formula for a man are the same failure, and neither is caught by reading ingredients.

**Oracura finding, next step identified, 30 Dec 2026.** The card names the OC450 Pro with 450 ml and eight nozzle tips, and that is the right product: oracura.in's own page separates the two models, the LITE shipping two tips and the PRO eight. What is wrong is the link and the numbers: the card points at the LITE page and its Rs 4,499 with 458 reviews are that page's. The PRO is a separate SKU sold as "ORACURA OC450 Dental Smart PRO Countertop, 8 Nozzle Tip, 450ml" on Flipkart and as B01GBBUY2K on Amazon, with a Moglix listing at Rs 4,096. The next pass reads the PRO on a rendered page, takes its own price and its own review count, and either repoints the card or, if the PRO has no crowd, says so on the face of the card as the no-crowd rule requires. Until then the card carries numbers that belong to another model, which is why this stays open and not closed.

## Appendix: the reasoning taken off the shelf, 30 Dec 2026

Harsh, 30 Dec 2026: "don't write reason just list product when it's time". The reason, description, gate and empty-branch text that used to sit on the shelf was moved here rather than deleted, card by card, because it is the record of why a product is there. Nothing below renders anywhere.

### Baby and kids / strollers / best-overall
- **branch gate** — Suspension on all four wheels, a flat recline, and a fold that works with the canopy and basket on.
- **rejected: Joie Muze LX stroller** — Rs 14,599 at Mothercare. Certified to the same EN 1888-2:2018+A1:2022 and sprung on all four wheels, but 10.8 kg on Joie's own sheet and a fold 40 cm deep against 24.3 - the two numbers this branch is decided on. Its Indian listing also prints a 15 kg limit where the maker's sheet says 22 kg, and the card cannot say which is right.

**Joie Pact Pro stroller, 6.3 kg, birth to 22 kg**
- what: A compact stroller with a lie-flat seat that folds one-handed into a shape 24 cm deep.
- does: Takes a newborn flat and a four-year-old upright, absorbs a footpath on all four wheels, and stands folded in a boot or a hallway.
- beat: It costs more than the Muze: Rs 26,999 against Rs 14,599, and that is the one number where it loses. On the two that decide a stroller in Delhi it wins plainly. Weight: 6.3 kg against 10.8 kg on Joie's own sheet for the Muze, which is the difference between lifting it into a boot with one hand and using both. Fold: 24.3 cm deep against 40 cm, with the canopy and basket still on. Carry limit: 22 kg, about four years, printed in the manual - where the Muze's Indian listing prints 15 kg against the maker's 22 kg, and nobody says which is right. Suspension: all four wheels, on Joie's own product page for this model. The brake is a single step-on lever on the rear axle; the front wheels swivel and lock for a footpath. Not printed anywhere and so not claimed: the wheel material and whether the tyres are puncture-proof. Spares: no published parts list in India; Joie is sold and serviced here through Mothercare and FirstCry, with a two-year warranty from Joie India, so ask the seller before buying.
- why: Certified to EN 1888-2, 6.3 kg, and folds 24 cm deep with the canopy on.

### Baby and kids / strollers / lightweight
- **branch gate** — Small and cheap: light enough to lift into a boot one-handed, and honest about what it leaves out.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here was the LuvLap Sunshine at Rs 4,492, and its own reason said it was the cheap one. A lightweight stroller has to be light and still lie flat for a newborn; what would open this is a maker page printing the weight, the fold size and a flat recline, sold here at a real price. Chicco's Goody XPlus prints the one-touch fold and a 22 kg limit but weighs 9.2 kg, which is not light.

### Baby and kids / car-seats / car-seats-convertible
- **branch gate** — A seat certified to hold a child in a crash, rear-facing long enough, fitted correctly.

**R for Rabbit Jack N Jill Grand Pro car seat, UN R129 i-Size, 40-150 cm**
- what: One seat that starts as a rear-facing infant carrier and ends as a belt-positioning booster, certified to UN R129 i-Size, with a five-point harness for the early years.
- does: It keeps a child rear-facing to 105 cm, which is the whole argument for buying one seat instead of three: rear-facing is the position that protects the neck, and most seats in this price bracket turn forward at 9 kg or 13 kg because that is cheaper to build. R129 also tests side impact, which the older R44 standard did not, and a side hit is the commonest serious crash a child is in.
- beat: Where it loses: it is a heavy seat that stays in the car rather than moving between them, and at 81 cm tall and 46 cm deep it takes real back-seat space, so a small hatchback with three across is not its home. The cover is removable and washable, but crumbs and spills still get into the harness slots. Nobody publishes a buyer count for it anywhere I can reach, so the case rests on the certification and the rear-facing height rather than on owners. Suits a family keeping one car seat from birth to primary school.
- why: Keeps a child rear-facing to 105 cm: one seat bought once, not three.

### Baby and kids / car-seats / booster
- **branch gate** — A seat that puts the adult belt on a child's shoulder, not their neck.

**R for Rabbit Little Jack Pro booster seat, UN R129 i-Size, 125-150 cm**
- what: A backless booster cushion, 19 cm high, with armrests and green guides that hold the car's own three-point belt in the right place across a child's shoulder and hips.
- does: It does the one thing a booster is for: it lifts a child so the adult belt crosses the shoulder and the hip bone instead of the neck and the stomach, and the green guides show where the belt goes so it is not left to guesswork. R129 is the standard that tests side impact as well as front, which the old R44 booster never did, and it is height-rated rather than weight-rated, which is the more honest measure of whether a child fits.
- beat: Where it loses: it has no back and no head support, so a child who still falls asleep in the car slumps sideways with nothing holding them, and there is no side-impact protection above the hip. It also only starts at 125 cm, so it is not the seat for a six-year-old who has outgrown a harness. The maker's own graphic prints a 12 kg weight limit beside a 7 to 12 year age band, which cannot both be right for a height-rated booster, so the card quotes the height band and not the weight. Suits a tall child in the back seat of a car with headrests, for short school runs.
- why: Lifts a child so the adult belt crosses the shoulder and hip bone, not the neck.

### Baby and kids / cribs-and-cots / wooden-cribs
- **branch gate** — A cot that meets a safety standard and holds a mattress without gaps.
- **branch emptyHead** — No maker's cot states a standard
- **branch empty** — Checked at the makers on 29 Dec 2026. Mee Mee's own store carries one wooden cot - a rocking cot with a mosquito net at Rs 10,999 - and its description promises a rocking motion, wood composites and the net, and states no safety standard, no bar spacing and no mattress size. R for Rabbit's catalogue has no cot in its first 250 products at all. The marketplace cribs are the same house brands as the car seats, with counts in the single digits or none: baybee's 3-in-1 at Rs 8,861 has no count. A cot has to meet a standard - bar spacing, a firm base, no drop side - and no listing here states one. What would earn the place: a wooden cot with a stated standard (IS 11607, EN 716 or ASTM F1169), a mattress that fits without gaps, and a thousand real ratings.

### Baby and kids / diapers / taped
- **branch gate** — A nappy you can open flat and fasten to the exact waist, for the weeks before the baby rolls.

**Pampers Active Baby taped diapers, size S, 22 pieces**
- what: Taped diapers in size S, 22 for Rs 399, for the stage when you want the nappy off and the baby cleaned in one motion.
- does: Tape lets you open the diaper fully and lay the baby on it, then fasten to the exact waist, which is easier on a newborn's cord stump and on the messiest changes. The tabs re-fasten, so a change that goes wrong halfway can be redone without wasting a diaper.
- beat: At Rs 18 a diaper this is twice the cost per change of the pant packs, and once a baby rolls and kicks, tape becomes a wrestling match - that is when everyone moves to pants. 22 pieces is a small pack, so the per-diaper price is the worst in the size. Suits the first two or three weeks, night changes on a very small baby, and anyone who has been handed taped diapers by a hospital and wants the same thing at home.
- why: Tape lets you lay the baby on an open diaper and fasten to the exact waist.

### Baby and kids / diapers / pants
- **branch gate** — A pull-on that holds a night and does not leave the skin red, without leaking by morning.

**Pampers Complete Skin Comfort pant diapers, New Born, 86 pieces**
- what: An 86-pack of New Born pant diapers at Rs 779, about Rs 9 a diaper, for the first weeks when you change ten a day and want a pull-on that a half-asleep adult can manage.
- does: Pants beat tape at 3 am: you pull them up rather than line up two tabs on a wriggling baby. The absorbent core holds a night feed without the sheet going, and the aloe lotion on the sheet reduces the redness that comes from constant wiping. The per-diaper price is the number that matters more than the pack price; how many a day a newborn gets through is the household's own sum, not one the maker prints.
- beat: New Born size is outgrown in weeks - most babies leave it by 4-5 kg - so a large pack can outlast the size, and the 54-piece pack on the same listing costs Rs 16 a diaper if you only want to try them. Premium Care below is softer and dearer; the difference shows on a rash-prone baby, not on every baby. Suits the first month, and anyone who wants the cheapest diaper that is still a good one.
- why: Pants at 3 am: you pull them up instead of lining up two tabs on a wriggling baby.

**Pampers Premium Care pant diapers, New Born, 70 pieces**
- what: The softer Pampers line in pants, 70 for Rs 792, about Rs 11.31 a diaper, for a baby whose skin reacts to the cheaper sheet.
- does: The top sheet is the difference: it is softer against newborn skin and the fit is closer around the legs, which is where leaks start. On a baby who has already gone red with another brand, that is worth the extra Rs 2 a diaper. On a baby with no rash, it is money spent on a problem that has not happened.
- beat: It costs a quarter more per diaper than the Complete pack above for the same absorbency, and the difference is comfort rather than performance, so most families will not notice it. 70 pieces is also a shorter runway than 86 in the size that gets outgrown fastest. Suits a rash-prone newborn or a second baby after the first one reacted.
- why: A softer top sheet and a closer leg fit, which is what stops leaks up the back.

### Baby and kids / feeding / bottles
- **branch gate** — A bottle that feeds a newborn slowly, comes apart to clean, and lasts more than a year.

**LuvLap Natural Flow wide-neck glass feeding bottle, 150 ml**
- what: A 150 ml glass bottle with a wide neck and a slow-flow silicone teat at Rs 265, for a newborn being bottle-fed or combination-fed.
- does: Glass is the material that does not hold smell, does not stain and can be boiled without leaching anything, which is why it is the bottle hospitals and cautious parents reach for. The wide neck takes a brush and a scoop of formula without a funnel, and the natural-flow teat is slow enough that a newborn does not gulp air.
- beat: Glass is heavy and it breaks, so it is not the bottle for a bag or a toddler, and 150 ml is outgrown by about four months. The teat is the consumable - replace it every two to three months, roughly Rs 100 each time - and the bottle itself lasts years if it is not dropped. Suits a newborn at home, combination feeding, and anyone who wants one bottle they can boil rather than replace.
- why: Glass holds no smell, does not stain, and can be boiled.

**Philips Avent Natural 2.0 feeding bottle, 125 ml, with slow-flow teat**
- what: A 125 ml BPA-free bottle with Avent's wide breast-shaped teat at Rs 470, for a breastfed baby who has to take a bottle without refusing the breast.
- does: The teat is the reason this costs twice the glass bottle: it is wide and shaped like a breast, and the milk comes only when the baby sucks, so a breastfed baby does not learn a fast-flow habit and then reject the breast. It is light, does not break, and the wide neck is easy to clean.
- beat: Plastic scratches and clouds with boiling, so it has a shorter life than glass, and the teats are the expensive part - about Rs 250 for a pair, replaced every two to three months, which over a year costs more than the bottle. 125 ml is a newborn size. Suits combination feeding where the breast is still the main feed, and anyone who needs a bottle that survives a drop.
- why: A teat wide and shaped like a breast, so a breastfed baby takes it.

### Baby and kids / feeding / breast-pumps
- **branch gate** — A pump that pulls gently enough to be comfortable and can be set to your own rhythm, not a fixed suck.
- **branch desc** — A breast pump is the one baby purchase where the numbers decide the price. The two facts that matter are how hard it pulls and how fast it cycles, and almost nobody prints either. Medela prints both in the regulatory filing for the Swing, 0 to 250 mmHg and up to 130 cycles a minute, and has 21 ratings at 4.3 on Flipkart behind it. The Philips Avent SCF323/11 that used to sit here prints a closed expression system but no vacuum and no cycle rate, and no buyer count anywhere, so it came off: an honest note on a product nobody rates is still a recommendation. Neither maker uses the words closed or open on the page, so the card says what the manual shows rather than labelling the system.

**Medela Swing single electric breast pump, 150 ml bottle**
- what: A single electric breast pump with a motor unit, a 150 ml bottle and a breast shield, at Rs 8,999, with the two numbers that decide how a pump feels printed in the maker regulatory filing.
- does: The vacuum is how hard it pulls, 0 to 250 mmHg on a dial you set with the plus and minus buttons, and the cycling rate is how fast it repeats, up to 130 a minute. Together they are what a mother actually feels: too little vacuum and nothing comes, too much and it hurts, and a slow cycle feels like a pump that is not trying. Medela builds the two-phase pattern into the motor, starting fast and shallow to trigger a let-down and then slowing once milk flows.
- beat: Where it loses: it is single, so both sides means two sittings or a hand on the other side, and a double pump halves that time. Twenty-one ratings is a small sample, enough to clear the shelf bar and not enough to call it proven. The maker does not use the words closed or open, so the card will not label it: what the manual shows is tubing, a valve head and a membrane between the milk and the pump. At Rs 8,999 it costs about Rs 1,500 more than the Philips Avent it replaced, and the extra buys the printed numbers rather than a bigger brand.
- why: A vacuum dial you control, so you start gentle and build.

### Baby and kids / kids-furniture / study-tables
- **branch gate** — A desk that grows with the child and puts their feet flat on the floor.
- **branch emptyHead** — Study tables belong in furniture, not here
- **branch empty** — What sits under this heading is a Rs 400 folding laptop table, rated 3.7 to 4.2, not a desk a child grows into. A study table is furniture: it needs a height that adjusts as the child grows, a top deep enough for books and a chair that puts the feet flat. That is the furniture lane's job on this site, and duplicating it here with laptop tables would put a worse product in front of the same question. What would earn the place is an adjustable-height desk with a real count, carded once, in furniture.

### Bedroom and bedding / bedsheets / cotton-percale
- **branch gate** — A sheet that breathes in a Delhi summer and survives ten washes without thinning.
- **rejected: Bombay Dyeing 180 TC cotton king** — 4.1 with 107 ratings: on a small count, and the weave is not stated
- **rejected: MYTRIDENT 210 TC fitted king** — 4.2 with 150 ratings: short on both rating and count

**Belong White Essential Percale bedsheet set, 200 TC long staple organic cotton, queen/double**
- what: A white percale bedsheet set from Belong in 200 thread count long staple organic cotton, sold by the maker at Rs 2,449 for a queen or double, with two pillow covers.
- does: Percale is the weave that sleeps cool: the yarns cross one over one instead of floating, so the cloth is matte, crisp and breathes, which is the opposite of the sheen and warmth of sateen. At 200 TC in long staple cotton it is the sheet for a hot room, and the maker prints the staple length, which is the number most Indian sheet listings leave out. White, one colour, no print.
- beat: Where it loses: percale creases and stays creased, and 200 TC is a light sheet, so it is a summer sheet rather than a winter one. There is one colour and no print, which is fine for a plain bed and dull for a child's room. At Rs 2,449 for the queen it costs more than a marketplace sheet of the same stated count, and it buys the staple length being named rather than implied. Suits someone who sleeps hot and wants a white sheet they can bleach back, not a decor piece. What no spec sheet settles, and the maker's page cannot tell you either: how the cloth feels after ten washes and whether the colour survives the tenth.
- why: Percale crosses one over one, so the cloth stays matte and crisp, not clinging.

### Bedroom and bedding / bedsheets / cotton-sateen
- **branch gate** — Cotton with a smooth, slight sheen that feels cool rather than slippery, dense enough to last.

**haus & kinder 300 TC cotton sateen bedsheet set, king flat or double fitted, with two pillow covers**
- what: A 300 thread count cotton sateen bedsheet from haus & kinder, sold by the maker at Rs 3,199 as a set with two pillow covers, in a king flat or a double fitted size.
- does: It is the one sheet on this page where all three numbers that matter are printed by the seller rather than inferred from a photograph: 100% cotton, a sateen weave, 300 thread count. Sateen floats its yarns over four and under one, which is what gives the sheen and the cool-hand feel, and 300 TC is dense enough to feel smooth without the glassy finish of a 600. The fitted size states a 30 cm pocket, so it will go over a mattress with a topper rather than riding up at the corners.
- beat: Where it loses: the maker does not name the cotton's staple length, so the one thing that separates a good 300 TC from a marketing 300 TC is the fact this page leaves out. Sateen sleeps warmer than a percale of the same count, which matters in a Delhi June, and the two sizes on offer leave out a queen flat entirely. At Rs 3,199 it costs about three times a marketplace sheet of the same stated count, and it buys a maker who prints the spec and answers the phone. Suits someone replacing a sheet they intend to keep for years, not a guest-room spare. What no spec sheet settles, and the maker's page cannot tell you either: how the cloth feels after ten washes and whether the colour survives the tenth.
- why: A sateen weave that feels smooth against skin, in a colour that survives washing.

### Bedroom and bedding / bedsheets / linen
- **branch gate** — Real flax linen, washed soft, in a weight heavy enough to drape.

**Kinavu Living Deep Indigo linen bedsheet set, king, 100% Euroflax linen, 150 GSM**
- what: A king bedsheet set in 100% Euroflax linen from Kinavu Living, pre-washed and sold by the maker at Rs 9,499 with two pillow covers.
- does: Linen is the one bedding fibre that gets better with washing rather than thinner: the fibre is long and brittle in the yarn, so it breaks in at the fold lines and softens where you sleep. At 150 GSM it is a mid-weight cloth, heavy enough to drape over the mattress edge without going limp, and light enough to sleep under in a Delhi summer. The 92 thread count is not a weakness - linen is measured in GSM because its yarn is thick, and a linen sold on a high thread count is usually a cotton blend.
- beat: Where it loses: Rs 9,499 buys one bed, so a second bedroom is another nine and a half thousand, and there is one colour on the page. Linen creases from the first night and stays creased unless you iron it, which is the trade for the feel. The set is king only, with no double or queen, and the pillow covers are 20 x 30 in, so a standard 18 x 27 pillow will sit loose inside them. Suits someone who has already decided they want linen and would rather buy it once from a maker who prints the GSM than gamble on a marketplace blend. What no spec sheet settles, and the maker's page cannot tell you either: how the cloth feels after ten washes and whether the colour survives the tenth.
- why: Linen gets softer with every wash instead of thinner.

### Bedroom and bedding / bedsheets / bamboo-or-modal
- **branch gate** — The fibre is named as bamboo viscose or modal with its blend %, not "bamboo cotton" with no ratio.

**Hygge Life Bamboo Silk 300 TC bedsheet set, 100% organic bamboo, queen/double**
- what: A 300 thread count bamboo viscose bedsheet set from Hygge Life in snow white, sold by the maker at Rs 4,999 for a queen or double.
- does: Bamboo viscose is the softest of the sheet fibres: the yarn is smoother than cotton at the same count, so a 300 TC bamboo feels like a cotton sheet of half again the thread count, and it hangs rather than creases. It also takes dye deeply, which is why the white reads whiter than a cotton white, and it is cool to the touch in a way cotton is not.
- beat: Where it loses: bamboo viscose is the least durable of the four weaves, because the fibre is short and pills at the friction points - the foot of the bed and the pillow edge - after a year or so of washing, and it loses strength when wet, so a hot machine wash shortens its life. There is one colour here and no print, the set is a sheet with pillow covers rather than a full four-piece, and at Rs 4,999 it costs twice the percale. What no spec sheet settles, and the maker's page cannot tell you either: how the cloth feels after ten washes and whether the colour survives the tenth.
- why: Softer than cotton at the same count, and it hangs cool.

### Bedroom and bedding / bedsheets / hotel-weight
- **branch gate** — 100% cotton at 300 thread count or more, crisp and dense, deep enough for a thick mattress.

**Love for White 300 TC luxury hotel fitted sheet, white, queen, fits 17.5 to 25 cm mattresses**
- what: A white 300 thread count cotton fitted sheet from Love for White, sold by the maker at Rs 2,000 for a queen, elastic all round and cut for a mattress 17.5 to 25 cm thick.
- does: This is the hotel-sheet specification written down rather than implied: 300 TC in fine cotton, white enough to bleach back, and a stated pocket depth instead of a hope that it fits. Elastic all round rather than at the corners means it stays tucked when you turn over, which is the difference between a fitted sheet and one that creeps up the mattress by morning. At 17.5 to 25 cm it goes over a mattress with a topper, which is where most fitted sheets fail.
- beat: Where it loses: no pillow covers, so the set costs more than the number suggests once you add a pair, and white shows every mark a dark sheet hides. The cotton is not described by staple length, so the 300 TC is the only quality signal on the page. What no spec sheet settles, and the maker's page cannot tell you either: how the elastic holds after fifty washes and whether the white stays white or turns grey.
- why: 300 count, white enough to bleach, deep enough pockets to stay tucked.

### Bedroom and bedding / pillows / pillows-memory-foam
- **branch gate** — Foam whose fill and loft are printed, with a washable cover and a core that does not trap heat.

**SleepyCat SoftTouch Memory Foam Pillow, regular 22 x 14 x 4 in**
- what: One medium-firm memory foam pillow, 4 to 5 inches high, with a zip-off bamboo fabric cover.
- does: It keeps your neck level all night instead of sinking by morning, which is what side sleepers need to stop waking up stiff.
- beat: The core is perforated so heat escapes instead of building up under your head, and the cover unzips for washing. Know that the loft is fixed, so back sleepers who want a flat pillow should look at SleepyCat's Slim instead.
- why: Holds the neck level all night instead of sinking by morning.

**SleepyCat CoolTEC Memory Foam Pillow, Standard 25 x 16 in**
- what: One standard-size memory foam pillow, 25 by 16 inches and 4 inches high, under a knitted cover made to pull heat off the surface.
- does: It holds a level neck like any memory foam pillow, with a cover that SleepyCat rates 4 degrees cooler than its plain knit, which is the part that matters in a Delhi summer without air conditioning on all night.
- beat: The foam is perforated and the cover wicks, so the pillow does not turn into a warm patch by 3 am. The 4 inch loft suits side sleepers; back sleepers who want it lower want the same maker's Slim.
- why: The same level neck with a cover that stays cooler, for anyone who wakes up with a hot head.

### Bedroom and bedding / pillows / fibre-and-everyday
- **branch gate** — A fibre pillow with a loft you can set, a cover you can wash, and a price that makes replacing it easy.
- **rejected: Love for White Supersoft microfiber pillow, standard 45 x 67.5 cm, pair (Rs 1,980)** — The loft is the product and it is not printed in centimetres; the maker describes it as low, which is not a figure a buyer can check.

**Wakefit Sleeping Pillow, height adjustable, set of 2, 27 x 16 in, with 300 g of spare filling**
- what: A pair of hollow-fibre pillows you set yourself: 300 g of spare fibre ships with them, so you add or take out filling until the loft suits your sleeping position, and the zipped cover comes off to wash.
- does: This is the answer to the pillow problem the rest of the branch describes. Loft is the number that decides whether a pillow suits a side, back or stomach sleeper, and almost nobody prints it; here you do not need them to, because the height is yours to set. Fibre also washes and does not trap heat the way solid memory foam does through a Delhi summer.
- beat: Where it loses: hollow fibre packs down, so expect to top it up and eventually replace it, where latex and foam hold their shape for years. It gives no cervical support, so a bad neck still wants the contour branch. And the maker prints no wash temperature, only the zip.
- why: Loft decides the fit, so you add or take out fill until the neck sits straight.

### Bedroom and bedding / pillows / pillows-latex
- **branch gate** — Natural latex that springs back instead of packing down, with the loft printed.
- **branch emptyHead** — Nothing cleared the bar
- **branch empty** — The card that stood here was Organic Sleep's natural latex pincore pillow, and it came down on 30 Dec 2026: the Flipkart listing shows 3.9 from 26 ratings. The maker's side was never the problem - the page carries eco-INSTITUT certification plus ISO 9001, BIS-ISI and TUV Rheinland - but a pillow the buyers score 3.9 is not the best in its branch whatever its certificates say. What would open it: a latex pillow that clears 4.0 on real volume and still names its latex certification.

### Bedroom and bedding / pillows / down-and-feather
- **branch gate** — Down or feather, with the blend and the loft stated and a cotton casing that keeps it in.

**Love for White White duck down and feather pillow, 30% down and 70% feather, standard, pair**
- what: A pair of standard pillows from Love for White filled with 30% white duck down and 70% white duck feather, in a 100% cotton casing, at Rs 5,380 for two.
- does: A down and feather blend is the pillow that can be shaped: the feather gives it body and the down gives it softness, so you can punch it back into the height you want each night, which no foam or fibre pillow does. The 30/70 split is a medium pillow - more down would be softer and need more fluffing, more feather would be firmer and noisier. Cotton casing rather than a synthetic shell means it breathes.
- beat: Where it loses: the maker does not print a fill power, which is the one number that tells you how good the down is, so this is a blend bought on trust rather than on specification. It cannot be washed - sun and spot clean only - which rules it out for an allergic sleeper or a dusty room, and feather quills can work through a casing over years. At Rs 5,380 for the pair it costs more than three fibre pillows. Suits someone who likes a pillow they can shape, in a dry room with a washable protector over it.
- why: Feather gives it body, down gives it softness: fold it to read, flatten it to sleep.

### Bedroom and bedding / pillows / cervical-contour
- **branch gate** — Support at the base of the skull, with the height of each side printed.

**Organic Sleep 100% natural latex cervical contour pillow, 3 in and 4 in sides**
- what: A moulded natural latex contour pillow from Organic Sleep with two heights in one pillow, a 3 inch side for side sleeping and a 4 inch side for the back, at Rs 2,349.
- does: A contour pillow works by filling the gap between the head and the mattress, so the neck is supported along its length rather than bent. The two heights are the useful part: turn it one way for a side sleeper who needs the shoulder gap filled, the other for a back sleeper who needs less. Latex holds that shape instead of packing down at the dip the way fibre does, which is what makes a contour pillow stop working after a few months.
- beat: Where it loses: a contour shape only suits a back or side sleeper - a stomach sleeper will find the ridge in the wrong place - and it takes a week to get used to if you have slept flat all your life. Latex is heavy and it is not washable; only the cover is. The maker does not state the latex density. Suits someone who wakes with a stiff neck from a pillow that has flattened, not someone shopping for a softer pillow.
- why: Fills the gap between head and mattress, so the neck is supported along its length.

**The Sleep Company Smart Ortho Cervical Pillow, 24 x 16 x 5 in, one pillow**
- what: A contoured cervical pillow, 24 by 16 inches and 5 inches at the high edge, built from a gel grid bonded over responsive foam under a washable cotton cover.
- does: It holds the neck's own curve at the height it needs while the head sits in the dip, which is the shape that stops a side or back sleeper from waking with a stiff neck. The grid flexes under the shoulder and stays firm under the neck, so it does not push the head up the way a single slab of foam does.
- beat: The grid is the reason to pay: it is open enough to breathe, so the pillow does not store heat, and it gives under pressure points instead of resisting them. The cost is that a grid feels different from foam for the first week, and it needs the cover on because the grid itself is not comfortable against skin. Suits a back or side sleeper with neck pain rather than someone who wants a soft pillow.
- why: Holds the neck's own curve while the head sits in the dip.

### Bedroom and bedding / cushions / lumbar-and-back
- **branch gate** — A cushion shaped for the lower back, with the foam described and a cover that comes off.

**SleepyCat Lumbar seat cushion, memory foam, 15.5 x 8 x 5 in, washable cover**
- what: A contoured lumbar cushion in memory foam from SleepyCat, 15.5 by 8 by 5 inches, with a removable washable cover, at Rs 999.
- does: It fills the gap between the lower back and the chair, which is what makes an upright sit comfortable rather than an act of will. The contour is shaped rather than flat, so it presses into the lumbar curve instead of pushing the whole back forward, and the dual-layer cover comes off to wash, which matters for something that lives against your shirt.
- beat: Where it loses: the maker does not state the foam density and there is no strap, so it slides on a smooth chair and has to be repositioned. Memory foam also runs warm against the back. Suits a desk chair or a car seat with a straight back; it will do nothing for a soft armchair that already swallows you.
- why: Fills the gap between the lower back and the chair, so sitting upright stops being effort.

### Bedroom and bedding / cushions / neck-and-travel
- **branch gate** — The shape is given with dimensions, and the cover is removable and washable.
- **branch emptyHead** — Waiting on a stated size
- **branch empty** — Every travel neck pillow sold by a maker in India is sold on adjectives rather than measurements. Sleepsia's memory foam pillow at Rs 899 states a removable velvet cover and a moulded shape, and then no dimensions at all, which is the one fact a buyer needs to know whether it fits in a bag; the marketplace versions are the same. SleepyCat's own product record for its Travel Neck Pillow, read straight off the store's JSON on 29 Dec, carries 1,716 characters of copy and not one measurement in it - the same absence at the maker's own page rather than only on the marketplace. What would fill the branch: a travel pillow that prints its size and its weight, with a cover that comes off to wash.

### Bedroom and bedding / cushions / reading-wedge
- **branch gate** — A wedge that holds its angle on a bed, with foam dense enough not to bottom out.

**FOVERA Bed Wedge Pillow, 18 x 17.5 x 11 inch**
- what: A bed wedge 18 inches wide, 17.5 deep and 11 high: a one-inch memory-foam layer over a high-resilience foam core, in a 250 GSM velvet cover that zips off for the machine.
- does: It holds your torso at an angle, which is what keeps stomach acid down at night and what props you up to read or work on a laptop without six pillows behind your back. The inch of memory foam is there so the firm core does not feel like a block, and the core is what stops the wedge folding under a shoulder.
- beat: FOVERA gives two years on the foam, which is unusual on a pillow and the number to hold them to if the wedge goes flat. The velvet cover is the part that will look tired first, and it washes. At 1,649 it costs about what a decent pillow costs and does a job a pillow cannot; check the 18-inch width against your bed, because that is one person, not two.
- why: Holds the torso at an angle, keeping stomach acid down and you propped to read.

### Bedroom and bedding / cushions / seat-and-chair
- **branch gate** — A cushion that takes pressure off a tailbone or a hip, with foam that does not flatten in a month.

**Sleepsia Coccyx orthopedic seat cushion, cooling gel memory foam, U-shape, 46.5 x 40.6 x 11.4 cm**
- what: A U-shaped coccyx seat cushion in cooling gel memory foam from Sleepsia, 46.5 by 40.6 cm and 11.4 cm thick, at Rs 1,399.
- does: The cut-out is the whole point: it takes the pressure off the tailbone and the base of the spine, which is what hurts after two hours on a hard office chair. The gel layer is there to stop the foam getting hot under you, which is the usual complaint about a plain memory foam cushion, and the cover comes off to wash.
- beat: Where it loses: the maker does not print the foam density, so how long it holds its shape is unknown, and a cheap memory foam cushion flattens within months. It raises you about 11 cm off the seat, which drops your desk height and can leave you reaching for the keyboard unless the chair adjusts. Suits a long day on a hard chair, or a car seat, not a soft sofa where the cut-out does nothing.
- why: The cut-out takes the pressure off the tailbone after a long drive or a desk day.

### Bedroom and bedding / mattresses / mattresses-memory-foam
- **branch gate** — Foam that takes the shape of your hips and shoulders over a base firm enough not to sink through.
- **branch desc** — No maker in this branch prints a density for every foam layer. Wakefit prints one number, 72 kg/m3 for the base foam of its orthopaedic mattress, in its own durability guide; SleepyCat prints the thickness of each layer and no density at all. Both cards carry a density row that says which figure is printed and which is missing, because density is what decides how long the foam holds its shape, and a number guessed here would be worse than the gap. Both also carry the warranty in full, since a ten-year warranty in this market means one year of replacement and a pro-rated refund after it.
- **rejected: SleepyCat Ultima memory foam** — 4.9 with 2,578 ratings, but Rs 13,299: the cooler 7-zone foam costs Rs 6,750 more

**SleepyCat Original Mattress**
- what: A medium-firm foam mattress: open-cell memory foam over a transition layer on a high-density foam base.
- does: It holds your hips and shoulders up instead of letting them sink, and SleepyCat says which thickness for your weight: 6 inch under 60 kg, 8 inch for 60 to 80 kg, 10 inch above that.
- beat: The thickness is graded to your weight, and the top layer is open-cell memory foam that keeps its support instead of packing down; one owner has slept on hers for eight years with the top still even. Know that she named the top stitching as the weak point, and the anti-skid base wears if the mattress goes straight on the floor. The density is the gap: SleepyCat prints a layer stack and no number, so the card cannot say how long the base holds, only that the maker calls it super high density and backs the foam for ten years, one year of it with replacement.
- why: Holds the hips and shoulders up instead of letting them sink, in a thickness by weight.

**Wakefit ShapeSense Ortho Classic Mattress, 5 inch king**
- what: A 5-inch king memory-foam mattress: a layer of Wakefit's memory foam over a grooved seven-zone pressure layer, on a firm support-foam base, in a removable knitted cover.
- does: The memory foam takes the shape of your hips and shoulders while the zoned layer under it pushes back harder where you are heavy and softer at the neck and legs, which is the whole argument for an orthopaedic mattress. The grooves run the length of that layer so air moves through the foam instead of the mattress holding heat, and the cover unzips for washing, which most mattresses at this price skip.
- beat: Ten years on the warranty and a 100-night trial, both Wakefit own terms rather than a retailer, and the card says where each one stops: the trial is a wakefit.co offer, and the ten years is one year of replacement followed by a pro-rated refund. The honest limit of a 5-inch build is that it is a mattress for one
- why: Takes the shape of hips and shoulders, over a firmer layer where you carry weight.

### Bedroom and bedding / mattresses / mattresses-latex
- **branch gate** — Real latex: it springs back, it sleeps cool, and the maker lets you send it back if it is wrong.
- **branch desc** — Latex pushes back instead of letting you sink, which is why it suits a hot room and a back that needs holding rather than moulding. Neither card here prints a density: SleepyCat prints the layer stack and no number, Wakefit prints neither. The sharp difference between them is the trial. SleepyCat excludes marketplace orders from its 100 nights in its own fine print, so the card that sits on Flipkart has no trial at all, and the card says so instead of repeating the maker headline.

**SleepyCat Hybrid Latex Mattress, queen 72 x 60 in, 6 inch**
- what: A firm 6-inch queen mattress, 75 by 60 inches, with a perforated natural latex layer over memory foam and a five-zone support base.
- does: The latex pushes back, so you turn over and get up easily instead of wallowing, and it sleeps cooler than foam alone. The perforations run through the latex so air moves rather than sitting under you. What you do not get is the 100 nights the maker advertises, because that trial does not apply to a marketplace order, so buying here means committing without the option to send it back.
- beat: Where it loses: the latex is a 1 inch layer on top, not a latex block, so a buyer who wants solid latex is looking at the Ultima card and a different price. And the 4.77 is the maker's own store score; the Flipkart buyers who left 6,181 ratings averaged 4.2, which is the same mattress seen by a much larger and less happy group.
- why: Latex pushes back, so turning over is easy instead of wallowing, and it sleeps cooler.

**SleepyCat Ultima Natural Latex Mattress, queen 72 x 60 in, 8 inch**
- what: A latex-topped mattress: 1.5 inches of GOLS-certified natural latex over a foam core, 8 inches deep, with a washable CoolTEC cover, a 100-night trial buying direct and a 10-year warranty.
- does: Latex is the material that answers the thing foam cannot: it springs back instead of packing down, it sleeps cooler than memory foam, and it holds its shape for years. The 7-zone foam underneath gives the pressure relief, so this is a latex hybrid rather than a solid latex block - which is worth knowing, because the natural latex is the top inch and a half and the rest is foam.
- beat: Where it loses: 4.18 from 131 reviews is under the door, the thinnest sample of any mattress in this group, and the price is two and a half times the Wakefit foam card. The latex layer is 1.5 inches, so a buyer wanting a solid latex mattress is looking at a different product and a different price. It does not lead the branch for a printed reason: SleepyCat's Hybrid Latex reads 4.77 from 3,076 reviews on the same store with the same trial, at Rs 16,899 for the queen against this card's Rs 30,999, so this is the latex alternative rather than the pick.
- why: Natural latex springs back instead of packing down, so year five is month one.

**Wakefit EcoLatex Classic Mattress, 6 inch queen**
- what: A 6-inch queen latex mattress: a high-density natural latex layer over a support base, in a knitted cover.
- does: Latex pushes back instead of letting you sink into it the way memory foam does, so you sleep on it rather than in it, and it does not hold your body heat. The trade is a firmer feel under a hip or a shoulder than foam gives, and that is the point of it in a hot room.
- beat: Ten-year manufacturer warranty and the 100-night trial, both Wakefit own, with the same two limits the foam cards carry: the trial is written for purchases on wakefit.co, and the ten years is one year of replacement and a pro-rated refund after that. Latex costs more to make than foam, which is why this sits above the foam cards; Wakefit prices its thicker EcoLatex sizes around 17,846 on its own site, so the marketplace price is not a premium over the maker.
- why: You sleep on latex rather than in it, and it stays cooler than foam.

### Bedroom and bedding / mattresses / pocket-spring
- **branch gate** — Two people on one bed without one rolling into the other, under a top layer soft enough to sleep on.
- **branch desc** — Pocket springs are the one construction where the number that matters is the coil count and the wire gauge, and neither maker here prints either. The Sleep Company prints every layer thickness and the steel it uses; Wakefit prints the spring type and nothing more. Both cards say which numbers are missing. Read the warranty rows before the price: Wakefit covers the foam and names no spring, and The Sleep Company pays out on a credit schedule that is capped below the purchase price.

**Wakefit Elevate pocket spring mattress with memory foam, 8 inch, queen**
- what: An eight-inch queen mattress with individually wrapped pocket springs under memory foam, at Rs 18,502, for two people of different weights on one bed.
- does: Pocket springs are the reason this costs more than foam: each spring moves on its own, so the heavier sleeper does not roll the lighter one out of the dip, and the edge holds when you sit on it to put socks on. The memory foam layer on top takes the pressure off a shoulder or a hip, and eight inches is deep enough that a 90 kg person does not feel the base through it.
- beat: It is heavy and it cannot be folded, so getting it up a staircase is a two-person job and it will not go round a tight turn. Memory foam on top sleeps warmer than a plain spring mattress, which matters in a Delhi June. At Rs 18,502 it costs about Rs 4,000 more than a good orthopaedic foam mattress, and the money buys motion isolation rather than firmness. Know what the warranty covers: the foam, not the springs, and no coil count or gauge is printed to judge the part that does the work.
- why: Each spring moves on its own, so the heavier sleeper does not roll the lighter one out of bed.

**The Sleep Company Smart Ortho Hybrid pocket spring mattress, 8 in, single 72 x 36 in**
- what: A hybrid mattress from The Sleep Company that puts four inches of pocketed steel coils under an inch of its SmartGRID and two inches of orthopaedic foam, sold at Rs 23,290 for a single at eight inches thick.
- does: Pocketed coils are the answer to two people on one bed: each spring sits in its own pocket and compresses on its own, so one person turning over does not lift the other. The SmartGRID layer above them spreads pressure across the contact points, which is what stops the shoulder or the hip taking the load, and the foam layers are stacked in the order the diagram prints, comfort over support over the coils.
- beat: Where it loses: it is the most expensive mattress in this group at Rs 23,290 for a single, and a hybrid with this much foam on top will still sleep warmer than a plain latex one. The maker publishes no coil count and no wire gauge, the two numbers that would tell you how dense and how strong the spring layer is, and no foam density for the layers above it. The warranty pays on a credit schedule that caps at 90 per cent, so the tenth year is not the price back. Suits a couple who wake each other up, or a back that aches on plain foam; a single sleeper on a budget is paying for springs they do not need.
- why: Each coil compresses only where the weight is, so two people stop disturbing each other.

### Bedroom and bedding / mattresses / orthopaedic-firm
- **branch gate** — Firm enough to keep the spine straight, thin enough to sit on the frame you already own.
- **branch desc** — Firm is the easy part to claim and the hard part to check, so these cards lean on what the makers print: the layer stack, the warranty policy and its exclusions. Duroflex and SleepyCat both sell a medium-firm foam mattress at a similar price and their warranties are not similar at all. Duroflex runs one to ten years by product and excludes dips under an inch; SleepyCat covers sagging over an inch and gives a pro-rated credit after the first year. Neither prints a foam density.

**SleepyCat Original Ortho mattress, AirGen memory foam, medium firm, 5 inch, queen**
- what: A five-inch medium-firm foam mattress at Rs 13,999, for a back that needs the mattress to hold its shape rather than the body to sink into it.
- does: The firmness is the point: medium firm is the setting that keeps the spine straight for most sleepers, and the high-resilience base stops the memory foam layer from bottoming out after a year. Five inches is thin enough that it sits on an existing bed frame without a new base, and the cover comes off to wash.
- beat: Five inches is the compromise: a heavy sleeper will feel the frame through it and it will not last the decade a deeper mattress does. It is foam, so it sleeps warmer and it does not isolate movement the way pocket springs do, and two people on it will feel each other turn. At Rs 13,999 it is Rs 4,500 less than the pocket spring, and the saving is exactly the springs. Know that the trial does not reach this listing, so the warranty is the only protection, and the maker prints no density to say how long the foam holds.
- why: Medium firm keeps the spine straight, with a top layer soft enough not to press a shoulder.

**Duroflex Back Magic Pro Plus orthopedic mattress, medium firm, single 72 x 30 in, 6 in**
- what: An orthopedic mattress from Duroflex built up in foam layers, rated medium firm by the maker, sold at Rs 13,166 for a 72 by 30 inch single at 6 inches thick.
- does: The layering is the argument: a five-zone dual density layer over high density bonded foam, with an HR foam layer under the quilting, which is a construction that holds its shape in the middle where a cheap foam mattress sags first. Medium firm is the rating most back-pain buyers are actually looking for, firm enough to stop you sinking at the hip, soft enough not to leave a shoulder aching. The 15 year warranty is the maker's own statement about how long the foam is expected to last.
- beat: The layering is the argument: a five-zone dual density layer over high density bonded foam, with an HR foam layer under the quilting, which is a construction that holds its shape in the middle where a cheap foam mattress sags first. Medium firm is the rating most back-pain buyers are actually looking for. The warranty needs reading twice: the page says fifteen years and the policy runs one to ten, covers the core sagging only, and excludes a dip under an inch, which is the sag most owners actually notice.
- why: Five zones of support, firmer where the back needs it.

### Bedroom and bedding / mattress-toppers / mattress-toppers-memory-foam
- **branch gate** — Softens a mattress that is too firm, in a thickness that does the job without raising the bed.
- **branch desc** — A topper is the cheap way to change a bed you already own, so the card has to say what it adds and how long it lasts. The one card here prints its thickness and no density, which is the usual gap: foam toppers are sold on feel and almost never on the number that decides whether the foam packs down in two years. The warranty is one year, and it is the maker policy rather than the listing badge that says what that covers.

**Duroflex Memory Foam Topper, 2 inch queen**
- what: A 2-inch memory-foam topper in a knitted cover: an adaptive memory-foam layer over support foam, with an anti-skid base fabric and corner straps that hold it round the mattress.
- does: It softens a mattress that is too firm without replacing it, which is the only job a topper has. The anti-skid base and the straps are the part that matters night after night, because a topper that slides is worse than none. It will not rescue a mattress that has sagged or a spring that has gone; nothing laid on top will.
- beat: Duroflex sells the queen on its own site at the same 6,749, so the marketplace price is not a markup. The warranty is one year and conditional, which is short and tells you what Duroflex expects of a foam topper life: the foam is the part that packs down, and the policy sections for accessories exclude softening and settling of thickness from cover. No density is printed for the foam, so the card cannot say how long the two inches hold, only that the maker backs them for a year.
- why: Softens a mattress that is too firm, and the anti-skid base keeps it in place.

### Bedroom and bedding / mattress-toppers / mattress-toppers-latex
- **branch gate** — A latex topper that gives pressure back instead of swallowing it, from a maker who names the latex.
- **branch desc** — Latex is the topper that does not pack down, which is why it costs more than the mattress it saves. The card prints the thickness the maker prints, 1.5 inches, and says plainly that no density is published for the latex. The trial is the fact worth reading twice: SleepyCat runs 100 nights on its mattresses and 7 days on this topper, and its mattress returns policy says in terms that it does not apply to bedding.

**SleepyCat Natural latex mattress topper, GOLS-certified organic latex, queen**
- what: A natural latex mattress topper from SleepyCat in GOLS-certified organic latex with a removable washable cover, Rs 10,624 for a queen.
- does: A topper is the cheap answer to a mattress that is too firm, and latex is the right material for it: it gives back pressure instead of swallowing it, so it softens the surface without the sinking feeling a memory foam layer gives. The GOLS certification is the useful part of the claim, because it is a third-party organic standard rather than a word the maker chose for itself, and the cover zips off, which is what keeps a topper from becoming a dust trap.
- beat: Where it loses: at Rs 10,624 for a queen it costs a third of a new mattress, so it only makes sense on a mattress that is firm rather than worn out. Latex is heavy, and the page prints no density, so the card can name the certification and the thickness and not the number that decides how the latex ages. The trial is 7 days, not the 100 nights the maker advertises on mattresses, and its mattress returns page says in terms that the policy does not apply to bedding.
- why: Latex gives the pressure back instead of swallowing it, so firm becomes comfortable.

### Bedroom and bedding / mattress-toppers / fibre-and-quilted
- **branch gate** — A washable fibre layer for warmth and a softer surface, in a thickness that stays where you put it.
- **branch desc** — A fibre topper is warmth and a softer surface, not support, and the card says so. The maker prints the filling, the stitching that keeps it even, the thickness and the fit; it prints no warranty and no trial for this product, which is the opposite of what the same maker prints on its mattresses.

**SleepyCat Microfiber mattress topper, virgin microfiber fill, queen**
- what: A microfiber-filled mattress topper from SleepyCat with a removable zipper cover and elastic straps, Rs 5,899 for a queen.
- does: This is the warmth-and-softness topper rather than the support one: a fibre fill adds a plush layer over a hard mattress, which is what you want in winter or in a guest room where the bed is only slept in occasionally. The straps and the stated 10 inch fit mean it stays on a deep mattress, and the zipper cover means the part that touches you can be washed, which a sewn-shut fibre topper cannot.
- beat: Where it loses: fibre compacts. A microfiber topper will feel thinner at the hip and shoulder after a year of nightly use, and no amount of shaking brings it fully back, which is why it costs half the latex one. It also sleeps warmer than latex. The maker prints no warranty and no trial for this topper, against a year and seven days on its latex one, which is the clearest statement of how long it expects the filling to last. Suits a guest bed or a cold room rather than a bed slept in nightly.
- why: Adds a plush layer over a hard mattress: softness, not support.

### Bedroom and bedding / duvet-covers-and-quilts / duvet-covers
- **branch gate** — 100% cotton in a weave that breathes, cut to the mattress size.
- **branch emptyHead** — Held on a sample: Love for White 300 TC duvet cover
- **branch empty** — The only duvet cover that cleared the price and spec read - 300 TC fine cotton, Rs 3,390 for the queen, Rs 2,590 single and Rs 3,790 king on the maker's own page - stands on 5.0 from three reviews. Three reviews cannot carry a card: they show nobody has complained, not that the cover is good. Held on 29 Dec 2026 by the parent's ruling; it comes back when a real sample exists, on that store or on a listing for the same cover.

### Bedroom and bedding / duvet-covers-and-quilts / quilts-and-comforters
- **branch gate** — A fill weight that suits Indian winters, in a breathable cover, warm without being heavy.

**haus & kinder Comfy Flip reversible comforter, 220 GSM, single or double**
- what: A reversible polyester comforter from haus & kinder at 220 GSM, in two tones so either face can be the top, sold at Rs 1,499 in a single or a double.
- does: 220 GSM is the number that decides the season: it is a light comforter, which is what an Indian winter and an air-conditioned room actually need, and it is warm enough to replace a blanket without the weight of a quilt. The quilting holds the fill in place through a machine wash, and the two-tone reversible face means one purchase covers two room schemes.
- beat: Where it loses: polyester does not breathe the way cotton or a cotton-filled quilt does, so a hot sleeper will wake up damp under it even at 220 GSM, and it will not last the decade a cotton-filled quilt does. There is no fill power or fill material beyond the word polyester, and the sizing is single or double only. Suits a guest room, an AC bedroom or a first comforter bought on a budget, not a cold-climate sleeper.
- why: Light enough for an Indian winter or an air-conditioned room, and reversible.

### Bedroom and bedding / duvet-covers-and-quilts / blankets
- **branch gate** — A fibre and weight that warm you without weight, in a size that covers the bed.

**BSB HOME Sherpa Blanket for Heavy Winter, double bed**
- what: A double-bed sherpa blanket: a 240 GSM soft fleece face over a 260 GSM plush sherpa pile, bound at the edges, in a dark blue print.
- does: Sherpa is the warm one. The pile traps air, so it holds heat without the weight of a quilt, which is what an Indian winter actually calls for: a heavy comforter is too much by two in the morning and a cotton blanket is not enough at four. The two faces do different jobs, fleece against the sheet and pile against the room.
- beat: At 1,604 for a double it costs a fraction of a quilt and it will not need a dry cleaner. What it is not is a cotton blanket: polyester pile holds heat and does not breathe like cotton, and it will pill where cotton does not. BSB sells it as a heavy-winter blanket and that is the winter it is for, not a Delhi January in a room with no heater.
- why: The pile traps air, so it holds heat without a quilt's weight.

### Bedroom and bedding / curtains / curtains-blackout
- **branch gate** — Light blocked at the fabric, not by a lining that peels after a wash.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Blackout is the claim and neither a blackout percentage nor a fabric GSM is printed, so the branch would be promising a property the card cannot evidence.
- **rejected: COMFY HOME Silk Blackout Window Curtain, 5 ft, pack of 2 (Rs 695)** — Blackout is the claim and neither a blackout percentage nor a fabric GSM is printed, so the branch would be promising a property the card cannot evidence.

### Bedroom and bedding / bath-linen / bath-towels
- **branch gate** — A bath towel with its weight in GSM and its size printed, in cotton, that dries between uses.
- **branch desc** — The everyday bath towel, chosen by weight and size.

**Spaces Exotica bath towel, 575 GSM, 75 x 150 cm**
- what: A 575 GSM cotton bath towel, 75 x 150 cm, in white with a ribbed dobby band, at Rs 1,549.
- does: 575 GSM is a heavy towel: it holds enough water to dry you in one pass instead of two, and it is the weight hotels use. The zero-twist construction the record names is what makes a heavy towel feel soft rather than scratchy, and 75 x 150 cm wraps an adult without leaving a gap.
- beat: It takes longer to dry than a 450 GSM towel and wants a rail with air round it, which matters in a bathroom with no window. No owner count anywhere, so nothing here rests on other buyers.
- why: Heavy enough to dry you in one pass, and it still dries overnight on a rail.

**Spaces Opulent bath towel, 550 GSM, 75 x 150 cm**
- what: A 550 GSM cotton bath towel, 75 x 150 cm, in dark blue, at Rs 1,249.
- does: The same weight class as the towel above at Rs 300 less: 550 GSM dries a body in one pass and still dries overnight on a rail, which is the practical middle of this ladder.
- beat: It is 25 GSM lighter than the Exotica, which nobody will feel, and the colour is a solid dark blue rather than a white that shows every mark - some will want the white. No owner count claimed.
- why: Dries a body in one pass and dries itself overnight, at a lighter weight than the Exotica.

**Spaces Swift Dry bath towel, 450 GSM, 75 x 150 cm**
- what: A 450 GSM cotton bath towel, 75 x 150 cm, in a golden yellow, at Rs 1,049.
- does: 450 GSM is the weight to buy for a bathroom that stays damp: it dries in a few hours on a rail, so it does not go sour between washes, and it is the weight most Indian bathrooms actually suit.
- beat: It holds less water than the two above, so it takes two passes on wet hair, and it will wear thinner sooner because there is less cotton in it. No owner count claimed.
- why: Dries in a few hours on a rail, so it does not go sour between washes.

### Cleaning and laundry / vacuum-and-mops / robot
- **branch gate** — Suction and run time that suit an Indian flat, with a filter you can clean.

**Dreame D10 Plus Gen 2, robot vacuum and mop with a self-emptying dock**
- what: A robot vacuum that also mops, with a base it empties itself into, so the dust you have to touch is a bag you change about once a quarter rather than a bin you tip every day.
- does: It runs a mapped route over hard floors, docks itself, and pushes what it collects into a 4 litre bag in the base, while a pad on a small water tank wipes the same pass. The maker claims 6,000 Pa of suction and up to 285 minutes of running, and it is sold direct by Dreame in India at Rs 22,999.
- beat: What it wins on is the dock at this money: self-emptying is usually a feature of machines that cost twice as much, and the independent test agrees it is the cheapest way into one that also cleans hard floors well. Tom's Guide tested it and came away with a split verdict: excellent on hard floors, and it falters on carpet, where it called the suction low, with mopping that is basic and a water tank you refill by hand because the base only empties dust. What it is not good for: a home with wall-to-wall carpet, a heavy-shedding pet, or anyone who wants the mop to scrub rather than wipe.
- why: Runs a mapped route and empties itself into the base: you touch it monthly.

### Cleaning and laundry / vacuum-and-mops / cordless-stick
- **branch gate** — Enough suction for daily crumbs and hair, with a run time that covers one floor.

**Dyson V8 Absolute Cordless Vacuum Cleaner**
- what: Dyson's cordless stick with the Absolute tool kit: a soft roller head for tile and marble, a direct-drive head for carpet, a crevice tool and a dusting brush, on a 0.54 litre bin. It is for a flat with hard floors and a rug or two, where the daily job is dust, crumbs and hair rather than deep carpet work.
- does: It is the machine that made cordless vacuuming normal: 115 air watts, a bin you empty with a trigger instead of a bag, and a filter you wash under the tap. The soft roller head is the part that earns the price on Indian floors, because it lifts fine dust off tile without throwing it back, and the body lifts off the wand to become a handheld for the sofa and the car. Dyson's service is the other half of what you pay for - two years including accidental damage, and a repair network that collects from your door.
- beat: It loses on price by a distance: Rs 29,899 against Rs 14,568 for the AGARO below, for the same daily job. The 40 minutes is on the lowest setting and closer to seven on max, the bin needs emptying twice in a big flat, and the battery is a service part rather than something you swap mid-clean. Take it if the floors are mostly hard and you want the lightest tool with the best service behind it; take the AGARO if you want crumbs and hair gone for half the money. Cost to own is the machine plus a filter every year or two.
- why: The soft roller lifts dust off tile instead of flicking it about. 25 minutes a charge.

**AGARO Supreme Cordless Stick Vacuum Cleaner, 400 W**
- what: AGARO's cordless stick: a 400 W brushless motor, 25 kPa of suction, a 0.5 litre bin and a body that lifts off the wand to become a handheld. The box carries a motorised floor brush, a mattress brush, a crevice nozzle and a bristle brush, and it is the machine for a flat that wants cordless convenience without paying Dyson money.
- does: It gives you the same shape of tool for half the price: 25 kPa is enough for tile, crumbs and hair, the three speeds include a quiet one for a quick pass before guests arrive, and the mattress brush is the attachment people actually keep using, for bedding. The bin empties one-handed, the filter washes, and AGARO quotes up to 60 minutes on the lowest setting, which is a whole flat if you stay off the top speed.
- beat: It loses on suction, build and service: the Dyson pulls harder, the body is plastic where the Dyson is not, and the warranty is one year against two. Run time drops to about eight minutes on high, and the five-hour charge means one flat per charge rather than the whole house in one go. AGARO's own store lists it at Rs 15,490 and out of stock, so buy it where it is in stock at the price shown. Take it if the job is crumbs and hair on hard floors; take the Dyson if you want the machine to still be working in ten years. Cost to own is the machine plus a spare filter.
- why: Enough suction for crumbs, hair and tile, with a quiet speed for a quick pass.

### Cleaning and laundry / vacuum-and-mops / wet-and-dry
- **branch gate** — Suction that survives water, with a tank you can empty without mess.

**Tineco Floor ONE i5 Stretch Plus II, cordless wet and dry washer**
- what: A cordless hard-floor washer: it vacuums and mops in one pass, lays clean water down and pulls the dirty water back into a separate tank, and the wand lies flat to 180 degrees to get under a bed. It suits a flat that is mostly tile or marble, where mopping with a bucket and wiper is the chore nobody wants.
- does: It does what a mop cannot, which is take the dirty water away instead of pushing it around, so the floor is dry within a minute and there is no grey film left behind. The two tanks keep clean and dirty water apart, the roller brush washes itself on the dock after each run, and the lay-flat wand reaches under furniture without moving it. On a marble or tile floor it replaces both a vacuum and a mop in one daily pass.
- beat: It loses on price, weight and carpet: Rs 27,999 against a few hundred for a bucket and wiper, 4.5 kg with a full tank is a machine you carry up stairs, and the brush is built for hard floors, so rugs and carpet are the wrong job for it. It also needs its roller brush replaced and a bottle of Tineco's solution to keep working as it should. Take it if the flat is tile or marble and mopping is what you hate; take a stick vacuum instead if you have carpet. Cost to own is the machine, a roller brush every few months, and the cleaning solution.
- why: Takes the dirty water away instead of pushing it around, so no grey film.

### Cleaning and laundry / vacuum-and-mops / manual-mops
- **branch gate** — A wringer that works, a handle long enough to save your back, and refills you can buy.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The spin mops that sell most sit at 4.1 from 63,300 and 4.1 from 55,100 on Amazon, and 3.9 from 49,900 on Flipkart. The biggest sellers here are not the best-liked ones, which is the whole warning about this category. A mop is a wringer and a handle, and this stays open until one is better made rather than better advertised.

### Cleaning and laundry / detergents / front-load
- **branch gate** — Low-foam for a front loader, with a dose that matches a full drum.

**Surf excel Matic Front Load Liquid Detergent, 1 L**
- what: A one litre bottle of the front-load version of Surf excel Matic, dosed from the cap.
- does: The job a front-load liquid has to do first is stay low-foam. A front loader washes in a fraction of the water a top loader uses, so a high-foam detergent leaves suds in the drum and in the weave, the rinse cannot carry them out, and clothes come back stiff and grey after a few months of that. Matic is built for the machine: the cap dose is small, the lather collapses early in the cycle, and the rinse clears it. It also dissolves in a cold wash, which is where most front-load cycles run in an Indian flat.
- beat: The dose is what makes this comparable: 60 g a wash means a litre is about 16 loads, so the Rs 250 pack is Rs 15 a wash, and the bigger pack is only a saving if you use the same cap. It is formulated low-foam for a front loader, which is not a marketing line: high-foam liquid in a front loader triggers extra rinses and strains the pump. What it does not tell you is how much active surfactant is in it, because HUL prints no percentage, so the only honest comparison between brands here is cost per printed dose.
- why: Made for a front loader's small water: it rinses out instead of foaming up.

### Cleaning and laundry / detergents / top-load
- **branch gate** — A formula that rinses clean in a top loader, dosed per load.

**Surf excel Matic Top Load Liquid Detergent, 5 kg**
- what: A 5 kg refill pouch of the top-load version of Surf excel Matic. The same liquid is sold in 1 litre bottles if you would rather not decant.
- does: It rinses out of a top loader without leaving the sticky film that a hand-wash powder leaves behind, which is what keeps a top-load drum from smelling.
- beat: The pouch is where the cost per wash collapses: about Rs 9 a load against Rs 15 for the front-load litre, because you buy five kilos at once. That is the whole argument for a top loader in an Indian home, and it is also the trap, since a 5 kg pouch absorbs moisture in a humid kitchen and sets. It prints no surfactant percentage either, so the honest comparison with the front-load liquid is cost per printed dose, not strength. Suits a top loader doing several loads a week, with the pouch kept sealed and dry.
- why: Rinses clean out of a top loader, so the drum stops smelling of old detergent.

### Cleaning and laundry / detergents / liquid
- **branch gate** — A liquid that dissolves in cold water, with a cap that measures.
- **branch emptyHead** — Not built yet
- **branch empty** — Nothing sold here as a general hand-wash or bucket-wash liquid has enough of a buyer record to put on the page. The liquids with the deep counts are all machine liquids, and they sit in the front-load and top-load branches above. The branch stays empty rather than filled with a stand-in.
- **rejected: Ciramist readymix liquid detergent concentrate** — 4.0 from 1,163 ratings: plenty of buyers, the rating is too low
- **rejected: Rin Ala liquid detergent** — 4.1 from 188 ratings: the rating is close, the count is nowhere near
- **rejected: Staypure washing liquid** — 3.9 from 1,174 ratings: plenty of buyers, the rating is too low

### Cleaning and laundry / detergents / bars
- **branch gate** — What the bar is made of, because it is rubbed straight onto a collar and then onto the hands.
- **branch fieldNote** — Swept on 29 Dec 2026: the supermarket bar brands through the marketplaces, and the specialist laundry bars at BubbleNut Wash, Bon Organics and Earthy Sapo. No bar in this field prints a surfactant percentage, so the comparison is what the bar is made of: the specialist bars print saponified oils or soapnut saponin, and the supermarket bars print neither an ingredient list nor a figure on their own pages.
- **rejected: Bon Organics Bio Laundry Bar, Rs 127** — prints saponified organic oils with no harsh chemicals, colours or fragrance, but its own page prints no weight, so it cannot be put on a per-100 g footing with the two carded bars
- **rejected: Anuved Bio-D laundry bar** — markets itself on being gentle but prints no ingredient list on its page, so it cannot be judged on what it is made of

**BubbleNut Wash Natural laundry detergent bar, pack of 3 x 100 g**
- beat: The composition is the reason, not a claim: saponin from soapnut is what does the cleaning, and coconut oil is what leaves the cloth soft and the hands unharmed.
- why: Soapnut and coconut oil, so it lifts collar grime without stiffening cloth.

### Cleaning and laundry / detergents / fabric-care
- **branch gate** — A conditioner or starch that softens without coating the weave.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Fabric conditioner is where the marketplace counts are thinnest: Comfort's own listings top out at 4.0 from 303 ratings, Ezee at 4.1 from 74, and the only listing with a deep count is a Higard bottle at 4.1.
- **rejected: Higard Black Hive fabric conditioner** — 4.1 from 1,214 ratings: plenty of buyers, the rating is too low
- **rejected: Comfort fabric conditioner, lilac fresh 2 L** — 4.0 from 303 ratings: short on both
- **rejected: Godrej Ezee liquid fabric conditioner** — 4.1 from 74 ratings: short on both

### Cleaning and laundry / dishwash / gel-and-liquid
- **branch gate** — A gel whose dose is printed, so you know how many sinks a bottle does.
- **branch desc** — Dish gel is bought by the bottle and used by the teaspoon, so the only number that compares two bottles is the cost per wash. Vim prints no dose on the front of the pouch, but the product directions give one teaspoon, about 5 ml, in a bowl of water, and at that dose the 3 litre pouch is about 600 washes, which is under a rupee a wash. Flipkart also prints the unit price on the listing, Rs 14 per 100 ml for the 3 litre against Rs 18 for the 2 litre, which is the same argument in the marketplace own words.

**Vim Dishwash Core dish cleaning gel, lemon, 3 L pouch**
- what: A three-litre refill pouch of Vim dish gel at Rs 435, which at the product dose is about 600 bowls of washing-up for under a rupee a wash.
- does: The dose is what makes this worth the counter space: one teaspoon in a bowl of water, scrubber dipped and squeezed, does a sink of vessels, so three litres goes a very long way and the cost per wash lands under a rupee. It is the cheapest per wash of anything in this category by a wide margin, and the pouch pours into a bottle you already have, which is why it costs less per 100 ml than the 2 litre.
- beat: Where it loses: the pouch is soft, so it needs a bottle to stand in or it flops while you pour, and a three-litre refill is a lot of gel to store in a small kitchen. The pack claims 100+ odours and grease gone in one wash, which is a marketing claim rather than a measured one, and no surfactant percentage is printed anywhere, so the comparison with a cheaper gel is cost per wash and nothing more. Suits a household that washes up every day and has somewhere to keep three litres.
- why: A teaspoon does a whole sink, and it cuts grease without leaving perfume.

### Cleaning and laundry / dishwash / bars
- **branch gate** — A bar that cuts grease on a plate without scratching the glaze.
- **branch emptyHead** — No bar has both a sample and a clean frame of the bar itself
- **branch empty** — The bar with the sample is Vim 100 g at Rs 10, rated 4.2 from 5,902 ratings, which is Rs 100 a kilo and the cheapest way to wash a dish. Two things stop the card. A bar is rubbed on the plate, so there is no printed dose and no cost per wash to put beside the gel, only a price per gram. And the listing frames for it are the tub pack and a composed "power of 100 lemons" advert rather than a photograph of the 100 g bar, so there is no frame of the thing being sold. The branch fills when a listing shows the bar itself and a maker prints how many washes a bar gives.

### Cleaning and laundry / dishwash / machine-tablets
- **branch gate** — A tablet that gets a full load clean without pre-rinsing, in the water you have.

**Finish All in 1 Max Powerball Dishwasher Tablets, 24 tabs**
- what: A 24-tablet pouch of Finish All in 1 Max Powerball: a wrapped tablet with a red gel centre, dropped in whole without unwrapping. It suits a normal Indian kitchen running a dishwasher on hard water - one tablet a load, no separate salt or rinse aid to buy.
- does: The All in 1 part is the point: detergent, rinse aid and salt action in one tablet, so a machine without a full salt setup still rinses clear instead of leaving the white film that hard water leaves on glass. The gel centre is aimed at that film, the tablet dissolves in the main wash rather than needing a pre-rinse cycle, and the pack's own print says no pre-rinsing, which is the habit that saves the most water in a daily load.
- beat: It loses on cost per load and on control: a tablet is one fixed dose, so a half-filled machine wastes it and a very greasy load cannot be doubled without spending two. There is no second card here because the other tablets sold in India - Finish's own Powerball Quantum at 4.3 from 63 ratings, ArmiGo's All in One - are bought by too few people to judge. Cost to own is about Rs 28 a tablet, one tablet being the dose the pack prints for a load, so the monthly bill follows the number of loads you run rather than anything the maker states.
- why: Detergent, rinse aid and salt in one, so glass dries clear in hard water.

### Cleaning and laundry / bins-and-bags / pedal-bins
- **branch gate** — Litres, the pedal's mechanism and the bag size it takes, in a body that will not dent.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Pedal bins top out at 4.0 from 888 on Amazon and 4.6 from 39 on Flipkart. A pedal bin's whole life is the pedal, and the models with thousands of owners behind them are the ones where the pedal has failed.

### Cleaning and laundry / bins-and-bags / sensor-bins
- **branch gate** — Litres, the sensor's range and the power source, with a manual override for when the battery dies.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The branch is thin at both ends: sensor bins sit at 4.1 from 223 ratings and 4.1 from 20, so the best-selling sensor bin has a sample too small to be a verdict. The gate asks for litres, the sensor's range and the power source, with a manual override for when the battery dies - and a bin whose lid stops sensing is a bin you throw away rather than repair. What would open this is a bin that prints all four, which in India means a branded kitchen bin rather than the no-name listings that dominate the search.

### Cleaning and laundry / bins-and-bags / garbage-bags
- **branch gate** — A bag thick enough not to split on the way out, in the litre size your bin actually is.
- **branch emptyHead** — Neither the listings nor the packs print a thickness
- **branch empty** — The split is clean and it survives reading the packaging. The listings that print a thickness in the title (51 micron) rate 3.7 from 19 ratings. The ones with a buyer base print none, and their pack panels do not either: I read the pack art on three of the best-sampled bags and every one prints the size, the count and a certification badge, and no micron figure. ELLA 19x21 compostable reads 120 bags and ISO 17088; CHIKMA reads 30 bags x 10 packs and ISO 9001:2015; BH Homes reads 120 bags and ISO 17088. The one bag with a large sample behind it, Presto medium at 4.4 from 56,171 on Amazon at about Rs 1.83 a bag, prints no thickness either and Amazon is not reachable from this shelf. So the answer is not that the listings hide it, it is that the category does not print it: a bin bag is bought on thickness and on whether the roll tears at the perforation, and no pack here states either. The branch fills when a pack panel prints microns beside a thousand ratings.

### Cleaning and laundry / cleaning-tools / brushes
- **branch gate** — The bristle material and stiffness named, with the head shape and a handle that reaches without bending.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Cleaning brushes reach 4.1 from 1,600 on Amazon and 4.1 from 873 on Flipkart. A brush is bristles and a handle, and the ones that sell are the ones with a wiper bolted on; none of them says what the bristles are.

### Cleaning and laundry / cleaning-tools / wipers
- **branch gate** — Two edges, one wet and one dry, on a blade that can be replaced when it wears.
- **branch desc** — A wiper is a blade on a handle, and the only questions that matter are whether the blade is doubled and whether you can replace it when it dulls. No maker in this market prints the blade material or its width, so the gate asks for what they do print: the dual blade, the replaceability, and the handle. This one has two blades moulded into the handle, which means the whole squeegee is the consumable at Rs 425 rather than a head you swap.

**Scotch-Brite Dual Blade kitchen squeegee**
- what: A kitchen and bathroom squeegee with two blades set in one head, at Rs 425, for pulling water off a counter, a tile wall or a shower screen in one pass.
- does: Two blades in one head do the job of a wet pass and a dry pass at once, which is why a squeegee leaves streaks when it has one blade: the second edge catches what the first pushes. The blade is moulded into the handle rather than clipped in, so nothing comes loose mid-wipe and the head does not wander. It is the same shape professional window cleaners use, scaled for a countertop.
- beat: Where it loses: because the blade is moulded to the handle, there is no replacement head, so when the edge dulls the whole thing is the consumable and Rs 425 is the replacement cost rather than a few rupees for a blade. The maker prints no blade material and no width, so the card cannot tell you whether the edge is silicone or rubber, or how wide the wipe is. It is a kitchen tool rather than a floor wiper: for a bathroom floor you want a long handle and a wider blade. Suits a kitchen with stone counters and a glass shower screen.
- why: Two edges, one wet and one dry, so the glass is left without streaks.

### Cleaning and laundry / cleaning-tools / gloves
- **branch gate** — The material with its thickness in mil and the size, and whether they are flock-lined.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Dishwashing gloves reach 4.0 from 39,300: everyone buys them, nobody likes them. A glove lives or dies on the cuff and the seam, and no listing here gives either.

### Cleaning and laundry / cleaning-tools / brooms
- **branch gate** — The bristle material and head width, with a handle that screws on rather than pushes on.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The brooms that sell are 4.0 to 4.1. Gala's no-dust broom is the default at 4.1 from 35,700 on Flipkart, and the best-rated result for a floor broom on Amazon is a mop, which tells you how little anyone is engineering this.

### Desk and stationery / desk-lamps / desk-lamps-study-lamps
- **branch gate** — A lamp with a stated colour temperature and no flicker, aimed at the page rather than at the room.
- **rejected: Philips Breeze LED desk light, model 61013 (Rs 949)** — The listing prints no colour temperature, no lumen figure and no flicker claim, so it fails this branch's gate on its own card's words; at Rs 949 it also no longer has the price that once justified carrying it beside the Havells.

**Havells Moderna Plus 6W 3-in-1 rechargeable table lamp**
- what: A rechargeable desk lamp that changes colour temperature - warm white, neutral white and cool white - from a touch strip on the base, so the same lamp can be a warm bedside light and a cool study light. Six watts, a 2200 mAh battery for up to five hours at full brightness, and a USB-C port, so it charges off the same cable as everything else.
- does: The colour temperature is the reason to pay for this one. A cool white light at 6,000 K or so is what you want over a page at night, and a warm light is what you want on the same table an hour later; most lamps at any price fix you to one. CRI 80 or better means colours read close to how they read in daylight, which matters if you are looking at printed photographs or fabric samples rather than a textbook. The battery means it moves - to the balcony, to a power cut - without a cable.
- beat: Where it loses: six ratings is not a sample, it is a hint. The 4.0 is four people's opinion and the number beside it should not be read as evidence that the lamp lasts. The six-month warranty is the shortest in the branch and a third of what a wired lamp from a lighting brand usually carries, which tells you Havells expects the battery, not the LED, to be the part that goes. And Rs 1,619 buys a battery and a touch sensor as well as light; the Philips below does the light for Rs 298 if all you need is a patch of it on a page.
- why: Cool white for reading, warm for after, and a battery that outlasts a power cut.

### Desk and stationery / desk-lamps / desk-lamps-monitor-light-bars
- **branch gate** — A bar that lights the desk and not the screen, in a colour temperature you can set.
- **branch emptyHead** — Light bars here have no record at all
- **branch empty** — The monitor light bars on this shelf are Rs 1,400 to Rs 5,700 with no counts and no stated colour temperature or CRI, and the whole point of a light bar is that it lights the desk without putting glare on the screen - a spec you cannot check from a listing that does not print it. What would earn the place is a bar with a stated CRI, adjustable colour temperature and a real record.

### Desk and stationery / chairs-and-stands / chairs-and-stands-chairs
- **branch gate** — A chair whose seat height, depth and back all adjust, because a fixed chair fits nobody for long.
- **branch emptyHead** — Chairs are the furniture lane's card
- **branch empty** — A desk chair is the one item here where the wrong buy costs a back, and it is furniture rather than stationery: it needs seat height, lumbar support and a gas lift that holds. The listings on this shelf are Rs 3,000 to Rs 8,000 mesh chairs with thin records. What would earn the place is a chair with a stated weight rating and a real count, carded once, in furniture.

### Desk and stationery / chairs-and-stands / laptop-stands
- **branch gate** — How far it lifts the screen, and whether it stays put at that height.
- **branch fieldNote** — Swept on 29 Dec 2026: Portronics' own store and its Flipkart listings, Tanotis and the other Indian importers of Rain Design, the marketplaces, and the specialist desk-gear listings. Four candidates print enough to compare - the two Portronics stands, the Twister and the mStand. The rest of the field is marketplace aluminium with no printed load rating and no printed raise, which is exactly the fact this branch turns on.
- **rejected: Portronics Twister, POR 2638** — prints a 10 kg load and 15.6 inch compatibility, but its height and angle are called adjustable with no range and no raise figure, so it cannot answer this branch's fact
- **rejected: Marketplace aluminium stands (Dyazo, STRIFF and the like)** — print no raise and no load rating at all, so there is nothing to compare; several do not name the alloy either

**Portronics My Buddy K aluminium laptop stand, POR-421, adjustable height**
- what: A folding aluminium laptop stand at Rs 448 that lifts the screen to eye level, so the laptop stops being a thing you bend your neck to look at.
- does: Raising the screen by 15 cm takes the neck out of the posture, and that is the whole job: eight hours a day at a laptop on a desk is eight hours of looking down. It folds flat, weighs about 700 g, so it goes in a bag and works from a cafe table as well as a desk. Aluminium does not flex under a heavy laptop the way the plastic stands at Rs 250 do.
- beat: It holds the laptop up, so you need an external keyboard and mouse to use it for a full day, which doubles the real cost - without them you have fixed your neck and wrecked your wrists. It is a fixed-angle frame rather than a rotating one, so sharing the screen across a desk means moving the whole laptop. Suits anyone who works at a laptop at a desk for hours; at Rs 448 it costs a tenth of a chair.
- why: Lifts the screen 15 cm, so you look straight ahead, and folds flat into a bag.

**Portronics My Buddy K9 Lite rotating metal laptop stand, POR-3260**
- what: The same lift as the My Buddy K, on a 360-degree turntable, at Rs 772, for a desk where two people look at the screen or you swing it to a second chair.
- does: The turntable is the difference: you can turn the laptop to show someone without lifting it, and swing it out of the way when you switch to paper. The steel base is heavier than the aluminium frame, so it stays put when you type on the laptop's own keyboard, and the height range is taller than the K's.
- beat: It costs Rs 324 more for a feature most people use a few times a week, and 630 ratings is a much thinner record than the K's 13,894. Steel is heavier, so it stays on the desk rather than going in a bag. Suits a shared desk or someone who shows their screen often; a solo worker with a fixed desk should take the cheaper K.
- why: A turntable to swing the laptop round, on a steel base that does not creep.

**Rain Design mStand laptop stand, single-piece aluminium**
- why: One piece of aluminium that lifts the screen and does not wobble when you type.

### Desk and stationery / chairs-and-stands / monitor-arms
- **branch gate** — An arm rated for the weight of your monitor, that holds the height you set without sagging.
- **branch emptyHead** — The maker prints the spec and the owners number 79
- **branch empty** — Checked at the maker and on the marketplace on 29 Dec 2026. Zebronics publishes the full sheet for its desk mounts - VESA 75 x 75 and 100 x 100, up to 9 kg, gas spring on the 1500 and mechanical arms on the 700, 55 cm and 40 cm of reach, C-clamp, cable channel - which is exactly what this branch said was missing. What is still missing is owners: the best-sampled arm on Flipkart is the Zeb-DMS200 at 4.4 from 79 ratings and Rs 1,699, then the Acer Ergo at 4.5 from 69, the DMS500 at 4.1 from 75, and the DMS 700 and 1500 carry no count at all. Nothing here is within an order of magnitude of a thousand. What would fill it: any arm that reaches four figures of ratings, or a maker whose own store carries a rating, at which point the Zebronics sheet above is enough to card it.

### Desk and stationery / filing / label-printers
- **branch gate** — A printer that labels a shelf or a cable without a subscription, on tape you can buy anywhere.
- **branch emptyHead** — One maker store is readable; it prints no resolution
- **branch empty** — Re-read on 29 Dec 2026. niimbot.in, niimbotindia.com and supvanindia.com still do not resolve, and Portronics' catalogue still carries no label printer. HPRT's own store (shop.hprt.com) does sell a desk label maker rather than a warehouse printer - the T260LR, Bluetooth, tape-based, driven by a phone app - but its record prints no resolution in dpi and no maximum label width, and it is priced in dollars from the US store rather than sold here. The gate asks for the dpi and the label width, so the branch stays closed on the record rather than on the route. What would fill it: a label maker sold in India whose own page prints its dpi, its maximum label width and whether it works without a phone.

### Desk and stationery / writing-and-paper / fine-point-pens
- **branch gate** — A pen with a fine, wet line that does not skip, from a pack that states its tip size.
- **branch desc** — The everyday 0.5 mm pen for signing, writing and the school bag, from a seven-rupee gel to a sixty-rupee rollerball.
- **rejected: Reynolds Jiffy gel pen (blue), pack of 50 (Rs 369)** — The listing prints no tip size anywhere, and the tip is the whole of a pen recommendation - without it the card cannot tell a reader what they are buying.

**Pilot Hi-Tecpoint 05 needle-point pen, 0.5 mm, pack of 6**
- what: A 0.5 mm needle-point rollerball in blue, sold six at a time for Rs 358.
- does: Liquid ink through a needle point is the combination that makes a signature look like one: the ink goes down wet and dark, the needle writes at any angle without skipping, and the line stays 0.5 mm instead of spreading. This is the pen that shape is known for, and at Rs 60 a pen it is the one to keep in a bag rather than hand out.
- beat: It is not a gel pen, so anyone wanting the thicker, slower gel line is not served here. Liquid ink runs out faster than gel in a fine tip, the barrel is not refillable, and Rs 60 a pen is a lot beside the four-rupee pens in any stationery shop - you are paying for the point and the ink, not for volume.
- why: Liquid ink through a needle point: the line stays 0.5 mm, wet and dark.

### Desk and stationery / writing-and-paper / ball-points
- **branch gate** — A ball pen that states its ink colour and its pack size, at a price per pen a drawer can absorb.
- **branch desc** — The pen that always writes, bought by the jar.

**DOMS Proxima ball pen (blue), jar of 50**
- what: Fifty blue ball pens in a jar for Rs 267, about Rs 5 a pen.
- does: A ball pen is the pen that always writes: no gel to dry out in the tip, no smudging under a hand, and a line that survives being left uncapped for a week. Fifty of them in a jar at five rupees each is the drawer supply for a house, a shop counter or a school - the pen you hand to someone who needs one and never expect back.
- beat: A five-rupee ball pen writes a thinner, drier line than any gel, needs more pressure, and will not make a signature look like anything. The jar label also prints no tip size, so there is no point width to choose; if the point matters, the gel pens in the branch above are the ones to read.
- why: No gel to dry, no smudge under the hand, and it survives a week uncapped.

### Electricals and power / extension-boards / with-surge-protection
- **branch gate** — A board that clamps a spike, holds the plugs you actually own and states its rating.

**Belkin Economy Series 8-socket surge protector, 700 joules, 2 m**
- what: A board that states how much surge energy it absorbs instead of only naming the part inside.
- does: It prints the joules, the spike current, the response time and a connected equipment warranty that pays to Rs 20,000 - the four numbers that say whether a board protects anything.
- beat: The Havells board that stood here named a metal oxide varistor and stopped there, which says a part is inside but not how much it takes. Nothing else in the aisle prints a joule rating at all.
- why: Prints what it absorbs: 700 joules, 13,000 A, Rs 20,000 cover.

**Havells Spikestar Spikeguard, 4 socket, 2 m**
- what: The same idea as the four-way above with a longer 2 m cord and a glass fuse instead of a blade fuse, for a socket that is behind the furniture.
- does: Two metres of cord is the difference that matters in a bedroom, where the wall socket is never where the desk is. It keeps the MOV and adds a glass fuse that shows when it has blown rather than hiding the failure, and it carries 4.3 from 6,755 owners.
- beat: It costs Rs 223 more than the four-way for the same 6 A ceiling and the same lack of a joule figure, and the 'spike guard' name promises more than its spec sheet proves. Take the four-way when 1.5 m reaches; take this when it does not.
- why: Two metres of cord, so the board reaches the desk, with a fuse and a spike guard.

### Electricals and power / extension-boards / plain
- **branch gate** — A board with one switch for everything, shutters in each socket, and a cord long enough to reach.
- **branch emptyHead** — The board is printed; the owners are not
- **branch empty** — Re-read on 29 Dec 2026 against the gate rather than against the joules. Ambrane's own store prints what this branch asks for on the SmartStrip+: a single switch that cuts every socket, a child-protection circuit in the sockets, and a 3 m cord, at Rs 1,199, plus 2500 W, surge and short-circuit protection, ABS body and a 365-day warranty. It prints no joule rating and no metal-oxide varistor figure, which the earlier note treated as the bar; the gate as written asks for the switch, the shutters and the cord, and this board states all three. What is missing is owners - Ambrane's own page carries no rating count, and the Flipkart results for this board are a mixed grid where the counts cannot be tied to the model. What would fill it: a rating count on this board, or another maker printing the same three facts with one.

**Ambrane SmartStrip+ 11-port extension board with 3 m cord**
- what: An 11-port board that switches every socket from one button, with a 3 m cord to reach the wall from where the desk actually sits.
- does: The single switch is the thing a plain board is for: one press and the monitor, the lamp, the charger and the router are all off, with no standby draw left behind. The child-protection circuit is the shutter that stops a pin going into a live socket, and 3 m is long enough to reach a wall socket from under a desk rather than needing another extension.
- beat: It prints no joule rating and no varistor figure, so the surge claim is a claim and not a number - if a surge number is what you need, this board does not give it. The USB-C ports are PD but the board does not state their wattage.
- why: One switch for everything, so the router and charger draw nothing overnight.

### Electricals and power / extension-boards / with-usb
- **branch gate** — USB ports so phones charge without a charger, and a wattage figure that says what it will carry.
- **branch emptyHead** — The one board with a record prints ten watts across four USB ports
- **branch empty** — FERVIK's six-socket board is 4.3 from 5,365 ratings at Rs 392 and it does print its ratings - 10 A, 250 V, 2500 W, four USB ports, a 2 m copper cord - which is more than any other board in this search does. Two things stop the card. Its gallery is entirely text-overlay graphics, including one that gives the USB figure away: 2.0 A total current at 5 V is ten watts shared across four ports, which will not fast-charge a modern phone and is the number the listing's own artwork is least keen for you to multiply. And it is a marketplace label rather than a brand, sold at 87% off an MRP of Rs 2,999 that nothing suggests was ever charged. A board that carries a laptop and a router is not the place to save Rs 300 on an unknown seller.

**Portronics Power Plate 20 multi-plug, 5 sockets each with its own switch, 20 W USB-C and two USB-A, 3 m cord**
- what: A five-socket strip where every socket has its own switch, with a charger block on the end carrying one 20 W USB-C port and two USB-A, on a three metre cord.
- does: The per-socket switches are what make it work on a desk: you turn the printer or the lamp off without pulling a plug, and the router stays on. The 20 W USB-C port charges a phone or a pair of earbuds as fast as their own charger, so that charger can stay in a bag. Three metres reaches from a floor socket to a desk without an extension on an extension, and the body is ABS with the shutters in the sockets so a child cannot push something in.
- beat: Read the rating with its count in the same breath: 4.5 from 133 ratings is a small sample, not a track record, and the brand is value-tier rather than a Belkin or an APC. 20 W will not charge anything bigger than an ultraportable laptop - a MacBook Air will trickle, a 14-inch work machine wants 65 W or more. The printed ceiling is 1,440 W, lower than the 1,500 W board it replaces, so a room heater, an iron or a kettle still exceeds it on its own, and it states no surge energy in joules, so it is not the board for a desktop you care about in a thunderstorm. The argument for it is the port: a 20 W PD port is a different product from a shared 2.1 A one, and the individual switches let you turn the desk off without unplugging it. Suits someone with five plugs and a phone to charge on one desk.
- why: A switch per socket, so the printer goes off and the router stays on.

### Electricals and power / stabilisers-and-inverters / for-ac
- **branch gate** — Holds a 1.5 ton split through a Delhi summer without the compressor cutting out.

**V-Guard VG 400 Voltage Stabilizer for 1.5 Ton AC, 170-270 V**
- what: A wall-mounted stabiliser for one split air conditioner up to 1.5 ton. It holds the AC's supply inside a 170 to 270 volt window and cuts the supply when the mains goes outside it, so the compressor never runs on the voltage that kills it.
- does: The job is narrow and it does it: Delhi mains swing from about 180 volts at night to 250 in the afternoon, and the compressor is the part that dies of it. The cut-off is the safety layer, not the boost - when the line falls below 170 or climbs past 270 the unit drops the load instead of straining to correct it, which is what protects the winding. Three years of warranty is the other half of the case, because a stabiliser is a part you buy once per AC and then forget.
- beat: Before you buy it, check your AC: most inverter splits sold now run from about 100 to 290 volts and the maker often does not require a stabiliser at all, so a new inverter AC owner does not need this box. It earns its place for a non-inverter AC, or a grid that dips hard enough to trip the compressor. It corrects a window, not the grid: below 170 volts it cuts the AC off rather than running it, so in a deep brownout the room still gets hot, and no stabiliser this size will hold a compressor at 140 volts. It is also single-purpose, one AC up to 1.5 tons.
- why: Holds the compressor steady when the mains fall to 180 at night.

### Electricals and power / stabilisers-and-inverters / for-fridge
- **branch gate** — Keeps the compressor starting on low voltage, which is what kills a fridge quietly.

**V-Guard VG 50 Voltage Stabilizer for Refrigerator up to 300 L, 135-280 V**
- what: A small stabiliser that sits behind a fridge of up to 300 litres. Its working range is the widest of the three branches here, 135 to 280 volts, because a fridge draws far less than an air conditioner and can be held through a much deeper sag.
- does: The fridge is the appliance that suffers most quietly: a compressor that starts on 150 volts heats up, trips its overload, and does it again an hour later until the winding gives out. This holds the supply inside 135 to 280 volts, so the fridge keeps running through the evening sag that takes an AC offline. Five years of warranty is the other half of the argument, twice what the AC unit gets, which matches how a fridge is used - plugged in, never switched off, for a decade.
- beat: Check the fridge first: an inverter-compressor fridge usually runs wide voltage on its own and does not need this, so the case for buying it is an older fridge or a line that drops hard. It does not run your fridge through a power cut; that is an inverter's job and a different branch. Below 135 volts it cuts the fridge off rather than holding it, and it is rated for a fridge up to 300 litres, so a 400-litre double-door with an inverter compressor wants the bigger unit.
- why: Stops the fridge compressor starting on 150 volts and tripping all night.

### Electricals and power / stabilisers-and-inverters / inverters
- **branch gate** — Pure sine output, so fans and fridge motors run properly on backup power.

**Exide Star 12V 900VA pure sine wave inverter**
- what: A 900 VA inverter box that turns battery power into mains-shaped electricity for a Delhi flat: three or four fans and lights, a router, a television, for a few hours on a charged battery. Pure sine wave rather than the cheaper square wave, which is the version that does not hum through a fan or upset a router.
- does: Pure sine wave is the reason to buy this over a Rs 3,000 square wave box. Anything with a motor in it - a fan, a fridge, a pump - runs on a stepped waveform with a buzz and extra heat, and electronics with switching supplies are happier on a true sine. 900 VA is the size that carries a two-bedroom flat's lights, fans and router without being big enough to need a separate circuit, and the 180-270 V input range means it charges through the dips that a Delhi summer brings. 1,121 ratings at 4.3 is a real owner base for a box that people only think about when the power goes.
- beat: Where it loses: the listing does not say whether a battery is included, and at 9.5 kg and Rs 6,149 this is the electronics rather than the electronics plus a 150 Ah lead-acid battery, so budget for the battery separately, which is how these are sold in India and where most of the money actually goes. 900 VA also will not start a 1.5 ton air conditioner - that is a 3-4 kVA job - and the 42-month warranty is 36 months plus 6 more only if you register the box on Exide's site, so the sixth half-year is paperwork.
- why: Pure sine wave, so a fan runs at speed and a fridge motor does not hum.

### Electricals and power / stabilisers-and-inverters / small-ups
- **branch gate** — A box that keeps the router, or the desk, alive through the two-second dip that reboots everything.
- **branch emptyHead** — The whole small-UPS aisle sits at four stars
- **branch empty** — Nobody in this aisle clears the door. Microtek's LEGEND 650 is 4.0 from 26,614 ratings at Rs 2,799, Luminous' LB600PRO is 4.0 from 12,209 at Rs 2,899, and APC's 4.1 is not a product score at all - the identical 4.1 and the identical 32,991 ratings appear on its 600 VA, 1100 VA and 1000 VA models, which is one shop counter across the range, so neither the score nor the count belongs beside any one of them. What the listings do print is the useful part and it is why the branch is worth keeping open: the Microtek is a modified sine wave at 360 W with a 4 ms transfer, the Luminous claims a sine wave output at 360 W with an 8 ms transfer, and both run a 12 V 7 Ah SMF battery that is the first thing to fail. A router and a desk survive either one; what nobody has is a thousand owners who are happy.

**Resonate RouterUPS Gen2 CRU12V2A power backup for a 12 V router, 3 x 2600 mAh lithium**
- what: A small box that sits between the router's power adapter and the router. It keeps a 12 V router and its ONT running when the mains goes, and it is on the DC side, so the router never sees the switch at all.
- does: This is the answer to the failure that actually happens in Delhi, which is not a four-hour outage but the two-second dip that reboots the router and drops the call, the download and the video. Because it feeds 12 V continuously and tops itself up from the mains, there is no transfer time and nothing to notice: the lights flicker, the router does not. It holds up to six hours at a router's draw, which is what makes it different from a desk UPS that gives a desktop five minutes. Installation is plug and play, about thirty seconds.
- beat: Check your router first, because this decides whether it works at all: it needs a router whose power adapter outputs 12 V at 2 A or less and ends in a barrel plug, which is most standalone Wi-Fi routers and most fibre ONTs. It does not work with Jio AirFiber or Airtel AirFiber, the 5G home boxes, which have no 12 V barrel input - and in a Delhi flat those are common enough that this is the first thing to check, not the last. It powers the router, not the desk: there is no AC socket on it, so a laptop, a monitor or a lamp still dies with the mains, and if the broadband line is powered from the building's own supply the internet goes regardless. The battery is sealed inside the case and the listing offers no replacement cell, so the whole box is the wear item at Rs 4,491. For the desk you need an AC UPS, and the standard one, APC's BX600C-IN at Rs 4,299, sits at 4.1 from 32,990 ratings, under this shelf's door; a 600 VA line-interactive box gives a desktop five to ten minutes, enough to save and shut down and not enough to keep working. Suits a flat with a 12 V router whose problem is the dip, where keeping the router alive is worth more than keeping the desk alive.
- why: For the two-second dip that reboots the router, not a four-hour outage.

### Electricals and power / switches-and-wiring / modular-switches
- **branch gate** — A module rated for the circuit it sits on, from a range whose plates are still sold.

**Havells Magnus 6 A one-way switch module, grey**
- what: One 6 A one-way switch module, 1 module wide, in grey polycarbonate, for the light circuits in a house. It clips into a Havells Magnus plate that is bought separately.
- does: The rating is the thing: 6 A is a lighting circuit, and putting a 6 A module on a socket circuit is how a switch gets warm and dies young. Silver alloy contacts are stated, which is the difference between a switch that still clicks cleanly after ten years and one that arcs and blackens; flame-retardant polycarbonate is the body, which matters more in a wall than it sounds. And it is Havells' own Magnus range, so the plates are on every hardware shelf in the country and will still be in five years - the part of a modular switch nobody thinks about until a plate cracks and the range has been discontinued.
- beat: Where it loses: Rs 53 is the module alone and the plate, the frame and the labour are all separate, so a room's worth of switches is a project rather than a purchase. There is no review record at all - Havells' own page says none yet - so nothing here is tested by owners, and this card rests entirely on the printed rating and the range staying in production. For a socket circuit you want the 16 A version of the same module, which is a different part.
- why: Six amps for lighting, silver alloy contacts, and a click you can feel.

### Electricals and power / switches-and-wiring / wire
- **branch gate** — The grade and the fire behaviour printed on the insulation, at the size a house is wired in.

**Polycab Optima Plus FR-LF house wire, 1.5 sq mm, 90 m, green**
- what: A 90 metre coil of 1.5 square millimetre house wire in green, the size that carries the socket circuits in a flat - the plug points, not the lights - with stranded copper inside a flame-retardant low-fume PVC sheath.
- does: Two things matter in wire and both are on the box: the cross-section and what the insulation does in a fire. 1.5 sq mm is the size a 16 A socket circuit is wired in, so a 2 kW heater or a microwave does not warm the cable; 1.0 sq mm is for lighting and 2.5 for a heavy single circuit. FR-LF means the sheath resists catching and gives off less smoke and acid gas than plain PVC, which is the version worth the extra few hundred rupees in a flat where the wiring runs inside the walls and above a false ceiling. Stranded copper rather than aluminium: aluminium is cheaper, needs bigger cross-sections for the same current and is where loose, hot joints come from. Polycab is the largest cable maker in the country, which matters for the one thing wire needs - that the same colour and grade is still on the shelf in five years when you add a point.
- beat: Where it loses: green is the earth colour, and if you are wiring from scratch you need red, yellow and blue for the phases plus green for earth, so this coil is one of four and the price is per coil. The listing prints 20,079 ratings but that same number sits on the yellow coil too, so it is one counter across the range rather than a record for this colour, and this card does not put a count beside the score for that reason. And wire is the one purchase where the seller matters more than the rating: a coil that has sat in a damp godown or been sold by weight rather than by the maker's seal is a coil to refuse, whatever the score says.
- why: Cross-section and fire behaviour both printed on the box for the electrician.

### Electricals and power / switches-and-wiring / mcbs
- **branch gate** — A breaker with the curve and the breaking capacity printed on it, rated for the circuit it protects.

**Havells DHMGCDPF032 MCB, 32 A double pole**
- what: A 32 A double-pole breaker from a catalogue that prints its breaking capacity and its trip curve.
- does: It protects one 32 A circuit on both live and neutral, trips on a 5-to-10-times overload rather than instantly, and fits a standard distribution board. It is a part an electrician fits, not something a household buys and reviews.
- beat: This is carded on the maker's specification rather than on a crowd, and the card says so: 15 ratings is not a verdict, it is the whole population of people who review a circuit breaker. What earns it the place is that Havells publishes the standard it conforms to, the breaking capacity and the trip multiples, and the model code sits inside a documented family. A no-name breaker on the same shelf prints a current rating and nothing else, which tells a buyer nothing about whether it will interrupt a fault.
- why: 10 kA breaking capacity and a printed 5-10x trip curve, from a real catalogue.

### Electricals and power / batteries / aa-and-aaa
- **branch gate** — An alkaline cell rather than a zinc-carbon one, in a pack where the cell count is printed.
- **branch emptyHead** — Every AA listing here is an advert, or a listing that disagrees with itself
- **branch empty** — Four makers checked on 29 Dec. Eveready Ultima is 4.3 from 3,535 ratings and all four of its gallery frames are claim graphics - 400% longer lasting, 10 year shelf life, keeps your gadgets safe. Nippo Thor is the better listing: alkaline, Pack of 10 at Rs 249, Rs 25 a cell, 4.3 from 2,629, and its arithmetic checks against the maker - Nippo's own site lists Thor AA as a pack of 10 at an MRP of Rs 25 a unit, so the Rs 249 is Rs 25 a cell and not a figure the listing invented - but its frames are lightning bolts and 'extra power, extra safety' across the product. Panasonic Evolta AA carries 208 ratings, under the door. Duracell is the only one with a real packshot, a 12-pack photographed on white, and its listing sells a Pack of 10 and a Pack of 12 from one pid with a Rs 315 headline against a chip printing Rs 17 a cell, so no price on that page can be trusted to attach to a pack. What fills this branch: one listing that carries a product photograph and one pack size whose headline, chip and per-cell figure all agree.

**Duracell Alkaline AA batteries, pack of 10**
- what: Ten alkaline AA cells for Rs 248, about Rs 25 a cell, for the remotes, the clock and the toys that eat them.
- does: Alkaline rather than zinc: a zinc cell leaks and dies in a remote within months, an alkaline one holds its charge for years on a shelf and does not corrode the contacts. Ten at a time is the pack size that makes the price per cell sensible, because the four-packs work out at nearly double.
- beat: Nothing here is better than the rechargeable branch for anything used weekly - four NiMH cells and a charger cost about Rs 1,400 once and replace hundreds of disposables. These are for the drawer, the remote and the device you use twice a year. Suits a household that needs a spare cell now; anyone buying AA every month should buy the charger.
- why: Alkaline holds charge for years and does not leak like a zinc cell.

### Electricals and power / batteries / rechargeable
- **branch gate** — Cells and a charger that end the cycle of buying disposables, with the capacity printed.
- **branch emptyHead** — Every rechargeable cell here is one seller's, and the best is four stars
- **branch empty** — Envie is the whole rechargeable aisle on Flipkart. Its AA 1000 mAh pack of eight is 4.0 from 1,118 ratings at Rs 713, its 2,800 mAh cells are rated from 274 and 253, and the 4 AA plus 4 AAA kit from 67. Nothing clears 4.2, and nothing on any of them prints a charge time or a cycle count - the two numbers that decide whether rechargeable cells pay for themselves. A Ni-MH cell that loses its capacity after fifty charges costs more per use than a pack of alkalines, and no listing here will tell you. What fills this branch: a cell or a kit that prints capacity, charge time and a cycle figure, from a maker whose charger is sold separately rather than bundled with the cheapest cells.

**Envie SprintX ECR 11 MC Charger with 4 x AA 2800 mAh Ni-MH**
- what: A four-bay charger with four 2800 mAh AA cells in the box. The cells carry their own numbers on the wrapper: 2800 mAh, a 16-hour charge at 280 mA, and 70 per cent of the charge still there after two years on the shelf.
- does: It ends the cycle of buying alkaline cells. Four 2800 mAh cells, recharged, replace a few hundred disposable AAs over their life, which is the whole point: the remote, the wall clock, the toys and the trimmer stop being a shopping item. The charger holds two or four cells, shows each bay on an LCD, and takes AA and AAA Ni-MH or Ni-Cd, so the AAAs in the house use the same box.
- beat: It is not a fast charger, whatever the SprintX name says: the cell itself prints about sixteen hours at 280 mA, so cells go in overnight rather than in an hour, and anyone who wants a battery back in the remote tonight should keep a pack of alkalines as well. Ni-MH also self-discharges - the 70 per cent figure is over two years, not zero loss - and the charger will not touch lithium cells or non-rechargeables. At 4.1 from 2,948 ratings it is a well-used product rather than a loved one, and the weak ratings are worth reading before you buy.
- why: Four 2,800 mAh cells and a charger, replacing hundreds of disposables.

### Electricals and power / batteries / button-cells
- **branch gate** — A coin cell that names its chemistry and its date code, in a pack small enough to use before it drains.
- **branch emptyHead** — Nothing separates one CR2032 from another
- **branch empty** — A CR2032 is Rs 67 to 186 and Panasonic, Maxell and Duracell all sit between 4.1 and 4.2, so the only real differences are the date code on the pack and how many you get. Nothing worth a card until one of them publishes a shelf life worth choosing between.

### Electronics / phones / software-support
- **branch gate** — The years of updates the maker prints, because a phone is kept four years or more.
- **branch fieldNote** — Swept on 29 Dec 2026: Samsung's Indian newsroom and store, Google's India blog and the Flipkart listing, and Apple's own pages. Two makers print a seven-year commitment - Samsung for the S25 series (seven generations of OS upgrades and seven years of security updates) and Google for the Pixel 9 - and Apple prints no number at all for the iPhone. The Pixel is carded because its seven years covers OS, feature drops and security in one printed sentence and it has 18,564 ratings behind the listing.
- **rejected: Samsung Galaxy S25, 128 GB, Rs 72,999** — prints the same seven generations of OS upgrades and seven years of security updates, on a 4,000 mAh battery in a 15.64 cm body; it ties the Pixel on the fact and loses on battery size and on the sample behind the listing, so it is recorded rather than carded
- **rejected: Apple iPhone 16, 128 GB, Rs 69,900** — Apple prints no support commitment anywhere, so the years cannot be compared on the branch's fact; it is carded in the compact branch, where it wins on size

**Google Pixel 9, 256 GB**
- why: Seven years of updates, printed by Google, the longest commitment sold here.

### Electronics / phones / compact
- **branch gate** — A phone you can reach across with one hand and keep in a jeans pocket.

**Apple iPhone 16, 128 GB**
- what: Apple's 2024 phone: the A18 chip, a 6.1-inch OLED, a 48 MP main camera and the Camera Control button, in the same body and at the same money the 2023 model was still asking.
- does: It is the current iPhone at the price the previous one was charging, which is the whole reason it is here: Rs 69,900 against the iPhone 15's Rs 69,999, a generation newer for a rupee less. What the money buys that Android at this price still does not match is the resale - Cashify pays Rs 43,800 for a used 128 GB iPhone 15 and will pay more for this - plus day-one iOS updates for five to six years, service in every city, and video that is steadier and better exposed than anything Android makes near this price. The A18 also runs Apple's on-device AI features, which the 15 does not.
- beat: Where it loses: the screen is still 60 Hz in 2026, and next to a Rs 50,000 Android it looks a generation behind every time you scroll. It costs Rs 20,000 more than Samsung's S24, which is the better phone on paper and was this branch's pick until it went out of stock - at the Delhi pin it shows only Notify Me at Rs 49,999 - and the Pixel 8 in the alternative slot is Rs 17,000 less if you want Android now. There is no charger in the box, charging is 20 W, 128 GB fills quickly if you shoot video, and the A18 is not the fastest chip at this money. It suits someone inside Apple's ecosystem, or someone who upgrades every two or three years and would rather lose less at the end than pay less at the start.
- why: The current iPhone, with years of updates ahead of it, in a size that still fits a hand.

### Electronics / phones / camera
- **branch gate** — The sensor size a specification database prints for every phone compared, so it is sensor against sensor.

**Google Pixel 9, 50 MP main camera on a 1/1.31-inch sensor**
- what: A phone whose main camera sits on a 1/1.31-inch sensor, the largest printed sensor of the three phones compared.
- does: A larger sensor collects more light per pixel, which is what decides a night photograph more than the megapixel count does.
- beat: The iPhone 16's main sensor is 1/1.56 inch from the same source, which is a smaller area, so it cannot match the Pixel in low light on the printed numbers.
- why: A 50 MP main camera on a 1/1.31-inch sensor, the largest printed here.

**Apple iPhone 16, 48 MP Fusion on a 1/1.56-inch sensor**
- what: A phone whose 48 MP main camera sits on a 1/1.56-inch sensor with a bright f/1.6 lens.
- does: It prints the focal length and the aperture, which tell a reader how wide the shot is and how much light the lens passes.
- beat: Its sensor is smaller than the Pixel's 1/1.31 inch from the same source, so on the fact that decides low light it comes second.
- why: A 48 MP main camera on a 1/1.56-inch sensor, smaller than the Pixel's.

**Samsung Galaxy S25, 50 MP main camera on a 1/1.56-inch sensor**
- what: A phone whose 50 MP main camera sits on a 1/1.56-inch sensor, the same size as the iPhone's.
- does: It matches the iPhone on sensor area and prints more megapixels, which on the same sensor size buys resolution rather than light.
- beat: It sits below the iPhone only because the iPhone's f/1.6 lens and 26 mm focal length are printed and this one's lens is not, so the two tie on the fact that decides and the tie is stated rather than invented.
- why: A 50 MP main camera on a 1/1.56-inch sensor, the same sensor size as the iPhone 16's.

### Electronics / phones / battery-life
- **branch gate** — The capacity in mAh and the charging watts from one source for every phone compared.

**Google Pixel 9, 4,700 mAh, 27 W wired**
- what: A phone with a 4,700 mAh cell that charges at 27 W wired.
- does: It carries the largest printed capacity of the phones compared here, which is the fact that decides how long a day it lasts.
- beat: The iPhone 16 prints 3,561 mAh from the same source, more than a thousand milliamp hours less.
- why: A 4,700 mAh cell at 27 W wired, the largest printed capacity here.

**Samsung Galaxy S25, 4,000 mAh, 25 W wired**
- what: A phone with a 4,000 mAh cell charging at 25 W wired and 15 W wirelessly.
- does: It sits between the other two on capacity and beats the iPhone on charging watts.
- beat: Its 4,000 mAh is below the Pixel's 4,700 and above the iPhone's 3,561, so it is second on the fact that decides how long a day lasts.
- why: A 4,000 mAh cell charging at 25 W wired, between the Pixel's 4,700 and the iPhone's 3,561.

**Apple iPhone 16, 3,561 mAh, 20 W adapter**
- what: A phone with a 3,561 mAh cell that reaches half charge in about half an hour on a 20 W adapter.
- does: It prints playback hours and a charging time rather than a capacity, which is how it measures a day.
- beat: Its printed capacity is 3,561 mAh against the Pixel's 4,700 from the same source, so it lasts less on the number that decides.
- why: 3,561 mAh, half charge in 30 minutes on a 20 W adapter, against 4,700.

### Electronics / laptops / thin-and-light
- **branch gate** — Chip and memory printed, battery hours and weight printed, and a screen figure in nits and pixels.

**Apple MacBook Air 13in, M5, 16 GB / 512 GB**
- what: The fanless 13-inch laptop that prints its chip, its battery hours and its screen brightness, and weighs 1.23 kg.
- does: It runs a full working day on a charge, has no fan to clog or whine, wakes instantly, and drives two external displays over one Thunderbolt port. The screen is 500 nits, which is bright enough for a train seat and not for direct sun. What it does not do is upgrade: memory and storage are fixed at purchase.
- beat: Thin-and-light laptops are sold here on the processor generation and the RAM figure, and the two facts that decide daily use - battery hours at a stated workload and screen brightness in nits - are usually missing. This is the machine that prints both, plus a weight, and it is the newest of its line rather than the discounted previous one. What it is not: repairable or upgradable, and not the cheapest way to get 16 GB. No buyer aggregate exists for this model yet, and the card says so instead of borrowing the M4's score.
- why: 18 hours of video on a charge, a 500-nit screen, and 1.23 kg.

### Electronics / laptops / laptops-gaming
- **branch gate** — Chip and GPU printed with the graphics power in watts, the screen's refresh rate, and the price.
- **branch emptyHead** — Waiting on a clean frame of the Lenovo LOQ
- **branch empty** — The Lenovo LOQ on a 13th-gen i5 HX is rated 4.4 from 3,024 ratings, the ASUS TUF A15 4.4 from 1,203, and the HP Victus 4.2 from 1,347. The LOQ is the one worth a card; it is waiting on a clean frame and a same-day price.

### Electronics / laptops / business
- **branch gate** — Chip, memory, battery hours and weight printed, with a warranty and an on-site service term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — What sells as a business laptop is a consumer machine - the Galaxy Book4 at 4.4 from 6,382 - while the actual ThinkPad E14 in the branch is 4.0 from 139 ratings. There is nothing here with both the build and the record.

### Electronics / laptops / laptops-refurbished
- **branch gate** — The grade named, the battery's health stated, and a warranty written on the listing itself.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Refurbished laptops come back as the same consumer models at a discount plus a MediaTek-based machine at 4.4 from 2,361; refurbished stock and warranty vary by seller, so there is no single model to stand behind.

### Electronics / tablets / ipad
- **alternative Galaxy Tab A9+, 64 GB, Wi-Fi** — Rs 12,818 less and the better buy if the job is films, video calls and reading - an 11-inch screen and 4.5 from 42,203 owners. It has no card here only because no clean photograph of the silver body exists; the tablet itself is sound, and the apps are the thing you give up.

**Apple iPad (10th generation), 64 GB, Wi-Fi**
- what: A 10.9-inch iPad with the A14 chip, USB-C instead of Lightning, the newer flat-edge body and the front camera moved to the long edge so a video call frames you properly.
- does: For reading, notes, streaming and calls it is the iPad to buy: a bigger screen than the 9th generation, the modern flat design, USB-C so the same cable charges it as your laptop and phone, and the landscape front camera that puts you in the middle of the frame instead of off to one side. 64 GB is plenty if the work lives in the cloud and the films are streamed; it is not enough if you keep a photo library or a stack of downloads on the device. Battery still runs a couple of days of light use between charges. And it beat its own successor on merit: the 11th generation is Rs 49,900 with 4.7 from 18,151 owners - Rs 21,132 more for a newer chip and a slightly bigger screen, which is not a trade worth making on a tablet bought for reading, notes and films.
- beat: Where it loses: it takes the USB-C Apple Pencil, and the first-generation Pencil only through an adapter, so anyone sketching seriously should look at the Air. The screen is not laminated, so it reflects more than the Air's and the Pencil sits a fraction above the glass. 64 GB is the real limit. The price is the story though: the 9th generation, the old cheap way in, now lists at Rs 42,990 on Flipkart - more than this newer, better tablet - so there is no case for buying it. It suits a household tablet, a student reading and typing on a keyboard case, or a second screen for a laptop. What it is not good for, and what else does the job: the Galaxy Tab A9+ does the same reading, streaming and video-call work at Rs 15,950 - 4.5 from 42,203 owners on its own Flipkart listing - which is Rs 12,818 less than this iPad. The difference buys the app library that actually exists on iPadOS (Procreate, LumaFusion, the tablet builds of Word and Excel that behave like desktop software), an update run Apple has kept to five or six years on tablets this cheap, and a screen that stays smooth as the storage fills. If none of that matters and the job is films in bed, the Samsung is the better buy and the iPad is the wrong purchase.
- why: For reading, notes and calls, on a screen bigger than the one before it.

### Electronics / tablets / android
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The Galaxy Tab A9+ at Rs 15,950 was the budget pick and nothing more. The next Android tablet up, the Galaxy Tab S10 FE, does not have one price to quote: Samsung's own buy page shows Rs 54,999 for the silver 128 GB and marks it out of stock, Croma lists the same model at Rs 54,999, and Samsung's launch release says the series starts at Rs 42,999. What would open this is one buyable SKU at one price on a page that names it.

### Electronics / tablets / with-keyboard
- **branch emptyHead** — No product clears the bar
- **branch empty** — What comes back for a tablet with a keyboard is a Lenovo Idea Tab Plus at 4.4 from 2,350, a Logitech keyboard at 4.5 from 1,207 and a OnePlus keyboard at 4.0 from 640 - the keyboards are not tablets, and the one tablet in the branch has no keyboard bundle with a record of its own.

### Electronics / tvs / oled
- **branch emptyHead** — No product clears the bar
- **branch empty** — Searched as OLED, the branch returns LG's Crystal 4K LED line at 4.4 from 91,593 - which is not OLED. A true OLED set with a rating and a count in this branch did not come back, so there is nothing to put up.

### Electronics / tvs / qled
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. What sells as QLED here is 4.2 from 21,256 ratings for a 43-inch T6D and 4.1 from 25,441 for a 75-inch X Pro, and neither is a panel worth spending on: the scores are high because the price is low, and the gate asks for the panel technology, the local dimming zones and the peak brightness in nits, none of which those listings print. What would open this is a QLED that prints its dimming zones and its measured brightness, which in this market means the brands selling at the top of the range rather than the ones selling on inches per rupee.

### Electronics / tvs / led

**LG 43UA73506LA 43-inch 4K LED smart TV, WebOS**
- what: A 43-inch LED television: 3840 x 2160 at 60 Hz, WebOS with LG's apps and ThinQ, three HDMI and two USB ports, 20 W of sound, and a BEE label that reads 141.00 units a year. The panel is edge-lit LED, not full-array, not QLED and not OLED.
- does: Free-to-air and streaming television in a room where the set sits six to eight feet from the sofa, which is what 43 inches is for. It upscales 1080p to 4K and runs the apps itself, so no stick is needed unless you want one for a service WebOS does not carry.
- beat: What the card claims is the panel, the draw and the ports, not the picture of a dearer set: at 60 Hz this is the standard refresh, and the OLED and QLED branches beside it will beat it on contrast and motion for more money. The branch's other candidate was 43UT73006LA, the set the earlier note had chosen, and it is not on this card because no Indian retailer names that code with a price - Flipkart's LG 43-inch listing prints its series as NA. That substitution costs nothing on the panel: both are 4K LED at 60 Hz, UT73 is LG's 2024 series and this UA73 the 2025 one, so the newer set is what a named price buys. LG does not print a tier ranking between the two series, and the card does not invent one. What to watch in this branch is the model code, because LG sells three 43-inch 4K sets that look identical on a shelf - UT73, UA73 and UT80 - within a few thousand rupees of each other, and only the code tells them apart. One discrepancy stated rather than smoothed: the BEE label rendered on LG's own image prints the screen as 108.60 cm while LG's page and the retailer both say 109.22 cm, which is a certification rounding, not a different set.
- why: A 43-inch 4K panel at 60 Hz drawing 141 units a year on its BEE label.

### Electronics / tvs / projectors
- **branch emptyHead** — No product clears the bar
- **branch empty** — The projectors that sell are 4.0 from 2,230, 4.0 from 2,012 and 4.1 from 1,256 - all budget LCD units that look dim in a lit room. Nothing here has earned a place.

### Electronics / cameras / mirrorless

**Sony Alpha 7R VI full-frame body, 66.8 MP fully stacked**
- what: The highest-resolution full-frame body sold in India, with a stacked sensor behind it.
- does: The stacked sensor is what makes 66.8 megapixels usable: fast readout, blackout-free bursts, and an electronic finder that keeps showing the subject while the shutter runs.
- beat: The Canon EOS R50 that stood here was an entry-level kit, chosen because it finds an eye at Rs 67,990. This is the other end of the same market. On resolution nothing else sold here comes close: Sony's own A7R V and Sigma's fp L stop at 61 MP, Canon's R5 II at 45, Nikon's Z8 at 45.7, Leica's SL3 at 60. What the stacked sensor adds is that those 66.8 MP are usable handheld and in burst, which is the part a resolution number alone does not tell you.
- why: The highest-resolution full-frame body sold here, usable handheld at 66.8 MP.

### Electronics / cameras / dslr
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Canon and Nikon have both moved their current catalogues to mirrorless, so what is still sold here as a DSLR is old stock at old prices, which is the opposite of the bar. What would open this is a current DSLR sold in India at a maker's printed price that is better at something a photographer would name - an optical finder that runs for a week on one battery, or a body that takes the older lenses natively.

### Electronics / cameras / action

**DJI Osmo Action 5 Pro, standard combo**
- what: An action camera with the largest sensor in its class and a battery that lasts a ride rather than a clip.
- does: A 1/1.3-inch sensor is the biggest on any action camera sold here, which is what decides how the footage looks after dark, and 240 minutes is one charge for a whole ride or dive.
- beat: The Osmo Action 4 that stood here was the previous model, and its reason leaned on what cheaper cameras get wrong. GoPro's HERO13 Black, the other serious action camera, uses a smaller 1/1.9-inch sensor, so it loses the light this one keeps.
- why: The largest sensor on any action camera sold here, and 240 minutes of recording on one charge.

### Electronics / cameras / lenses
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here argued from ratings and counts, which is the frame that has just been ruled out. What would open this is a maker's own page printing the mount, the maximum aperture, the element construction and the Indian price for a lens that is the best at a use a photographer would name - a portrait prime, a fast standard zoom, a macro.

### Electronics / wearables / smartwatches
- **branch emptyHead** — No product clears the bar
- **branch empty** — The volume sellers are 4.0 from 231,477 (a Fire-Boltt) and 4.3 from 152,327 (a Fastrack at Rs 1,699). At this price they are notification watches with a week of battery and a screen that scratches; nothing here is a watch I would spend my own money on.

### Electronics / wearables / fitness-bands
- **branch gate** — Screen and brightness printed, battery days at typical use, a water rating, and the sensors named.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Xiaomi's own spec sheet for the Smart Band 9 prints the facts this gate asks for - a 1.62-inch AMOLED at 192 x 490 and up to 1200 nits, up to 21 days of typical use on a 233 mAh battery, 5ATM water resistance, and the accelerometer, gyroscope, optical heart rate and ambient light sensors. It cannot be carded yet: Flipkart shows the Band 9 at Rs 2,148 but no listing could be matched to the model to read its rating, and the Mi Band figures already on file (4.2 from 181,086) belong to the line rather than this model. What would open this is the Band 9's own listing with its rating, or a maker price with a marketplace figure beside it.

### Electronics / wearables / rings
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Smart rings barely sell here: the boAt Smart Ring is 3.4 from 290 ratings and the Plus 3.6 from 196, both under the floor. The gate asks for the sensor set, the battery hours and the subscription, because a ring that charges a monthly fee is a different purchase from one that does not. What would open this is an Oura or an Ultrahuman with an Indian listing and a printed subscription term - the products that define the category do not currently sell here with a rating behind them.

### Electronics / audio / earbuds
- **branch gate** — Driver size, ANC depth with the state it was measured in, codec set and battery hours with ANC on.

**Sony WF-1000XM5 earbuds**
- what: Earbuds that cancel the most noise in this branch, measured rather than claimed, with the codecs to keep a high-resolution file intact.
- does: They cut the room down to near silence on a flight, hold eight hours with the cancelling on, and switch between a laptop and a phone without being re-paired. The fit takes a few days to settle, which is the complaint that repeats in the reviews and in the independent test.
- beat: The buyer score and the measurement disagree here, and the measurement wins: Flipkart's crowd scores the Samsung Buds3 Pro higher, 4.5 against 4.2, while SoundGuys measures this one's noise cancelling at 8.7/10 against the Samsung's 7.6. Noise cancelling is the thing earbuds at this price are bought for, so the lower-rated pair is the better product at the job. What it is not: the cheapest, and not the one with the biggest buyer record - 831 ratings is a real sample but a smaller one than the Nothing's 5,396.
- why: The best noise cancelling here: SoundGuys measures 8.7/10 against the Samsung's 7.6.

**Samsung Galaxy Buds3 Pro**
- what: A two-way earbud with a planar tweeter, rated against dust as well as water, and the highest buyer score in the branch.
- does: It plays louder and cleaner at the top end than a single-driver earbud, survives a dusty commute at IP57, and gives six hours with the cancelling on. Calls are its weak point - microphone quality is the complaint that repeats in the reviews.
- beat: It wins the crowd and loses the measurement: 4.5 from 1,379 buyers against the Sony's 4.2 from 831, but SoundGuys measures its noise cancelling at 7.6/10 against the Sony's 8.7. So this is the pair to take if you want the two-way driver, the dust rating and the higher score, and the Sony is the pair to take if cancelling is the job. Two facts a buyer should know: early production units had a quality-control problem serious enough that Samsung suspended deliveries while it reviewed them, and the Silver variant was out of stock on the day of the read.
- why: A two-way planar tweeter, IP57, and the highest buyer score in the branch.

**Nothing Ear (a) earbuds**
- what: The cheap way into LDAC and adaptive noise cancelling, with the biggest buyer record in the branch and a battery that worries its owners.
- does: It does most of what the expensive pairs do for a third of the price: three levels of cancelling, LDAC for high-resolution files, and a small case that charges in ten minutes for ten hours of listening with the cancelling off. The ChatGPT feature is reported to work only with a Nothing or CMF phone, which is worth knowing before buying it for that.
- beat: This is the value end and the card says so plainly. Against the Sony and the Samsung it gives up measured cancelling depth and build, and it keeps the codec set and most of the battery life for Rs 5,999 against Rs 14,240. The reason it is not the lead card is durability: battery failure inside a year is the complaint that repeats across the reviews, with three separate owners reporting it in the text read, and that is a worse fault than a weaker ANC curve. A buyer who wants the cheapest pair that does the job should take this one knowing the risk; a buyer who wants it to last should not.
- why: Five thousand buyers at 4.1 for a third of the price, and a battery that fails inside a year.

### Electronics / audio / headphones
- **branch gate** — Driver size, battery hours with ANC on, and whether the maker prints a measured response.

**Sony WH-1000XM5 headphones**
- what: A 250-gram headphone that prints a measured-style frequency response and runs thirty hours on a charge.
- does: It plays for a long-haul flight without a cable, folds flat into a bag, and takes a three-minute charge for three more hours. Calls are the weak point: microphone quality is the criticism that repeats in the reviews, which matters if the headphones are for meetings.
- beat: It is the only headphone in this branch with a real buyer record on Flipkart, and it clears the floor at 4.5 from 991 - a count just under the comfortable thousand, which is why it is on the face. Sony prints a frequency response, 4 Hz to 40 kHz, which most makers in this market do not, and that is the fact worth having: a maker who publishes a response expects to be measured. What it is not: the cheapest, and not the best for calls.
- why: 250 g, 30 hours a charge, and a frequency response Sony is willing to print.

### Electronics / audio / speakers
- **branch gate** — Driver configuration, printed power in watts and battery hours, with the maker's claim marked as a claim.

**JBL Flip 6 speaker**
- what: A two-way portable speaker with a real tweeter, a printed frequency response and the fewest one-star ratings in the branch.
- does: It plays loud enough for a room or a terrace, survives rain and dust at IP67, runs twelve hours, and pairs with a second JBL for stereo. It is not the lightest or the prettiest; what it is, is the one whose buyers complain least.
- beat: It leads on the evidence rather than on the buyer score: the Marshall scores higher, 4.6 against 4.5, but the Marshall's headline 30-hour battery is a claim SoundGuys measured short, and connection trouble repeats in its reviews. Here the claims hold - a printed response, a printed 20 W, and the lowest one-star share of any audio product read, 5.4 per cent - so the cheaper, lower-scored speaker is the better object. What it is not: a hi-fi speaker. It is a portable that survives a bag.
- why: IP67, 20 W of real output, and the fewest one-star ratings in the branch.

**Marshall Emberton II speaker**
- what: Marshall's 360-degree sound in 0.7 kg, with a 30-hour battery claim that does not survive a measurement.
- does: It fills a room from any side, lasts a long weekend on one charge in practice, and takes rain at IP67. It connects over Bluetooth 5.1, which is the older standard here, and the reviews say the connection drops more than it should.
- beat: It has the highest buyer score in the branch, 4.6 from 1,613, and it does not lead for one reason: the 30-hour figure on the box is a claim, and SoundGuys' own battery test measured short of it. Marshall prints a response and a driver count, which is more than most, but a maker whose headline number fails a measurement does not get the lead card while a cheaper speaker with a printed 20 W and a 12-hour figure that holds is sitting next to it. Buy this one for the sound and the look; do not buy it for the battery.
- why: Marshall's 360-degree sound in 0.7 kg, with a 30-hour claim measured short.

### Electronics / audio / soundbars
- **branch gate** — Driver configuration, printed power, channel count, and whether a measurement exists beyond the spec sheet.

**Sony HT-S2000 soundbar**
- what: A bar that decodes Dolby Atmos and DTS:X and carries its own subwoofer, so there is no second box to place.
- does: It gives a small or medium room real height and rear cues from one 800 mm bar, takes a console and a TV through one eARC port, and needs no separate sub. Owners and the independent verdict agree on the room size it suits, which is the useful fact: it is not a large-room system.
- beat: This branch had nothing carded, and this is the first bar with a live buyer record that clears the floor: 4.4 from 639, and 639 is the whole count on the listing, so it is a thin sample and the count is on the face. What it is not: a bar with a separate subwoofer, and not one for a big room. The card says both.
- why: Dolby Atmos and DTS:X with the subwoofer built into the bar.

### Electronics / chargers-and-cables / charging
- **branch emptyHead** — Not built yet
- **branch empty** — One rule covers the whole drawer: buy the maker's own, and match the spec to the device. A charger: use the one in the box, and if you need a second, the phone maker's own for that model - Samsung's 45 W USB-C for a Galaxy that takes 45 W, Apple's 20 W for an iPhone - at the wattage the phone actually draws. A 25 W phone charges no faster on a 45 W brick, and a 45 W phone on a 25 W brick charges slower than it should. A cable: the one in the box, or a branded one that names the standard and the wattage it carries. Two C-to-C cables that look identical can be limited to 480 Mbps and 3 A, and that is where most slow-charging complaints come from. A power bank: the capacity you will actually carry rather than the biggest number, from a brand whose cells are known - a 20,000 mAh brick that weighs like a paperback stays at home. Third-party GaN adapters earn their place for travel, where one brick replaces three, and only when the listing names the fast-charge standard your phone uses. A charger is not worth researching like an appliance: buy the maker's own and be done.

### Electronics / storage / portable-ssd
- **branch emptyHead** — Searched: only hard disks sold here
- **branch empty** — What comes back as a portable SSD is a spinning disk: WD Elements, WD My Passport and Seagate One Touch are all hard drives. A true portable SSD with a rating and a count in this branch did not come back.

### Electronics / storage / hard-drives
- **alternative Expansion 2 TB portable drive** — Rs 3,332 more for a terabyte less, and what it buys is insurance: 11,900 owners against the WD's 838, and three years of Seagate's clean-room data recovery bundled. Worth it if the drive will hold the only other copy of something you could not bear to lose; otherwise the WD above is the better buy.

**WD Elements 3 TB portable hard drive**
- what: A 3 TB portable hard drive in WD's plain black Elements shell, USB-powered, no software needed to use it.
- does: It is the best value in the branch by a distance: three terabytes for Rs 8,667 works out at Rs 2,889 a terabyte against the Seagate's Rs 6,000, so you get a terabyte more and pay Rs 3,332 less. For the job a portable mechanical drive actually does - a second copy that is not in the same account as the original, in a drawer or at a relative's house - capacity per rupee is the only number that matters, and nothing in this lane beats it. It needs no connection, no subscription and no company's continued goodwill, and it mounts on Windows and Mac without a driver.
- beat: Where it loses: there is no power switch, so the only way to turn it off is to pull the cable, and it spins up every time the laptop wakes if you leave it attached. It is a portable drive, which means it is built to be carried and used, not to sit plugged in as the backup that runs every night - bus-powered drives spin down and sleep, and a desktop drive or a NAS is the right object for that. There is no recovery service bundled: if it fails with the only copy of something on it, that is a specialist bill, where the Seagate in the alternative slot includes three years of exactly that. It has no hardware encryption either, so anything sensitive on it is readable by anyone who plugs it in. Mechanically it is slow next to an SSD, it runs warm under a long copy, and mechanical drives tend to die without warning rather than gracefully. It is not the drive to edit from, and it is not a backup on its own - it is the cheap second copy.
- why: Three terabytes for a photo library, on a drive that needs no software.

### Electronics / storage / nas
- **branch emptyHead** — Searched: only external drives, no NAS units
- **branch empty** — NAS drives come back as external hard disks rather than NAS-rated units; no enclosure or NAS drive with a rating and a count in this branch came back as something to recommend.

### Electronics / watches / mechanical-dress
- **branch gate** — An automatic movement named, a case size printed, and a service route in India.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The Seiko Presage that stood here was the best dress watch at its price, which is the frame that has gone. A dress watch that beats the Submariner in the branch beside it on merit, at a price a reader can check, has not been found: the Reverso Tribute, the Lange 1 and the Patek 5811 are all finer watches, and none of the three publishes an Indian price - JLC prints price on request, Lange and Patek print nothing here. What would open this is a dress watch with a house or authorised-retailer Indian price that beats the Submariner on movement and finishing.

### Electronics / watches / dive-and-sports
- **branch gate** — A depth rating, a bezel that turns one way, and a crystal named.

**Rolex Submariner Date 126610LN, Oystersteel, 41 mm**
- what: The reference mechanical watch: a 300 m diver in steel that is also the one you wear to dinner.
- does: It is the whole of what a mechanical watch has to do in one object - in-house movement held to -2/+2 seconds a day, 70 hours of reserve, 300 m, and a bracelet that takes a desk and a sea wall without being a special-occasion watch.
- beat: The Seiko Prospex that stood here was the best diver at its price, which is the frame that has gone. Above this sit finer watches - the Lange 1 with its 368-part hand-finished calibre, the Patek 5811 in white gold, the Reverso Tribute - and not one of the three publishes an Indian price: JLC prints price on request, Lange and Patek print nothing here. A card cannot quote a number nobody can check, so they are named rather than carded. What the Submariner has is a house price and a boutique you can walk into.
- why: The best mechanical watch here at a published price: 300 m, 70 hours.

### Electronics / watches / daily-quartz
- **branch gate** — A movement named, a sapphire or mineral crystal stated, and a battery or solar line.

**Grand Seiko Grand Seiko Heritage Quartz SBGX265, 37 mm**
- why: 9F62 quartz at plus or minus 10 seconds a year, in a 37 mm sapphire case.

### Electronics / watches / smartwatch-iphone
- **branch gate** — Sensors named with what they measure, battery life in days, and the iPhone it needs.

**Apple Apple Watch Ultra 4, 49 mm titanium**
- why: A 49 mm titanium case rated to 100 m, 50 hours of use, ECG on the wrist.

### Electronics / watches / smartwatch-android
- **branch gate** — Sensors named with what they measure, the battery figure the maker prints, and the Android version it needs.

**Samsung Samsung Galaxy Watch8 Classic, 46 mm**
- why: A rotating bezel over sapphire, 5 ATM and IP68, on 445 mAh.

### Fitness and health at home / home-gym / dumbbells
- **branch gate** — Hex heads that will not roll or mark the floor, on a knurled handle, at a weight you keep lifting.

**Kore Rubber Coated Hex Dumbbells, 10 kg Pair**
- what: A pair of 10 kg fixed dumbbells: cast hex heads in a rubber casing, on a knurled chrome steel handle, with the weight moulded into the head so you can see which one you picked up.
- does: The hex shape stops them rolling across the floor between sets, and the rubber casing is what saves your floor and your neighbours when you put them down, which matters more in a flat than in a gym. Ten kilos a hand is a useful middle: light enough for raises and rows, heavy enough for presses for a good while.
- beat: Fixed dumbbells have no collar to work loose and nothing to adjust, which is why a pair like this outlives most of the gym you buy around it; the rubber is the part that ages, and at home it is not being dropped from overhead. Kore's own site shows 3,000 for this pair today, so Amazon is 101 cheaper. The knurling is fine enough to grip without tearing your palms.
- why: Hex shape stops them rolling between sets; the rubber saves the floor.

### Fitness and health at home / home-gym / resistance-bands
- **branch gate** — Enough resistance, in a form that fits in a flat, to train pulling as well as pushing.

**Strauss Silicone resistance loop bands, set of five levels**
- what: Five silicone loop bands from extra light to extra heavy for Rs 404, for glute work, warm-ups and the rehab exercises a physio hands you.
- does: Loops are a different tool from tubes: they go around the thighs or the ankles and stay there, which is what makes them good for hip work, side steps and the warm-up that stops a knee hurting. Silicone does not smell like latex and does not perish in a hot room, and five levels means you can start at the light one and actually progress.
- beat: A loop gives a fixed length, so the resistance range is narrow and it will not replace a tube for pressing or pulling movements. The lightest two are barely resistance at all for a trained person, and the heaviest can roll up the leg mid-set. Suits anyone doing glute or hip work at home, and anyone who has been given band exercises by a physio; a full home gym needs the tube set above as well.
- why: Loops stay round the thighs on their own, which is what makes them usable.

### Fitness and health at home / home-gym / benches
- **branch gate** — A bench that prints its maximum user weight including the lifter, the pad thickness and the base material.
- **branch emptyHead** — No bench here clears four stars on a real sample
- **branch empty** — The benches with four-figure samples are both rated 3.8 - SLOVIC's seven-position bench from 4,563 ratings and Sporto's S-102 from 1,163 - and the ones that clear four stars are rated by a few hundred people at most (Lifelong 4.4 from 429, Sparnod 4.1 from 56). Boldfit's ProLift prints the two things a bench ought to print, a 250 kg capacity and eight backrest positions on a triangular steel frame, at Rs 4,899, but prints no pad density and carries no rating count anywhere. Pad density is printed by no bench sold in India at any price, so the gate here is answerable and the door is what closes the branch: the market's benches are either cheap and rated low by thousands or decent and rated by hundreds.

### Fitness and health at home / home-gym / bars-and-plates
- **branch gate** — A bar that prints its tensile strength in PSI, its maximum load in kg and a warranty against bending.
- **branch emptyHead** — No bar prints its tensile strength, and no set is rated by a thousand
- **branch empty** — Re-read at the makers on 29 Dec 2026. Kore's own store lists a 26 mm weight-lifting bar at Rs 3,000 and its product record carries no description at all - no tensile strength, no shaft diameter tolerance, no bearing type - so the maker route that was missing is now tried and still empty. YMD's 7 ft bar is 4.3 from 164 ratings, LCARNO's 5 ft 4.5 from 89, Konark's 4.1 from 23, and none of them states bar tensile strength or plate tolerance. That is the one place in a home gym where a wrong number is a broken wrist, so the branch stays closed with both halves of the reason named.

### Fitness and health at home / yoga-and-mats / mats
- **branch gate** — Enough grip and cushion to do floor work on a hard floor, without spending like a studio.

**Boldfit Pro Align 6 mm TPE yoga mat with strap**
- what: A 6 mm mat in TPE with alignment lines printed on it and a strap to roll it up, light enough to carry to a park and thick enough for a knee on a hard floor.
- does: TPE is the material that matters here: it grips a tiled floor when your hands are sweaty and it does not carry the rubber smell that PVC and NBR mats have for the first month. Six millimetres is the useful middle - enough under a knee and a wrist for floor work, thin enough that you do not wobble doing a balance pose, which is what 10 mm and 12 mm mats cost you.
- beat: Where it loses: 6 mm is still thin for kneeling lunges on a concrete floor, and TPE tears at the edges if you drag it rather than roll it. The alignment lines are printed, not embossed, so they wear at the hand and foot spots first. Boldfit prints no buyer rating or count on its own page and its description is boilerplate, so the case rests on the material and the thickness rather than on other people's experience. Suits a home practice or a class you walk to, not a studio that supplies mats.
- why: Grips a tiled floor with sweaty hands, and does not hold a smell.

### Fitness and health at home / yoga-and-mats / blocks
- **branch gate** — A block that prints its maximum load in kg, its dimensions in cm and its foam grade - EVA, and how dense.
- **branch emptyHead** — No block here is rated by a thousand people
- **branch empty** — The yoga blocks in this market are Rs 250 to Rs 550 accessories, and the best samples are HOMEGALLEY's pair with a belt at 674 ratings, Strauss at 379 and GOCART at 285. Nothing reaches four figures, so the branch is closed by the door rather than by the gate: a block either holds your weight on one hand or it does not, and no listing that sells enough of them to be worth trusting has been found.

### Fitness and health at home / yoga-and-mats / straps
- **branch gate** — Reach the parts of a stretch your hands cannot.

**Boldfit Cotton yoga belt and stretching strap, 9 ft, with loop**
- what: A nine-foot cotton strap with a metal loop at Rs 146, for reaching the parts of a stretch your hands cannot.
- does: It does one job and does it: holding a foot in a hamstring stretch, keeping the shoulders open in a doorway stretch, or giving a beginner the reach for a seated forward fold. Cotton grips skin and does not slide, the loop takes a foot or a hand, and nine feet is long enough for a tall man. At Rs 146 it costs less than a mat and does the job a mat cannot do.
- beat: It is a strap - it adds no resistance, so it does nothing for strength, and the metal loop is the part that will eventually rub or bend. Anyone with normal flexibility will use it twice and forget it. Suits a man who is stiff in the hamstrings or shoulders and will not pay for a physio's band.
- why: Holds a foot in a hamstring stretch and keeps the shoulders open.

### Fitness and health at home / recovery / massage-guns
- **branch gate** — Enough stroke to reach a muscle under your own weight, from a maker who will service it.

**AGARO Galaxy Gun Massager, 25 W, 4 heads**
- what: A cordless percussion massager: a 25 W motor driving a piston at up to 3,500 strokes a minute, six speeds, four heads and a 4,000 mAh battery that AGARO rates at about three hours of use from a five-hour charge. It is for the shoulder and lower back that stiffen through a desk day, and for legs the morning after a run.
- does: The point of the tool is that the head keeps its rhythm into a muscle for as long as you hold it there, so the pressure stays even instead of fading the way a hand does after a minute. The four heads change what it can reach: the round one for a broad back, the flat one along the spine, the bullet into the knot beside the shoulder blade, and the fork either side of the spine. Six speeds let you start light on the neck and press harder into the glutes. AGARO does not publish the stroke depth, so judge it by the muscle it reaches rather than by the number on the box.
- beat: It loses on force. Rs 2,109 buys a real brand's gun with a one-year warranty and AGARO's service behind it, not the best gun made: a 25 W motor slows when you lean your weight into it, and the deeper, quieter machines that hold their stroke under load cost three to five times as much. Cost to own is the gun and nothing much else, because the battery is the part that ages and it is covered for the first year.
- why: Keeps its rhythm into a muscle for as long as you hold it there, which is what loosens a knot.

### Fitness and health at home / recovery / massage-chairs
- **branch gate** — A chair that can be serviced where you live, because 60 kg cannot be carried to a service centre.
- **branch emptyHead** — No chair has owners and service in Delhi
- **branch empty** — A full-body chair is the one thing in this group that can genuinely give a desk-bound back an hour back, and India is the wrong market for it right now. The only full-body chair on a major listing with any rating base is a Rs 54,999 zero-gravity unit with 82 ratings, and the cheap chairs are recliners with a vibrating pad in them. A chair weighs 60 kg or more, so it cannot be carried to a service centre: it has to be fixed where it stands. When one has enough owners behind it and names on-site service in Delhi, it goes here.

### Fitness and health at home / recovery / foam-rollers
- **branch gate** — Something that gets into a tight muscle at home, without a massage appointment.

**Fitness Scout Grid foam roller, 33 cm**
- what: A hollow EVA foam roller 33 cm long and 15 cm across, with a grid of raised blocks cut to different depths, for rolling out a back, a calf or a thigh on the floor at home.
- does: The grid is the point. A flat roller presses evenly and the muscle slides away from it; the raised blocks dig in at intervals and the gaps let the tissue sink, which is the difference between a pleasant roll and one that reaches a knot. The 15 cm diameter is the other useful number: it is wide enough to lie on without the roller rolling out from under your spine, and small enough to get under a calf. 33 cm is one thigh or the length of a spine, which is all a home roller needs to be.
- beat: Where it loses: it is foam, and foam softens. The listing says high density and multi-density, which is a description rather than a number, and no roller sold in India prints a density figure in kg per cubic metre, so how long this one stays firm is the one thing this card cannot tell you. The hollow core helps, because a hollow roller keeps its shape better than a solid one under a body's weight, but it is still the part that will give first. The 4.2 is a real sample at 5,706 ratings, which is more than any other roller in this search carries.
- why: The raised blocks dig in where a flat roller slides over a tight quad.

### Fitness and health at home / recovery / compression
- **branch gate** — Compression that states its pressure in millimetres of mercury, worn for a reason rather than a feeling.
- **branch emptyHead** — Compression is a pharmacy purchase, not a shelf pick
- **branch empty** — The compression listings here are unbranded socks and sleeves with no rating counts at all, and the ones that work are graduated 18-21 mmHg garments sold through pharmacies and physios rather than marketplaces. A card would send him to a listing with no evidence behind it. What would earn the place is a named graduated-compression brand with a real count and a stated mmHg.

### Food and pantry / honey / manuka-umf-or-mgo
- **branch gate** — A grade with real antibacterial activity behind it, from a brand the honey association lists.
- **branch desc** — The grade is the whole product here, and a grade is only worth reading if the brand is licensed to use the mark. The association publishes its licensee list, and this card carries the licence number it found there rather than the number on the jar alone. It also carries the conversion, because readers compare UMF and MGO as if they were two products: UMF 10+ is MGO 263+, and the same honey gets sold under either figure.
- **alternative Manuka Honey UMF 10+ MGO 263+ 500 g** — Same UMF 10+ grade and the same MGO number, in a 500 g jar at roughly half the price per gram.

**Manuka Health Raw Manuka Honey, UMF 10+, MGO 263+**
- what: Raw, unpasteurised Manuka honey from New Zealand, certified UMF 10+ and MGO 263+.
- does: That grade is the first with real antibacterial activity, so a teaspoon does what you bought it for, and both numbers are printed on the jar.
- beat: What the jar promises is specific and printed on it: UMF 10+ and MGO 263+, a licensed grade rather than a marketing word, with 8,038 buyers at 4.8 behind it and the brand on the association licensee list. What it does not promise is a high grade: this sits at the lower end of the certified scale, so it is a daily spoon rather than the high-MGO jar sold for a sore throat.
- why: The grade is the point: measured antibacterial activity, not just a honey label.

### Food and pantry / honey / raw-and-unprocessed
- **branch gate** — Honey that was never heated past the hive, from a named forest or flower.
- **branch desc** — Raw honey is the part of this aisle where the claim and the proof separate. The jar in this branch is harvested from forest, unheated and unfiltered, and the maker says every batch is NMR tested in Germany, which is the test that catches the syrup adulteration Indian honey is known for. What the maker does not do is name the laboratory or publish a report, so the card says that too: the claim is a claim until the batch report is in your hands, and an FSSAI licence is not a substitute, because the 2020 CSE investigation bought honey on Indian shelves with licences and found most of it adulterated.

**DADEV NMR Tested Raw Forest Honey, 250 g glass jar**
- what: Raw, unheated forest honey in a 250 g glass jar. Multi-floral rather than single-source: the bees work whatever is flowering in the forest, so the honey is darker and stronger than a mono-floral jar and it changes with the season.
- does: Raw means it has not been heated or fine-filtered, so pollen and enzymes stay in and the honey crystallises in winter, which is normal rather than a fault. The maker ships an NMR test report with the batch, and after the CSE investigation found 77 per cent of the honey it bought was adulterated, a test report is the whole point rather than marketing.
- beat: At Rs 1,032 a kilo it is the expensive way to buy honey, and it will not taste the same twice, because it is a forest harvest and not a formula. Crystallisation puts people off; stand the jar in warm water and it goes liquid again. The purity claim is the part to hold at arms length: the maker says every batch is NMR tested in Germany and publishes neither the laboratory nor a report, so the strongest evidence behind this jar is a test you cannot read. Suits someone who eats honey by the spoon or in warm water rather than baking with it.
- why: Unheated and unfiltered, so the pollen stays in and it crystallises like real honey.

### Food and pantry / honey / single-origin-floral
- **branch gate** — One flower and one region, so the jar tastes of that flower and nothing else.
- **branch desc** — A single-origin claim is worth what the jar prints beside it: the flower, the region it was gathered in, and the season. This one names the litchi blossom, Bihar and West Bengal, and the annual flowering window, and it is monofloral rather than a blend with litchi essence, which the maker says in terms. The purity claim is NMR testing on every batch with no laboratory named and no report published, so the card calls it a claim. It is the only jar in this branch so far; the second candidate, a jamun honey that names its region and its March and April harvest, was held because one of its published reviews is a machine-written review pasted in whole, and a store that prints that has not earned a rating on a card.
- **branch emptyHead** — Single-origin honey is rated in the dozens
- **branch empty** — Single-origin Indian honey is sold by small producers and rated in small numbers: Bonphool's lychee, mustard and eucalyptus set is 4.5 with 64 ratings, ORGBLENDZ eucalyptus 4.2 with 47, and the best-rated single-origin jar on the site, BEQVILLE's NMR-tested honey, has 386. None has the buyers behind it to stand on, so the branch stays empty rather than sending you to a jar nobody has opened.

**Shuddhta Organic Litchi Blossom Honey, raw and monofloral, 500 g**
- what: A raw monofloral litchi honey from litchi orchards in Bihar and West Bengal, in a 500 g jar, at about Rs 1,030 a kilo.
- does: Monofloral means the bees worked the litchi flowering and little else, so the jar tastes of one flower rather than of whatever the season offered, and it is pale and mild rather than dark and malty. Cold filtering takes out wax and debris without heating the honey, so the pollen stays in and it will crystallise in winter, which is normal. The four jar sizes make it cheap to try: a 50 g jar costs Rs 74.
- beat: Where it loses: no laboratory is named for the NMR testing and no batch report is published, so the purity claim is a claim, and the page prints no moisture figure, which is the number that decides whether honey keeps. The reviews are the maker own, on the maker own store, and several of them share the same phrasing, so 59 is a small sample rather than a market. What it does have is the thing a single-origin jar needs: a named flower and a named region, in writing, on the page.
- why: Bees worked the litchi flowering and little else, so it tastes of one flower.

### Food and pantry / honey / everyday-blended
- **branch gate** — A blend that is honest about what is in it, at a price you can stir into tea twice a day.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here, Saffola Honey Active, rested on a 2020 adulteration test rather than on the honey in the jar, and a blended honey cannot be the best of anything when the raw and single-origin branches are two doors away. What would open this is a blended or everyday honey that prints its own NMR results and where the nectar came from, at a price a household would pay for a kilo.

### Food and pantry / honey / infused
- **branch gate** — Honey with something steeped in it that you can taste, not a flavour name printed on a label.
- **branch emptyHead** — No infused jar has both a printed infusion and a buyer base
- **branch empty** — Infused honey fails the same way soft luggage does, on two facts at once. The listings that carry a real buyer count on Flipkart are tulsi and ginger jars rated 4.1 from 76, 4.1 from 57 and 3.4 from 5, all under the shelf bar, and none of them prints how much of the infusion is in the jar, which is the number that would tell you whether you are buying honey with ginger in it or honey with a flavour name on the label. The house stores that do print their ingredients have no review base at all, and the one that prints composition and a count together, Indigenous Honey, publishes a machine-written review in its own list. So the branch stays empty. It fills the day a maker prints the grams of infusion per jar beside a real sample.

### Food and pantry / oils-and-ghee / cold-pressed
- **branch gate** — Pressed without heat or solvent, in a bottle that says so and names what was pressed.

**Indus Valley Bio Organic Extra Virgin Coconut Oil, cold pressed, 350 ml**
- what: Extra virgin coconut oil, cold pressed and unrefined, in a 350 ml jar. The same oil does the cooking, the skin and the hair.
- does: Cold pressing keeps the coconut taste and the lauric acid that heat and solvent refining take out, so it behaves like coconut oil should - solid below about 24 degrees, liquid above, and it smells of coconut rather than of nothing.
- beat: It wins on being genuinely unrefined and on the rating base behind it: 17,401 ratings at 4.3, and a jar that is extra virgin rather than 'pure' refined coconut oil. Where it loses is smoke point - unrefined oil smokes lower than refined, so it is not the fat for a hot deep fry - and the price per litre is roughly double a refined coconut oil. Cost to own: about Rs 500 a jar, and a household using it daily goes through three or four a year. Suits south Indian cooking, skin and hair; for deep frying, a refined oil is the right tool.
- why: Cold pressing keeps the coconut taste and the lauric acid that refining takes out.

### Food and pantry / oils-and-ghee / refined
- **branch gate** — A neutral oil for frying that says what it was refined from and how hot it can go.

**Saffola Active Rice Bran and Soyabean Blended Oil, 4 x 0.84 kg**
- what: A refined blend of rice bran and soyabean oil in four one-litre pouches. Rice bran carries oryzanol and a good fatty acid profile; blending it with soyabean brings the cost down.
- does: It is a neutral, high-smoke-point oil for everyday Indian cooking - frying, tadka, baking - at about Rs 178 a litre. The blend is the point: rice bran alone is expensive, and soyabean alone is thin.
- beat: It wins on price and on the rating base: 1,05,973 ratings at 4.4, and cheaper per litre than any cold-pressed oil here. Where it loses is on processing - refining strips the minor compounds a cold-pressed oil keeps - and it is a blend, so you cannot say what the ratio is from the pack. Cost to own: Rs 178 a litre and nothing else to buy, so a family's yearly bill is the number of litres it gets through and not a figure the maker prints. Suits everyday frying and baking; for a finishing oil or a cold-pressed cooking fat, take the coconut oil in this category.
- why: A neutral oil that takes high heat without smoking, which is what frying and a tadka need.

### Food and pantry / oils-and-ghee / extra-virgin-olive
- **branch gate** — First-press olive oil, unrefined, bought to use raw rather than to fry in.
- **branch emptyHead** — The harvest date is printed at one maker; the owners are not
- **branch empty** — Re-read on 29 Dec 2026, this time at a maker rather than the two that were dead. borgesindia.com and colavita.in still do not resolve, but Jaypore Olives' own store prints what this branch said nobody prints: the current batch is the produce of HARVEST-SEPTEMBER 2026, with cold extraction, Rajasthan-grown polycultivar olives and 0.28% free fatty acid as oleic acid, at Rs 500 for 250 ml, Rs 1,000 for 500 ml and Rs 2,000 for a litre. The branch is carded on that. What is still missing is owners: the store prints no rating at all.

**Jaypore Olives Extra virgin olive oil, first press, 500 ml**
- what: A first-press extra virgin from olives grown in Rajasthan, with the month it was picked printed on the record, at Rs 1,000 for 500 ml.
- does: A harvest date is the one fact that tells you whether an extra virgin is this season's or last year's, and it is what the price difference between a Rs 900 litre and a Rs 2,400 litre actually buys. September 2026 is the current batch, so the fruit is months old rather than a year, and 0.28% free fatty acid is a fresh-oil number - under 0.8% is the legal ceiling for extra virgin and good oils run 0.2 to 0.3.
- beat: No rating count anywhere, so nothing here rests on other buyers. It is a single-estate Indian oil rather than a Mediterranean one, which means the flavour is its own thing and not the reference point a Tuscan or a Greek oil would be. Buy the 250 ml first if you have not tasted it.
- why: A harvest date on the bottle, which is the one fact that matters for an extra virgin.

### Food and pantry / oils-and-ghee / a2-ghee
- **branch gate** — A single-breed A2 ghee, churned from curd, in a jar you will finish before it turns.

**Anveshan Bilona-Churned A2 Desi Cow Ghee, mason jar, 750 ml**
- what: Ghee from Hallikar cows, made the long way: milk set to curd, curd churned to butter, butter simmered down. Hallikar is a single Karnataka draught breed, so the jar is one breed's milk rather than a blend of whatever the collection route brought in that morning. Anveshan's own page names the breed and the state, and the jar carries the net weight and FSSAI number.
- does: The curd route is what you taste. Butter churned from cultured curd carries a faint tang and a caramel smell that cream-separated ghee does not have, and the ghee sets grainy rather than smooth. It also means a lower yield from the same milk, which is most of why the jar costs what it does. For someone who eats ghee with a spoon over dal or on a hot roti, that aroma is the whole point; for someone using it as frying fat, it is money burned.
- beat: Where it loses is on price and on proof. At Rs 1,336 for 750 ml it works out to about Rs 1,780 a litre, roughly twice a supermarket tin, and the A2 claim rests on the brand's word, because no breed test travels with the jar. The mason jar is also a jar you spoon from, not a tin you can put on a flame. Cost to own: Rs 1,780 a litre, and how long a jar lasts follows the spoon you use rather than any serving the maker prints. Suits a household that treats ghee as a finish, not a cooking medium; if you fry in it, buy a plain tin and spend the difference on the good stuff for the table.
- why: Churned from cultured curd, not cream, which is why it tastes tangy, not flat.

### Food and pantry / dry-fruits-and-nuts / dry-fruits-and-nuts-whole
- **branch gate** — Whole nuts with the origin printed on the pack, in a resealable pouch that keeps them from going soft.

**Happilo Essentials Californian Almonds, 1 kg**
- what: A one-kilo resealable pouch of raw Californian almonds. Nothing is done to them: no roasting, no salt, no oil.
- does: It is the cheapest reliable way to keep almonds in the house, and the resealable pouch is what keeps them from going soft - almonds are mostly fat, and fat goes rancid once air gets in. A kilo at this price is about Rs 109 per 100 g.
- beat: It wins on turnover and price: 2,10,683 ratings at 4.3, the largest base of any nut here, which matters for a product where freshness is the whole quality question - a fast-moving pouch is a fresher pouch. Where it loses is to Farmley if you care about the sourcing story, and to a local dry-fruit shop where you can smell the batch before buying. Cost to own: the kilo price and nothing else to buy; a handful a day is a habit, so the yearly figure is yours to work out from the kilo. Suits a household that eats almonds daily; if you buy slowly, take a 500 g pack so the last handful is still crisp.
- why: Keeps almonds in the house without them going soft, in a resealable pouch that actually closes.

### Food and pantry / dry-fruits-and-nuts / roasted-and-salted
- **branch gate** — Roasted and salted rather than fried and flavoured, with the grade and the weight on the pack.

**Wonderland Foods Roasted and Salted Jumbo Pistachios, 500 g jar**
- what: Jumbo pistachios, roasted and salted, in a clear 500 g jar. The jumbo grade is the large shell - more nut per crack.
- does: The roasting is what you are buying: a pistachio roasted in oil and salted tastes of more than a raw one, and the jar keeps them crisp in a way a pouch does not. Jumbo grade also means fewer closed shells in the handful.
- beat: It wins on the jar and on grade - a clear jar with a lid that reseals is the right container for a nut you eat a few of at a time, and jumbo pistachios are the ones worth paying for. Where it loses is salt: roasted and salted means you cannot control it, and for anyone watching sodium the raw pistachio is the better buy. Cost to own: Rs 1,409 for 500 g is about Rs 282 per 100 g, and a jar lasts a month or two depending on the household. Suits a household that eats nuts as a snack; for cooking or for a low-salt diet, buy raw.
- why: Roasted in oil and salted, which is why they taste of more than a raw pistachio does.

### Food and pantry / dry-fruits-and-nuts / seeds
- **branch gate** — Seeds in a pack small enough to finish before they go stale, with the type and the weight printed.

**Farmley Premium Chia Seeds, 200 g**
- what: Raw chia seeds in a 200 g pouch. Chia is the seed that gels: soaked in water or curd it swells into a soft pudding, which is why it works as a fibre supplement people will actually swallow.
- does: Two tablespoons carry around 8 g of fibre and 4 g of omega-3 plant fat, and the gel keeps you full - the useful part for anyone trying to eat less at the next meal. It needs no cooking.
- beat: It wins on what is in the bag and on price per gram: whole chia seed, nothing else in it, about Rs 70 per 100 g (4.4 from 77,211 ratings). Where it loses is to a mixed-seed blend if you want variety, and to flax if you want lignans - chia's fibre is mostly insoluble, which some stomachs handle badly at first. Cost to own: the 200 g price, with two tablespoons a day a habit rather than a serving the pack prints. Suits anyone adding fibre to a diet; start with one tablespoon and build up, or it will bloat you.
- why: Two tablespoons carry the fibre and plant fat that keep you full until lunch.

### Food and pantry / dry-fruits-and-nuts / trail-mixes
- **branch gate** — A mix where the fruit is not just sugar and the nuts are still crisp, in a portion you can carry.

**Farmley Trail Mix, dried fruit and seed combo, 3 x 200 g**
- what: Three 200 g pouches - a nut and dried fruit trail mix, a berry mix and a seed mix - sold as one box. It is the desk-drawer version of a trail mix rather than a single blend.
- does: It gives you the three things people actually snack on separately, in portioned pouches, without the salt and oil of a roasted mix. The seed pouch is the useful one: pumpkin and sunflower seeds are the cheapest protein and magnesium in the nut aisle.
- beat: It wins on being unsalted and portioned, and on having the only trail mix in the branch with a real rating base over a thousand at 4.3. Where it loses is price per gram against buying one nut in bulk, and the berry mix is the weakest of the three - dried fruit is mostly sugar. Cost to own: Rs 698 for 600 g, roughly Rs 116 per 100 g, and a box lasts a month at a pouch a week. Suits a desk or a gym bag; a household that eats nuts daily should buy a kilo of almonds instead.
- why: Nuts, seeds and dried fruit in portioned pouches, without a shop mix's salt.

### Food and pantry / spices-and-masalas / spices-and-masalas-whole
- **branch gate** — Whole spice, one spice and not a blend, in a jar that seals against the air.
- **branch emptyHead** — Only pouches clear the door
- **branch empty** — Checked at Flipkart on 29 Dec 2026. The gate wants a whole spice in a jar that seals against the air, and the aisle splits against it: whole cumin in a pouch clears the door - KESARCO 500 g at Rs 245, 4.3 from 1,967 ratings, sold by NutsDelish, FSSAI 10021061000023 - but the listing's own Container Type is Pouch. zoff's 500 g at 4.3 from 1,403 is a pouch too, and its gallery is the 100 g pack plus another seller's hing pouch, so there is no frame of it either. The one jar pack in this aisle is Avlokan's jeera jar at 4.2 from 103 ratings. Cloves peak at 629 ratings (Eatoriyumm) and green cardamom at 256 and under four stars. Granic Farms' cumin, the card that stood here, is still out of stock at Delhi on both sizes.

### Food and pantry / spices-and-masalas / ground
- **branch gate** — Ground spice that smells citrusy when you open it, with nothing added for colour.

**Tata Sampann Coriander Powder (Dhaniya), 200 g**
- what: Ground coriander in a 200 g pouch, from Tata's spice line, with no added colour on the label.
- does: It is the base note of most Indian gravies, and a fresh ground coriander smells citrusy rather than dusty. Buying it in a small pack is the point: ground spice loses its oils within a few months of opening.
- beat: It wins on price and on being honest about additives - no colour, Rs 40 per 100 g - and it is the only ground coriander with a count over a thousand. Where it loses is to grinding whole seed at home, which is better within a week of doing it, and its rating count is modest. Cost to own: Rs 80 for 200 g, with no replacement interval printed, so the yearly bill follows how fast the kitchen uses it. Suits a kitchen that cooks gravy twice a week; if you cook daily, a 500 g pack is better value.
- why: A fresh ground coriander smells citrusy rather than dusty, which is the difference in a gravy.

### Food and pantry / spices-and-masalas / blends
- **branch gate** — A masala whose ingredient list is printed in order, so you know what you are mostly buying.
- **branch emptyHead** — No blend is rated in real numbers
- **branch empty** — Checked at Flipkart on 29 Dec 2026. No blend in this aisle has a thousand ratings: the best is Tata Sampann's Kitchen King, 100 g at Rs 90, 4.3 from 547 ratings, and MDH's Kitchen King is 4.3 from 375. Everest's garam masala shows why a grid tile cannot be trusted here - the tile read 4.5 from 914 and the listing it opens reads 4.3 from 58, because the same product is sold by several sellers and the tile's number belongs to whichever one it showed. A blend is the wrong thing to buy on a thin base anyway: the spice mix is the one place where a bad batch hides behind a brand name.

### Food and pantry / spices-and-masalas / organic
- **branch gate** — Organic spice that carries the certification number, not just the word on the front of the pack.
- **branch emptyHead** — The makers print the word organic and not the certification number
- **branch empty** — Checked at the makers on 29 Dec. Conscious Food's own store, 98 products, sells haldi and jeera and dhania with descriptions that say "our turmeric is organic and iron-pounded" and nothing else - no certification body, no licence number, no Jaivik Bharat mark in the record. This branch's gate asks for the certification number precisely because "organic" on a pack is a claim and a number is a fact. The marketplace counts are thin as well - Two Brothers Lakadong turmeric is 4.4 from 764 - but the gate is what closes it, and now it closes at the source rather than at the listing. What would fill it: a spice whose own product record prints its NPOP or Jaivik Bharat certification number and the body that issued it.

### Food and pantry / tea / leaf-tea
- **branch gate** — Leaf tea with a garden or a region named, in a pack that keeps it away from air.

**Tata Tea Gold Tea, 1 kg vacuum pack**
- what: A one-kilo vacuum pack of Tata Tea Gold, the Assam CTC blend most Indian kitchens boil with milk and sugar. The pack carries the leaf grade and the vacuum seal that keeps it from going flat.
- does: It makes a strong, malty cup that stands up to milk and to boiling, which is the test for an everyday chai tea. The vacuum pack is the part that matters more than the brand: tea loses its aroma to air faster than almost anything else in the kitchen.
- beat: It wins on the score and on the rating base - 4.5 with 1,48,514 ratings is the highest-scoring tea here, and at Rs 72 per 100 g it is cheap for a vacuum-packed kilo. Where it loses is to a single-estate orthodox leaf if you drink tea without milk, where the CTC granular style tastes harsh, and to a smaller pack if you drink two cups a day rather than ten. Cost to own: the kilo price; how long it lasts is the household's drinking rate, which no pack prints. Suits milk chai in quantity; for black or green tea, take a leaf tea instead.
- why: Malty enough to stand up to milk and a hard boil, which is the test for everyday chai.

### Food and pantry / tea / green-and-herbal
- **branch gate** — Tea that names what is in it and comes sealed, so it does not taste of hay.

**Organic India Tulsi Sweet Lemon Green Tea, 4 x 25 tea bags**
- what: Green tea with tulsi and lemon, four boxes of 25 bags. Tulsi is the adaptogen Indian households already use; here it is blended with green tea rather than sold as a herbal infusion on its own.
- does: It gives you a green tea that tastes of something - lemon and tulsi cover the grassiness that puts people off green tea - and it still carries the catechins. The organic certification is the part that matters for a leaf you steep rather than rinse.
- beat: It wins on taste and on certification: 24,004 ratings at 4.4, certified organic, and at about Rs 6 a bag it is cheaper per cup than a Lipton box. Where it loses is caffeine - it is a green tea, not a caffeine-free herbal - and to a plain green tea if you want the leaf to taste of tea rather than of tulsi and lemon. Cost to own: Rs 627 for 100 bags, which is Rs 6.27 a bag, and a cup a day is a habit rather than a printed serving. Suits an evening cup for someone who does not like plain green tea; for caffeine-free, take a pure tulsi infusion instead.
- why: Lemon and tulsi cover the grassiness that puts people off green tea.

### Food and pantry / coffee / whole-bean
- **branch gate** — A single estate sold as beans, with the roast date or the roast-to-order promise printed.

**Blue Tokai Attikan Estate, medium-dark roast, washed, 250 g - whole beans or ground to order**
- what: A single-estate washed Arabica from the Biligiri hills in Karnataka, roasted medium-dark and ground to whichever brewer you own, at Rs 700 for 250 g.
- does: This is the safest first bag of good coffee in India. Medium-dark washes out the sourness that puts people off light roasts, so it drinks well as a milk coffee and still tastes of something black: cocoa, a bit of dried fruit, a long finish. It is forgiving of a bad grind and a bad ratio, which matters more than any tasting note when you are learning.
- beat: Where it loses: it is a single estate at Rs 280 per 100 g, so a supermarket filter powder at a fraction of that will feel like better value on a Monday morning, and there is no chicory here - the body a traditional 80:20 blend gives is missing by design. Blue Tokai's page prints 4.5 from 67 reviews, a real sample but a small one, so the case for the card rests on the estate and the roast rather than on the count. Suits someone who already owns a filter or a pour-over and wants to taste what one estate does.
- why: Medium-dark takes out the sourness that makes people give up on black coffee.

**Devan's Monsooned Malabar Arabica AA, medium roast, 250 g - whole beans or ground**
- what: Monsooned Malabar is the one Indian coffee with no twin anywhere else. Green beans are exposed to monsoon wind and moisture for weeks before roasting; they swell, lose their acidity and turn pale gold. Devan's has been doing it in Bangalore since 1978 and sells this as Arabica AA, medium roasted, whole bean or ground to any of ten brew methods.
- does: It tastes like almost nothing else: wood, a little spice, damp cellar, dark chocolate, and almost no acidity. That low acid is why it suits people whose stomach objects to coffee, and why it makes a heavy, syrupy cup that stands up to milk and to South Indian filter. If you have only ever had Nescafe and Bru, this is the widest gap in flavour you can buy for the money.
- beat: Where it loses: it is not fresh-fruit coffee and nobody would call it bright - monsooning is a deliberately aged, mellowed taste and specialty drinkers sometimes find it flat. No chicory means less body than the 80:20 blend a South Indian filter drinker expects. At Rs 550 for 250 g it is Rs 220 per 100 g, and the roaster publishes no buyer record, so this rests on their spec. Suits someone who drinks filter coffee every morning and wants a lower-acid cup.
- why: Wood, spice, damp cellar, dark chocolate, and almost no acidity.

**Subko VLGE Paderu, Lot SV09, Gurram hand washed, medium roast, 250 g**
- what: A single lot from the Araku valley belt in Andhra Pradesh, grown by tribal smallholders and pulped by hand, roasted medium by Subko in Mumbai. Lot-numbered, so the exact coffee changes as lots sell out; what stays constant is the style: clean, sweet, lightly fruity.
- does: The cupper's notes are honey and walnuts with a heavy body, and that is what you get: sweet, nutty, low on the sourness people fear from specialty coffee, and thick enough to hold up in milk without disappearing. Subko is the roaster most responsible for the current Indian specialty wave and this lot is their everyday drinker rather than their showpiece.
- beat: At Rs 895 for 250 g it is the dearest here by weight, Rs 358 per 100 g, and the lot you taste in March will not be the lot in July. Suits someone who wants the best cup rather than the cheapest, and who is happy to grind for a pour-over or an espresso machine. Subko publishes no buyer record for a single lot, so this card rests on their lot notes rather than on other people's ratings.
- why: Sweet and nutty with a heavy body, low on the acid, from a single hand-washed lot.

### Food and pantry / coffee / ground-coffee
- **branch gate** — Ground for the way you brew it, with the freshness stated by the roaster.

**Third Wave Speciality Single Origin, Chikmagalur, ground or whole bean, 250 g**
- what: A Chikmagalur single origin from the café chain that made specialty coffee normal in Indian cities, roasted medium to medium-light and sold whole bean or ground coarse, medium or fine.
- does: Brighter and more citric than the Attikan, with the sweetness that Chikmagalur beans are known for. It is the pick if you already know you like a lighter roast, or if you drink your coffee black and want to taste the fruit instead of the roast.
- beat: Light roasts punish sloppy brewing: too little coffee and it turns sour, too much and it turns bitter. At Rs 665 for 250 g it sits between the supermarket and the top lots. Suits a pour-over or AeroPress drinker who wants to taste a region rather than a brand. Third Wave publishes no buyer record for this coffee, so the card rests on their roast notes rather than on a rating count.
- why: Brighter and more citric than the Attikan, with the sweetness Chikmagalur beans are known for.

**Araku Signature, medium roast, ground to your method, 250 g**
- what: Araku's house blend, part washed and part natural, roasted medium and sold ground to five settings, from very fine for South Indian filter to coarse for a French press. This is the branch for anyone without a grinder.
- does: Its flavour opens with chocolate, green pepper and cherry, then a fine-tea aroma in the finish, which is a more interesting cup than any supermarket ground coffee at the price. Buying it pre-ground is the compromise: it stales faster than beans, so buy the 250 g and finish it in a month.
- beat: The 4.0 is the honest number, and the complaints are about bitterness when it is brewed too strong or in a machine set for a milder coffee; ground fine and used in a filter it is fine. Suits a filter or French press drinker who wants one bag that tastes of somewhere. If you own a grinder, the whole-bean Attikan above is the better buy.
- why: Opens with chocolate, green pepper and cherry, then a fine-tea finish that stays after the cup.

### Food and pantry / coffee / coffee-instant
- **branch gate** — Freeze dried rather than spray dried, so it tastes of coffee and not of the tin.

**Toffee Coffee Roasters Colombia and Brazil Speciality instant coffee, pack of 2 x 100 g**
- what: A two-jar pack of freeze-dried instant coffee from Toffee Coffee Roasters, a Bangalore roaster: one 100 g jar of Colombian arabica and one of Brazilian. Spoon, stir, done - no grinder, no filter, no machine. The two jars let you taste the difference the origin makes, and the Brazilian is the one for milk.
- does: It is the cheapest instant in this branch per 100 g: Rs 410 against Rs 591 for the Rage jar, and it comes from a roaster rather than a flavour house, so the coffee underneath the convenience is a real lot rather than a blend bulked out with robusta. The Brazil jar is chocolate and nuts, the safe end of coffee and the right one for milk; the Colombia jar is the brighter of the two and better black.
- beat: What it gives up is everything that makes a bean worth buying: no crema, no aroma off a grind, and none of the fruit or acidity a freshly roasted single estate has. It is a good instant, not a substitute for the whole-bean cards above. Know what it is not: sold one jar at a time. This pid only sells the pair, so the entry price is Rs 820 for 200 g rather than Rs 410 for the one jar you might have wanted, and at two grams a cup that is a hundred cups before you are through. Buy it if you want a proper roaster's coffee at a desk with a kettle and you will drink both jars.
- why: Instant that tastes of the bean rather than of burnt sugar, from a roaster.

**Rage Coffee Sparky Orange flavoured instant coffee, 100 g jar**
- what: Freeze-dried arabica instant with orange flavouring, in a glass jar, from a Delhi brand that sells flavoured instant as its main line. The label states 100 g and the jar is the one shown.
- does: What it does that the Toffee jar cannot: the orange is a real flavour rather than a hint, and over ice with cold milk it stays bright instead of turning artificial. That is the whole case for it, and it is a good one if iced coffee is what you actually drink.
- beat: The gap is the problem. At Rs 591 for 100 g it is Rs 591 per 100 g against Rs 410 for the Toffee jar - double the money for the same weight - and the difference buys flavouring, not better coffee; the bean underneath is a plain arabica. It is a one-note jar too: the orange dominates, so it does not work black and it is not the one to buy if you want to taste the coffee. Worth it only when the orange is the thing you are buying.
- why: A real orange flavour rather than a hint, which is what makes it work over ice.

### Food and pantry / coffee / cold-brew
- **branch gate** — Coarse ground for cold water, brewed slow and low.

**Sleepy Owl Cold brew packs, original blend, 5 packs of 50 g**
- what: Coarse-ground coffee in paper bags, five to a box. Drop a bag in a litre of cold water, leave it in the fridge overnight, pull the bag out and you have cold brew concentrate for about three glasses.
- does: Cold water pulls the chocolate and the sweetness out of a bean and leaves most of the acidity and bitterness behind, so cold brew tastes smoother than the same coffee brewed hot. Doing it with bags means no filtering, no grit and no special kit.
- beat: It costs about Rs 47 a glass against Rs 250 for the same drink at a café, but it is a concentrate: undiluted it is strong, and it is best over ice with milk. Suits a household that already buys cold coffee in cartons and wants it without the sugar.
- why: Cold water pulls the chocolate out and leaves the bitterness behind.

### Food and pantry / coffee / decaf
- **branch gate** — Caffeine actually removed, and a taste left worth drinking.

**Sleepy Owl Decaf instant coffee, 100% Arabica, 100 g**
- what: Instant decaf made from Arabica, freeze dried into granules and sold in a 100 g jar. The caffeine is removed from the green bean before roasting.
- does: Decaf is for the 9 pm cup that would otherwise cost you the night, and freeze-dried instant is the version that needs no grinder and no machine: a spoon, hot water or hot milk, done. Decaffeinating the green bean before roasting keeps more of the coffee's aroma than stripping it afterwards.
- beat: Decaf always tastes a little flatter than the same coffee with caffeine; expect a soft, slightly sweet cup rather than a vivid one. At Rs 549 per 100 g it is the cheapest way to keep drinking coffee after dinner. Suits anyone told to cut caffeine by a doctor, or a household where one person is pregnant.
- why: For the 9 pm cup, freeze-dried so it still tastes of coffee.

### Furniture / sofas / three-seater-fabric

**IKEA HYLTARP three-seat sofa, washable Hallarp cover**
- what: A three-seat sofa that prints its frame's composition, its foam densities and a ten-year structural warranty.
- does: It answers the three questions a sofa buyer cannot test in a shop - what the frame is made of, how dense the seat foam is, and how long the maker stands behind the structure - and the cover comes off to wash.
- beat: The sofa that stood here printed its dimensions and a warranty and nothing about its frame. Above this sit the makers who build a kiln-dried hardwood frame with hand-tied springs - Natuzzi among them, sold in India through franchisees with prices on request - and not one prints a number a reader can check. What IKEA prints is the frame's composition, the seat foam at 35 kg/cu.m. and a ten-year warranty, which no card in this category came near.
- why: Ten years of frame warranty, 35 kg foam and a cover that washes.

### Furniture / sofas / leather
- **branch gate** — Genuine leather named, the foam density printed, the frame wood named and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The Hudson printed 40 density foam and a solid sal wood frame, and no leather split at all - the one fact that decides what a leather sofa is. What would open this is a sofa that names the hide's grade and its tannery. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Duraster Chesterfield three seater, Rs 1,10,890** — genuine leather with 40 DNS high-resilience foam, solid wood legs and 75 kg printed, but the page carries no warranty term at all, so the one fact this category tests for after the foam is missing.
- **rejected: Wooden Street Milano three seater, Rs 1,82,549** — 100% genuine top-grain leather on a solid wood frame, but no foam density printed anywhere and only 12 months of warranty.
- **rejected: Urban Ladder Weston three seater, Rs 90,999** — Italian leather and 36 months warranty, but the page prints neither the foam density nor the frame wood.
- **rejected: Pepperfry Castle leather three seater, Rs 60,999** — a 36-month warranty and leather, but no foam density and no frame material printed, so it cannot be compared on the fact that decides a sofa.

### Furniture / sofas / sofa-cum-bed
- **branch gate** — The foam density printed, the frame wood named and a warranty term, since this is a sofa and a bed in one.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. IKEA's FRIHETEN is the closest thing sold here to a sofa bed that prints its facts - Rs 54,990, a solid wood frame, 30 kg/cu.m. foam and a ten-year warranty - and it names no mechanism at all, which is the part that fails on every sofa bed. What would open this is a sofa bed that prints the mechanism's maker and its cycle rating, at a price sold here.
- **rejected: Wakefit Flipper three seater, about Rs 14,487** — 32 density foam and 5 years of warranty printed, but no frame material anywhere, and the product page would not serve so nothing else could be read.
- **rejected: Pepperfry Imperial fabric convertible, Rs 62,699** — a 24-month warranty and 4.5 from 23 ratings, but no foam density and no frame material printed, so it fails both facts this branch tests.
- **rejected: Wooden Street folding sofa cum beds** — the range page describes charcoal-infused high-resilience foam and a sheesham frame as the line's approach but prints no density figure per product, so no single listing can be compared on it.

### Furniture / sofas / recliner
- **branch gate** — The upholstery weight, the mechanism named, and a warranty that names the frame and the mechanism.
- **branch desc** — The test is the upholstery weight, the mechanism by name and a warranty split by part, because the frame and mechanism outlive the fabric on a recliner.
- **rejected: Wooden Street Blacksburg Luxe electric recliner (Rs 84,999)** — ErgoWave motorised recline, zero-wall, 33D and 28D foam, solid wood frame with no MDF or plywood. No upholstery weight is printed, the warranty is twelve months, and its gallery frames carry the shop name across the sofa.
- **rejected: Urban Ladder Levanto zero-wall electric recliner (Rs 1,09,900)** — Half leather, motorised, 2.20 m wide, 144.2 kg, twelve-month warranty. No upholstery weight and a warranty that does not name the mechanism.

**SleepyCat Seika manual recliner, leatherette, 50,000 rub count**
- what: A compact manual recliner that names its mechanism, its rub count and what its frame holds.
- does: It prints the three things that decide whether a recliner lasts - the mechanism's make, the upholstery's rub count and the frame's load rating - and it reclines without power, so there is nothing to fail in a socket.
- beat: The recliner branch had no card: what stood here was chosen for foam density and a warranty, with no mechanism named at all. Above it sits Stressless, the Norwegian recliner sold in India through dealers - Simply Sofas in Bangalore, Kochi, Chennai and Coimbatore - with no published Indian price, so it cannot be carded at a number a reader can check. The Seika is the one that prints the part that fails.
- why: It prints the part that fails: a branded R1 mechanism, 50,000 rub count and a 125 kg frame.

### Furniture / sofas / modular
- **branch gate** — The foam density printed, the frame named with its wood, and a warranty that says what it covers.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Chosen for foam densities and a frame spec, which is the documentation every modular maker prints. What would open this is a modular sofa from a maker a furniture person would name, with joinery and fabric wear printed. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: The Maple Tree Solace modular sectional, Rs 49,999** — 40 density Sleepwell foam, a Marandi wood and teak ply frame and a 5-year warranty - the longest cover and the best facts in the field - but every frame in its gallery is another model's stock photograph, so it could not be shown honestly.
- **rejected: Modholic Haven sectional, price not printed in the page served** — 32 density open-cell foam and a termite-resistant solid wood and plywood frame printed, but no warranty term anywhere on the page.
- **rejected: Aarvyn modular sofa** — a kiln-dried sheesham frame, 40 density seat foam and a 36-month structural warranty printed, but the page served no price, so it could not be compared against the others.

### Furniture / beds-and-bed-frames / beds-and-bed-frames-solid-wood
- **branch gate** — Solid wood named, all three dimensions printed, and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Chosen for printing its dimensions and a 12-month warranty. What would open this is a bed that names its joinery - mortise and tenon, dowel - the species, and the moisture content of the wood. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.

### Furniture / beds-and-bed-frames / engineered-wood
- **branch gate** — The board named and the dimensions printed, with the warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Wakefit's Taurus line is the only bed in this branch with a real buyer record - the Flipkart queen box bed shows 4.5 from 12,288 ratings by verified buyers at Rs 13,609 - but that listing names the board only as "engineered wood", which is the one fact the gate asks for. Wakefit's own site prints 18mm MR plywood with a Colombian Walnut laminate for the plywood variants of the same bed, at Rs 16,539 non-storage and Rs 17,850 for manual box storage, with a 3-year warranty, so the board is printed for a different SKU than the one with the ratings. What would open this is either a listing that names the board on the rated SKU, or a confirmed match between the plywood SKU and a marketplace listing.

### Furniture / beds-and-bed-frames / beds-and-bed-frames-metal
- **branch gate** — All three outside dimensions printed, the material named, and a warranty term.
- **branch desc** — The test is the outside size, the material and a warranty term. No metal bed read here prints its tube size or gauge, which is what decides whether a metal frame squeaks and sags.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. It prints its size and a 70 kg frame but not the tube size or gauge, which is the whole of a metal bed. What would open this is one that prints tube size, wall thickness and finish. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Urban Ladder Perryn four poster metal king bed (Rs 20,799)** — Iron and metal, 60 months of warranty, but the printed length is 43 cm for a king bed, so its own dimensions cannot be trusted.
- **rejected: Nilkamal Striker metal queen bed (black)** — The store returned a rate-limit page to every fetch from here, so neither its facts nor its photographs could be verified.
- **rejected: Wakefit Struve metal queen bed** — The page refused this reader with a 403, so its facts and photographs could not be verified.

### Furniture / beds-and-bed-frames / storage-beds
- **branch gate** — A cavity you can actually reach, with the lift mechanism rated and the outside size stated.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Wakefit's hydraulic storage bed prints the frame (18mm MR plywood), the outside size (78 x 60 inches), the price (Rs 31,731) and a 3-year warranty, and prints no cavity dimension and no rated lift capacity - the two facts the gate asks for, and the two that decide whether the storage is usable. The lift rating is what fails on every storage bed, so a card without it would be a guess.

### Furniture / beds-and-bed-frames / upholstered
- **branch gate** — The fabric named with its composition, and the frame under it described.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Every upholstered bed read prints the covering as "Fabric" and stops there: no composition, no weight, no rub count. The frame under it is "premium solid wood" with no species. Wooden Street's Nuvo (Rs 41,999) and Adhiraj (Rs 78,999) both print exactly that much. The branch's test is the fabric named with its composition, and no listing in the field passes it.

### Furniture / wardrobes / sliding
- **branch gate** — The board named, all three dimensions printed, and a warranty term.
- **branch desc** — The test is the board, all three dimensions and a warranty term. No sliding wardrobe read here prints the channel it runs on, so the cards say that outright.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Particle board named, a 12-month warranty, and nothing about the runners, which are what fail first on a sliding wardrobe. What would open this is one that prints the runner make and its cycle rating. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Wooden Street Maple two-door sliding wardrobe (Rs 89,609)** — 71 x 24 x 79 inches, 244 kg, no mirror and no lock, 12 months. It prints engineered wood without naming the board, which is the one thing the branch tests.
- **rejected: Wooden Street Kosmo Ripples two-door sliding wardrobe in high gloss** — Read in the same sweep; the listing prints a gloss finish and a size but not the board under the finish, so it cannot be carded.

### Furniture / wardrobes / hinged
- **branch gate** — The board named, all three dimensions printed, and a warranty term.

**IKEA PAX wardrobe combination, 150 x 58 x 201 cm**
- what: A wardrobe that prints its board, its three dimensions and a ten-year warranty, in a category where most listings print a colour.
- does: It gives a 100 cm hanging run and a shelved half with mesh baskets, and the interior is drilled on a system so shelves and rails move. It is bought as a frame and then filled, which is the point: the carcass is the durable part and the fittings are cheap to change. The catch is assembly - it needs a 202 cm ceiling to go up standing, and IKEA charges for fitting.
- beat: Wardrobes are the emptiest branch in the group and the reason is the same as bookcases: Indian listings print a colour, a board word and a warranty month, and nothing that decides whether the carcass survives a move. This is the only wardrobe read that names the board, all three dimensions and a ten-year term, so it is carded on documentation. It is not the cheapest way to hang clothes - a local carpenter in plywood will cost less - but it is the one whose carcass has a stated life and a stated material, and the ten years is the fact that separates it from a Rs 9,900 engineered-wood wardrobe with a one-year warranty.
- why: Particleboard named, 150 x 58 x 201 cm, and a printed ten-year warranty.

### Furniture / wardrobes / walk-in
- **branch gate** — The carcass material, the internal dimensions and a warranty printed for the same system.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Two things carry the word walk-in here: a collapsible PP cupboard at Rs 998, and made-to-measure systems a modular studio or carpenter builds per foot. Neither prints the carcass material, the internal dimensions and a warranty on the same listing, which is the branch's test. No ready-made walk-in that prints all three came back in the sweep.

### Furniture / wardrobes / steel-almirah
- **branch gate** — The steel thickness and a lock described, because the body and the contents rest on those two.
- **branch desc** — The test is the steel thickness and how the lock is described, since those decide whether the body dents and whether the contents stay in it.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. 0.8 mm Tata steel is a real fact, and the lock has no make, which is the part that decides whether an almirah is secure. What would open this is one that names the lock and the gauge through the whole body. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: GK Almirah 36 GK Laxmi (Rs 13,700)** — Cold-rolled steel, 1980 x 910 x 525 mm, multi-point security lock, fully assembled, 10 years on paint and lock. No steel thickness printed, which is the figure the branch turns on.
- **rejected: Godrej Interio Orane 2-door steel almirah (Rs 31,390)** — 90 x 195 x 50 cm, 57 kg, hinged doors, one locker, five shelves, one-year warranty. No steel thickness printed and the warranty is a year.
- **rejected: Godrej Interio Storwel M2 2-door steel almirah (Rs 34,990)** — One locker, three shelves, one-year warranty, spec tab prints no steel thickness or dimensions.
- **rejected: Godrej Interio Slimline 2-door steel almirah (Rs 26,290)** — Four shelves, a mirror and an overhead unit, rated 4.9 by 47 buyers. No steel thickness printed and a one-year warranty.

### Furniture / dining-tables-and-chairs / dining-tables-and-chairs-solid-wood
- **branch gate** — Species named and all three dimensions printed; warranty where the maker states one, named as absent when not.
- **rejected: Damro Atlanta six seater, Rs 39,900** — solid wood named, table 160 x 90 x 75 cm and a 12-month warranty printed, but the species is not named, so it fails this branch's test
- **rejected: Wooden Street Janet six seater table, Rs 19,999** — sheesham named, 149.9 x 91.4 x 76.2 cm and 36 months of warranty, table only, and its gallery carries the same watermark
- **rejected: Wooden Street Saumik six seater, Rs 74,999** — sheesham frame but a quartz top rather than a wood top, table only, and the same watermark
- **rejected: Damro Venis six seater, Rs 58,000** — solid wood structure with an MDF and veneer top, so the top is not solid wood
- **rejected: Nilkamal dining tables, Rs 3,590 to Rs 25,500** — engineered wood or marble-top tables, no species named anywhere in the catalogue
- **rejected: Wooden Street Wertex in honey finish, Rs 29,999** — same table and the same facts in the lighter finish; the walnut is carded because the only clean customer photograph on the listing shows the walnut, and a picture of one finish must not sell the other.

**IKEA SKOGSTA dining table, 235 x 100 cm**
- what: A solid acacia table 235 cm long, from the one maker in the branch that names its species.
- does: It seats six to eight, the top is solid acacia rather than a veneer over board, and a lacquer finish means it takes a spilled drink without a ring. Acacia is hard and takes daily wear, which is what the species buys you over a laminate. What it does not come with is a warranty term: IKEA prints none for this table, and the card says so rather than leaving a buyer to assume one.
- beat: Dining tables are the branch where the market splits in two: the Indian sheesham sellers print a three-year warranty and rarely name a species with any figure behind it, and IKEA names the species and prints no warranty. A species is the fact that decides what the table is - acacia, sheesham and mango wear completely differently - so this is carded on the species and the dimensions, with the missing warranty named. It is not the cheapest 8-seater here, and the frame is painted, not solid, which is worth knowing.
- why: Solid acacia, 235 x 100 cm, and the species named rather than a board word.

### Furniture / dining-tables-and-chairs / glass-top
- **branch gate** — The glass thickness printed, the frame metal named and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. 15 mm glass and an MS frame, with nothing about the glass's tempering or the frame's coating. What would open this is a table that prints both. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Hamza Tech metal dining set, Rs 34,500** — 12 mm toughened glass and a powder-coated steel frame printed, but no warranty term anywhere on the listing, so the last fact this branch tests is missing.
- **rejected: Royaloak Penang glass top six seater, Rs 22,900** — tempered glass and powder-coated textured steel named, but no glass thickness and no warranty printed, so it cannot be compared on what decides a glass top.
- **rejected: Home Centre Helios glass top six seater, Rs 22,998** — tempered glass and a high-gauge mild steel frame named, but no thickness figure and no warranty printed.
- **rejected: Nilkamal Merlin glass top table** — the maker's own page would not serve, so no thickness or warranty could be read for it.

### Furniture / dining-tables-and-chairs / extendable
- **branch gate** — The extension named with both seating sizes, the frame wood and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Mango wood and a 36-month warranty, with the extension mechanism - the part that decides the table - not described. What would open this is one that prints it. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Wooden Street Franco extendable set, Rs 69,999** — sheesham wood, 172.7 x 90.2 x 76.2 cm and 36 months warranty, extending six to eight with chairs included - the same facts as the carded table plus the seating - but every frame in its gallery carries the shop's plaque printed on a chair back, so it could not be shown honestly. The facts were level with the pick and the photographs were the only thing against it.

### Furniture / dining-tables-and-chairs / dining-tables-and-chairs-chairs
- **branch gate** — The seat height printed, the wood named and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Seat height and sheesham, with no joint and no load rating. What would open this is a chair that prints both, and the finish. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Pepperfry Merritt sheesham dining chairs, set of two, Rs 12,499** — 36-month warranty and sheesham wood printed, and the page labels a seating height but its value did not render in the text served, so the figure this branch is decided on could not be read.

### Furniture / study-and-office-desks / writing-desks
- **branch gate** — The board named, the three dimensions printed, a cupboard or drawer count, and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Chosen for board, dimensions and warranty. What would open this is a desk that prints the board's grade and the fittings. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.

### Furniture / study-and-office-desks / computer-desks
- **branch gate** — The board named, the three dimensions printed, and a warranty term.
- **rejected: Damro Swift computer table, Rs 3,690** — same 80 x 40 x 79 cm and the same 12-month warranty, but no castors, so it does not do anything the Aero cannot
- **rejected: Nilkamal's computer tables** — the catalogue's desk listings print no dimensions or warranty at all

**IKEA IDÅSEN desk, 120 x 70 cm**
- what: A steel-framed desk with an ash-veneered top, a printed 70 kg load and a ten-year warranty.
- does: It carries 70 kg without a wobble, which is the figure that decides a desk, and the legs adjust from 65 to 79 cm without tools so it can follow a chair. The top is board with an ash veneer rather than solid wood, and IKEA prints that plainly instead of calling it wood. Cable management is built into the frame rather than sold as an extra.
- beat: Desks in this branch are the thinnest documentation in the group: a listing prints a colour, a width and a warranty month, and nothing about what the top is made of or what it holds. This is the one desk read that prints the board, the steel, the load and a ten-year term, so it is carded on documentation. What it is not: a solid-wood desk, and not a sit-stand - the height adjusts in steps by hand, and the electric version is a different and much dearer product.
- why: Ash veneer over board, a printed 70 kg load, and a ten-year warranty.

### Furniture / study-and-office-desks / height-adjustable
- **branch gate** — Height adjustable, drive named plainly (electric, gas or hand crank), plus range, load and warranty.
- **rejected: Wakefit Notiq electric desk, Rs 18,000** — the better record in the field - 70 to 120 cm, an 80 kg load, and 5 years on the frame with 2 on the electrics - but the desk is sold on Amazon only, Amazon is not reachable from here, and Wakefit's own site does not list it, so no photograph of it could be read. The facts were the best and the photograph was the only thing against it.
- **rejected: Featherlite Motion 2 height adjustable table, Rs 35,999** — an electric table moving 720 to 1,210 mm with a 40 kg load printed, but the page carries no warranty term at all.
- **rejected: Featherlite Rise and Elevate tables, from Rs 15,859** — gas-lift tables that lift 8 kg - fine for a laptop riser, not for a desk that has to carry a monitor and a machine.

**IKEA TROTTEN desk sit/stand, 160 x 80 cm**
- what: A sit-stand desk that goes from 70 to 120 cm on a hand crank, with a printed 50 kg load and a ten-year warranty.
- does: It raises and lowers between sitting and standing heights without a motor to fail or a cable to trip on, and the crank can live on either side. The trade is effort: you turn a handle rather than press a button, so it gets raised when you mean to raise it. It carries 50 kg, which covers a monitor, a laptop and a lamp but not a workshop.
- beat: This is the branch's first card and it is the honest version of the category: a real sit-stand range and a ten-year term at a fifth of what an electric desk costs, with the drive stated plainly as a hand crank so nobody buys it expecting a button. What it is not: electric, and not a 100 kg desk. An electric desk with an Indian price and a readable specification would beat it and would take the lead card; none has been readable yet.
- why: 70 to 120 cm on a hand crank, 50 kg load, ten-year warranty - not electric.

### Furniture / office-chairs / ergonomic-mesh
- **branch gate** — Seat range, back height and mechanism type printed; load and warranty where stated, gaps named on the card.
- **rejected: Green Soul Zodiac Pro, Rs 15,990** — 4D armrests and a 3-year warranty, but the listing prints no seat height range, no back height and no gas-lift class, so it fails the gate the Superb clears.
- **rejected: The Sleep Company Ultron, Rs 37,999** — Class IV Samhongsa gas lift, seat height 44.4 to 53.3 cm and 3 years warranty printed, but no back height figure, and the rest of the page is a footrest and recline pitch.
- **rejected: Featherlite Astro, Rs 4,990** — seat height 435 to 535 mm and a 520 mm backrest printed, but no gas-lift class and no warranty term anywhere on the page.
- **rejected: Godrej Interio Motion, Rs 15,090** — a 1-year warranty and a mesh back, and the page prints no seat height, back height or gas-lift class at all.
- **rejected: Nilkamal ergonomic mesh chairs** — the newer listings print a spec block without seat or back height, and the older ones print nothing - the same split as its furniture.
- **rejected: Wakefit Gravita high back** — the listing title names a Class 4 gas lift but the product page would not serve, so no seat height, back height or warranty term could be read.

**Featherlite Astro medium-back chair**
- what: A mesh-back work chair with a printed 100 mm seat range and a named synchro mechanism, at a price that is not a lifetime purchase.
- does: It adjusts 100 mm in seat height and 90 mm at the armrests, and the back flexes with a lumbar pad you can move up and down. It arrives knocked down and you assemble it, which is how Featherlite sells direct. What it does not give you is a warranty term or a load rating: Featherlite prints neither, and those are two different risks - no warranty is a two-year exposure on the mechanism, no load rating is not knowing what the chair holds.
- beat: It is carded on what a maker prints, which in this branch is rare: the seat range, the back height and the mechanism type, all stated, and the two gaps named individually instead of glossed. The chair a furniture person would name first is the Aeron, and its card is not here for one reason - Herman Miller publishes no Indian price, though it prints every dimension and a 12-year warranty. What this is not: an Aeron, and not a chair with a warranty behind it.
- why: A printed 100 mm seat range, a 520 mm back and a named synchro mechanism.

### Furniture / office-chairs / executive
- **branch gate** — Seat range, back height and mechanism type printed; load and warranty where stated, gaps named on the card.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Height and four tilt locks, with no mechanism maker and no leather grade. What would open this is a chair that prints both. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Godrej Interio Thrill executive high back, Rs 24,728** — leatherette and a three-position recline lock, but the page prints no seat height, no back height and no gas-lift class, and its warranty is a per-product note rather than a term.
- **rejected: Featherlite Indigo high back in leatherette and half leather** — the page describes the upholstery and the synchro-tilt mechanism but prints no seat height, back height or gas-lift class, so nothing could be compared on the measurements this branch tests.

### Furniture / office-chairs / office-chairs-gaming
- **branch gate** — Seat range, back height and mechanism type printed; load and warranty where stated, gaps named on the card.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. A 180-degree recline and a gas lift class, with the foam density and mechanism unnamed. What would open this is a chair that prints both. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.

### Furniture / office-chairs / stools
- **branch gate** — The seat height printed, the weight it holds, the wood or frame named and a warranty term.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Seat height and a load figure. What would open this is a stool whose joint and finish are named. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Nilkamal Essilor bar stool** — an adjustable 24 to 34 inch height, a metal frame and a 90 kg capacity printed, but no listing carried a working price, so it could not be compared.
- **rejected: Wooden Street Rapid bar stool, Rs 2,999** — a metal frame and a 32-inch height printed, but no warranty term and no weight capacity anywhere, so it fails the two facts this branch tests.
- **rejected: Nilkamal Bling bar stool, Rs 5,500** — 12-month warranty and a seating height printed, but no frame material and no capacity, so it cannot be compared on what decides a stool.
- **rejected: Umark sheesham bar stools, set of two** — solid sheesham and full dimensions printed, but no seating height and no warranty, which are the facts that decide whether a stool works at a counter.

### Furniture / coffee-and-side-tables / wood
- **branch gate** — Materials and dimensions named, plus the warranty stated either way - a term, or none printed by the maker.

**IKEA LISABO coffee table, 70 x 70 x 50 cm**
- what: A square coffee table with an ash veneer top and solid birch legs, and no warranty term printed.
- does: It is 70 cm square and 50 cm high, which is the size that works in front of a two-seater, and the veneer is thick enough that IKEA's own copy says it can be sanded if it is damaged. The legs are solid birch rather than board, so the joints take the knocks. What it does not have is a warranty term.
- beat: Coffee tables in this branch are sold on photographs. This one names the wood properly - ash veneer over board, solid birch legs - and prints all three dimensions, so it is carded on the documentation and the absent warranty is named on the face. It is not solid wood throughout: the top is a veneer, which is the honest trade at Rs 9,990, and IKEA prints that rather than calling it wood.
- why: Ash veneer over board, solid birch legs, and no warranty term printed.

### Furniture / coffee-and-side-tables / marble-and-stone
- **branch gate** — The stone named, all three dimensions printed, and a warranty term.
- **branch desc** — The test is the stone named, all three dimensions and a warranty term. No marble or stone table read here prints the thickness of its top, so every card on this branch says so.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Banswara marble named, its thickness not, and thickness is what decides a stone top. What would open this is a table that prints the stone's thickness and finish. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Wooden Street Levi metal and marble coffee table (Rs 12,479)** — Metal legs and a marble top, 71.1 x 71.1 cm and 40.6 cm high, rated 5 by its buyers. It does not name the stone and prints no thickness.
- **rejected: Urban Ladder Largo sintered stone coffee table** — The store returned an error page to every fetch from here, so its facts and photographs could not be verified.

### Furniture / coffee-and-side-tables / coffee-and-side-tables-metal
- **branch gate** — The metal named, all three dimensions printed, and a warranty term.
- **branch desc** — The test is the metal named, all three dimensions and a warranty term, on a table low enough to sit at.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Size and weight printed, with the top's material not separated from the frame. What would open this is a table that names the steel and the coating. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Urban Ladder Grazia square metal coffee table (Rs 11,167)** — Metal and 12 months of warranty, but it prints a 70 cm height, which is dining height rather than coffee-table height.
- **rejected: Urban Ladder Linda round metal coffee table (Rs 10,408)** — Metal, 18.6 kg, 12 months, but the printed height is 75 cm, too tall for a coffee table, so its own figures contradict the use.

### Furniture / coffee-and-side-tables / nest-of-tables
- **branch gate** — The wood named with its species, all three dimensions printed, and a warranty term.
- **branch desc** — The test is the species of wood, all three dimensions and a warranty term, since a nest is only as good as the wood in three thin tops.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Mango wood and dimensions. What would open this is one whose joints and finish are printed. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.
- **rejected: Wooden Street Inaya sheesham nest of three (Rs 6,999)** — Sheesham, each of the three tables' dimensions in inches, 36 months of warranty, cheaper than the Clapton. Every gallery frame carries the shop's name printed across the tabletops, so there is no clean picture of it to publish.
- **rejected: Wooden Street Ayotte solid wood nest of three (Rs 14,999)** — Mango wood with each table's dimensions in inches and centimetres, a 10 kg weight capacity and 36 months. Its frames carry the same shop name across the tops.

### Furniture / storage-and-shelving / bookcases
- **branch gate** — Board, three dimensions, shelf count and warranty. Nilkamal's newer listings print them; older ones don't.

**IKEA BILLY bookcase, 80 x 28 x 202 cm**
- what: The bookcase that sets the shape of the market: particleboard, 202 cm tall, with a printed load on every shelf.
- does: It holds 30 kg on a shelf, which is a stated figure rather than a hope, and the four adjustable shelves move on pre-drilled holes without tools beyond a screwdriver. It is 28 cm deep, so it fits a wall behind a door, and it stacks with an extension unit if the ceiling allows. What it does not do is survive rough handling: IKEA's own reviews include boards cracking, and the material is particleboard, not ply.
- beat: Furniture is the emptiest group on the shelf, and the reason is documentation rather than product: the Indian listings in this category print a board name and nothing that decides quality. This is the first product in the group where the maker prints the material, all three dimensions and a per-shelf load, so it is carded first. It is not the best bookcase money can buy - a plywood or solid-wood case from a carpenter will outlast it - but of the bookcases that print their facts, it is the one to buy, and the particleboard is stated rather than hidden.
- why: Particleboard, 80 x 28 x 202 cm, and a printed 30 kg on every shelf.

### Furniture / storage-and-shelving / tv-units
- **branch gate** — Board, three dimensions and warranty printed. Nilkamal's newer listings print them; older ones print nothing.

**IKEA BESTÅ TV bench, 180 x 40 x 64 cm**
- what: A 180 cm TV bench that prints its board, its three dimensions and a ten-year warranty, and is priced as a frame to build on.
- does: It holds a large television across 180 cm, and the interior is drilled so doors, drawers and shelves can be added later - which is the point of the series, and also the catch: what arrives is a frame. The board is particleboard with paper foil, not veneer, and IKEA's own reviews note gaps around added doors.
- beat: TV units are the branch where every Indian listing prints a length and a colour, and the two facts that decide whether the thing survives a move - the board and a warranty - are missing. This is the only unit read that prints both, with a ten-year term. It is not a solid-wood unit and it is not a finished piece: legs, doors and drawers cost extra, which the card says rather than hides. A buyer who wants a closed cabinet should price those in before comparing it with a Rs 15,000 closed unit.
- why: Board named, 180 x 40 x 64 cm, and a printed ten-year warranty.

### Furniture / storage-and-shelving / shoe-racks
- **branch gate** — Board, three dimensions, shelf count and warranty. Nilkamal's newer listings print them; older ones don't.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Dimensions and a shelf count. What would open this is a rack that prints the board grade and how it ventilates. No card here prints that, and the branch has not been swept for it yet: that sweep is what opens it.

### Furniture / storage-and-shelving / chest-of-drawers
- **branch gate** — Materials and dimensions named, plus the warranty stated either way - a term, or none printed by the maker.

**IKEA MALM chest of 6 drawers, 80 x 48 x 123 cm**
- what: A six-drawer chest that names its board and its dimensions, and prints no warranty term at all.
- does: It gives six drawers in 123 cm of height, which is the storage a bedroom actually needs, and the runners are smooth rather than the sliding-wood kind. The body is particleboard with a painted finish, and IKEA's own page tells you to fix it to the wall, which matters with 123 cm of drawers that all open at once.
- beat: Chests of drawers in this branch print a width, a colour and a price. This one prints the board and all three dimensions, which is the documentation standard the group is being held to, and it prints no warranty - so the card says that rather than hiding it. That absence is the comparison a buyer needs: a chest carrying a ten-year term is a different proposition from one carrying none, and only a card that states both facts lets the reader weigh them. What it is not: solid wood, or a piece with a term behind it.
- why: Board and dimensions named, six drawers, and no warranty term printed at all.

### Garden and plants / fertilizers / straight
- **branch gate** — One nutrient on its own with its analysis on the bag, in a size a balcony can finish.
- **branch emptyHead** — Not built yet
- **branch empty** — A straight feed is a farm input. Urea, DAP and potash are sold in 45 and 50 kg sacks through agri dealers, and the marketplace listings that come up under those words are vermicompost and manure with the word fertiliser in the title. A card here needs a consumer pack that prints its own analysis and a weight a balcony can finish. Until one appears, the branch stays empty rather than quoting a farm sack nobody will buy for a few pots.

### Garden and plants / fertilizers / complex-npk
- **branch gate** — A complete NPK with the ratio printed on the pack and a dose written for pots rather than for a field.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. SPIC Triumph 19:19:19 is the right object and prints the whole specification table - minimum 19 per cent nitrogen, 19 per cent water-soluble P2O5 and 19 per cent water-soluble K2O - with a 5 g per litre foliar dose. It cannot be carded because SPIC sells through dealers and no Indian listing with a price was found on the day. What would open this is a retail listing in stock with a price for the 1 kg pack.

### Garden and plants / fertilizers / organic-manure
- **branch gate** — A bag that says what it is made from and how much to use.

**UGAOO Organic Vermicompost for Plants, 5 kg**
- what: A 5 kg bag of screened vermicompost, the base feed you mix into potting soil or scratch into the top of a bed. It is not a rescue treatment: it feeds slowly, and it will not burn roots the way a strong fertiliser does when you get the dose wrong.
- does: What it does better than a garden-centre sack is consistency. It is screened and dry, so there are no weed seeds, no rubbish and none of the smell of raw cow dung, which is what makes it storable in a flat. Vermicompost is already broken down by the worms, so the nutrients are available to the roots straight away rather than needing months to rot down in the pot, and it improves the soil itself - porosity, water retention and the microbial life in it - which is the part that keeps a balcony pot alive through a Delhi summer. How much to use: neither the bag nor UGAOO's pages print a dose, so no rate is quoted here rather than a made-up one.
- beat: An enricher, not a fertiliser: it will not green a yellowing plant or push flowering the way an NPK feed does, and it will not replace repotting. Kraft's 5 kg is 242 on Flipkart at 3.6 from 5,079, so it is cheaper and visibly worse. TrustBasket matches this bag's 4.3 from 27,992 but is sold only on Amazon, so its number cannot be re-checked here. Within UGAOO's own sizes the 5 kg is the sweet spot at 70 a kilo; the 2 kg is 112 and the 20 kg falls to 55.
- why: Screened and dry: no weed seeds, no flies, and it does not crust on the pot.

### Garden and plants / fertilizers / micronutrients
- **branch gate** — Each micronutrient named with its percentage, and a dose.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — Chelated micronutrient mixes are sold on Flipkart - Bio Research Center and Casa De Amor both have one - and what a card needs from them is the percentage of each micronutrient and the chelating agent, not the word chelated by itself. The listings I can see put the product name and the weight in front and leave the analysis to a label photograph. A card goes up when one of them prints the numbers in text that can be read and quoted.

### Garden and plants / fertilizers / growth-promoters
- **branch gate** — A bottle that names its active and its strength, not a booster with no numbers.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — Humic acid dominates this branch: FarmCraft sells a humic and fulvic blend and prints 98%, Bio Research Center sells humic acid as a liquid and a powder, and seaweed extract is the other bottle on the shelf. A card needs the active named with its concentration and a dose for a pot, and the listings that print a percentage stop there. This branch waits for a maker who prints both.

### Garden and plants / soil-and-compost / potting-mix
- **branch gate** — A mix that names what is in it and drains, and is not a bag of garden soil with a plant on the front.
- **branch emptyHead** — Waiting on the recipe
- **branch empty** — Read on 30 Dec 2026. Ugaoo Pot-O-Mix 5 kg (Rs 379) names no composition, no drainage figure and no pH - its page sells on comparison tables against local nurseries. What would open this is a mix that lists its components and its drainage, which in India is usually a hydroponic or professional grower supplier rather than a consumer garden brand.

### Garden and plants / soil-and-compost / cocopeat
- **branch gate** — Coir that states its washed grade and the volume it expands to.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — Read on 30 Dec 2026. Ugaoo's Cocopeat Block 5 kg (Rs 199) is the one on sale with a real listing, and its page prints neither the volume the block expands to nor a washed or EC grade - the two facts the gate asks for, and the two that decide whether the coir will burn seedlings. What would open this is a block that states litres after expansion and an EC figure; the brands that do are hydroponic suppliers rather than garden shops.

### Garden and plants / soil-and-compost / compost
- **branch gate** — A compost that says what it was made from, is finished and screened, and gives a dose.
- **branch emptyHead** — Not built yet
- **branch empty** — This branch is a brand name rather than a specification: UGAOO's cow dung manure and vermicompost take most of the shelf, with VERMIQORA and a dozen small sellers behind them, and the bags say what they are made from but not what is in them or how much to use. The vermicompost card in the organic manure branch already covers the best of what this shelf holds, so this branch stays empty until a compost appears that is a different product rather than the same product in a different bag.

### Garden and plants / soil-and-compost / perlite-and-vermiculite
- **branch gate** — The grade and grain size printed, sold by volume rather than a guessed weight.
- **branch emptyHead** — Waiting on the grade
- **branch empty** — Perlite is sold by small weight - 850 g, 1 kg - which is the wrong unit for something measured by the handful into a mix, and the grade and grain size are what a card needs. UGAOO, RGDECOR and KSC all sell a bag of it and none of the listings I can see prints a grade. A card goes up when one names the grain size and the volume the bag fills.

### Garden and plants / seeds / vegetables
- **branch gate** — A named variety with a germination percentage and a packed-on date.
- **branch emptyHead** — Waiting on a named variety
- **branch empty** — Read on 30 Dec 2026. Ugaoo's tomato seeds (Rs 99 for 600 mg) are the listing a home gardener lands on, and the page prints no variety name, no germination percentage and no packed-on date - the three facts the gate asks for, and the three that decide whether a packet is worth sowing. What would open this is a packet that prints all three, which in India means an agricultural seed brand - Indo-American, VNR, Known-You - sold through agri retail rather than a garden shop.

### Garden and plants / seeds / flowers
- **branch gate** — A named variety with a germination percentage and a date, not mixed seed with no name.
- **branch emptyHead** — Waiting on a named variety
- **branch empty** — The same shape as the vegetables and worse: moss rose double mix, climbing rose mix, 20-variety combo packs. A named variety with a germination percentage and a date is what a card needs, and mixed seed cannot supply it. This branch waits for a seed house that sells a flower the way it sells a named vegetable.

### Garden and plants / seeds / herbs
- **branch gate** — A named herb with a germination figure and a date, because herb seed goes stale first.
- **branch emptyHead** — Waiting on a named variety
- **branch empty** — Herb seed on Flipkart is a muddle: basil sold as sabja for weight management, coriander listed as dhania by one seller and as cilantro by the next, and the same packet described two ways. A card needs a named variety with a germination percentage and a date. ActrovaX's coriander F1 is the closest thing to a named variety in the results, and none of the listings I can see prints a germination figure.

### Garden and plants / pots-and-planters / plastic
- **branch gate** — A pot with real drainage and a plastic that does not go brittle in a Delhi summer.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — The plastic pot shelf is decorative: ribbed planters with stands, a tower pot sold in inches, white pots with a drain tray. A card needs the diameter and the volume in the listing, real drainage holes, and a plastic that survives a Delhi summer on a terrace. The pots that print a size print the top diameter and stop, and volume is what a root ball is chosen by.

### Garden and plants / pots-and-planters / ceramic
- **branch gate** — Glazed and fired rather than painted, with a drainage hole and a saucer.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — Ceramic pots are sold in sets of two with the gloss finish and the colour named and nothing else: no drainage hole stated, no fired or painted distinction, no volume. A card needs a drainage hole, a saucer and a size that matches a root ball. This branch stays empty until a potter's listing prints them.

### Garden and plants / pots-and-planters / grow-bags
- **branch gate** — A bag with a stated volume, a UV-stabilised fabric, and handles that hold when it is full of wet soil.

**Indigrow Superior geo-fabric grow bag, 15 x 15 x 15 in**
- what: A 400 GSM geo-fabric grow bag with stitched handles, which is the combination most bags in this market lack.
- does: It holds about 55 litres of mix, drains through the fabric and the base, and prunes roots at the wall so a tomato or a lemon does not circle itself to death. The handles are stitched rather than looped, so the bag can be lifted full. The fabric is UV protected, which is what stops it going brittle in a Delhi summer - the failure that ends most grow bags in one season.
- beat: Grow bags are sold by the litre and the photograph, and the two facts that decide whether one lasts a summer - the fabric weight and UV treatment - are usually missing. This prints 400 GSM and UV protection, and the handles are stitched on. It is not the cheapest bag on the market and the brand's own copy has a litre figure that contradicts its dimensions; the card corrects it rather than repeating it. A 15-inch bag at Rs 299 is the size to start with; the 24-inch at Rs 599 is the one for a fruit tree.
- why: 400 GSM fabric, UV protected, stitched handles, and about 55 litres of root space.

### Garden and plants / pots-and-planters / self-watering
- **branch gate** — A reservoir big enough for a vegetable, with a way to see the water level.
- **branch emptyHead** — Waiting on the reservoir
- **branch empty** — Self-watering pots on the shelf are four to 6.7 inches across, sold in fives for herbs on a windowsill. A card needs a stated reservoir capacity and a pot big enough for a vegetable, and none of the listings I can see gives the reservoir in millilitres. UGAOO's Atlantis is the one from a maker with a catalogue behind it, and it is four inches.

### Garden and plants / pest-control / insecticide
- **branch gate** — The active, its strength, and the waiting period before you eat what you sprayed.
- **branch emptyHead** — Not built yet
- **branch empty** — The shelf under this word is botanical sprays with brand names - MealyMagic, Pest Guard, pest control spray - and the active ingredient is not in the listing. A card needs the active, its concentration and the approved site printed in text. This branch stays empty rather than card a bottle whose contents cannot be read from the page.

### Garden and plants / pest-control / sticky-traps
- **branch gate** — A trap that states its colour, size and count per pack, and comes with the stakes or hangers it needs.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Every sticky trap with real buyers behind it on Flipkart carries a rating its reviews explain. Green Revolution's 150 x 200 mm trap, 25 to a pack, is 3.7 from 550 ratings at Rs 219, with adhesive strength 3.5 and effectiveness 3.4; its mixed pack is 3.8 from 456 at Rs 197, adhesive 3.6; HEDO's 25-pack is 4.0 from 61 at Rs 142 and its longest review complains of weak gum; Garden Genie's 25 is 3.5 from 11 at Rs 289; Luxmi's 25-pack at Rs 209 carries no product rating at all; the 4.3 on that page is the seller's, a reseller seven months on the marketplace. What the buyers describe is the trap not holding the insect, which is the product failing rather than a category that rates hard, so the rating is the reason this branch has no card. What would fill it: a trap that prints its adhesive and its size and a pack count you can compare, from a maker whose buyers say it holds through a Delhi summer.

### Garden and plants / pest-control / neem-based
- **branch gate** — The azadirachtin percentage printed with the carrier and the dose, not neem oil with no number.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here was Katyayani Dr Neem Oil 1500 PPM at Rs 761, down from a struck-through Rs 1,216, on the maker's own store. It carried a 4.8 rating with zero reviews behind it and no marketplace listing with a crowd, so it had neither a verified rating nor a verified price. Both of those are placeholders, not evidence. What would open this is a neem concentrate that prints its azadirachtin strength and carries a real review count on a marketplace listing, priced against what the same strength costs elsewhere.

### Garden and plants / garden-tools / pruners
- **branch gate** — A bypass blade of hardened steel with a replaceable spring and a lock, sized for one hand.
- **branch emptyHead** — Waiting on the steel
- **branch empty** — Pruners on the shelf are unbranded scissors with a spring: DeoDap, Sne and WOQZILINE all call themselves heavy duty and none names the steel. A card needs a bypass blade of hardened steel, a replaceable spring and a lock, from a maker whose page says so. Nothing in the results offers a spare part, and a pruner you cannot re-spring is a scissors with a spring.

### Garden and plants / garden-tools / trowels
- **branch gate** — A one-piece or welded stainless head with a measured width, and a handle that stays on in wet soil.
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — The trowel shelf mixes khurpi and fawda with hand shovels, and the material is the only specification offered: stainless steel in the better listings, mild steel in the rest. A card needs a measured width and a head that will not part from the handle in wet soil. Verilux and SAFURE both sell a stainless trowel and neither prints the width or the join.

### Garden and plants / garden-tools / watering-cans
- **branch gate** — A rose fine enough not to wash out seed, balanced so it does not spill when full.
- **branch emptyHead** — Waiting on the rose
- **branch empty** — Watering cans are sold by capacity, and 5 litres is the standard. The rose is the part that decides whether the can washes out seed, and no listing I can see describes it. A card needs the capacity, the hole size of the rose and a balance that does not spill when full. RADIANCE PLUS is the name that repeats in the results with a 5 litre can and a long spout.

### Garden and plants / garden-tools / sprayers
- **branch gate** — x
- **branch emptyHead** — Waiting on the numbers
- **branch empty** — Pressure sprayers are sold at 2 litres by Alwayscare, omkar and NEXXA, and the number that decides whether one works is the pressure it holds, which none of the listings prints. A card needs the capacity, the pressure rating and an adjustable nozzle, in parts that can be replaced.

### Health and wellness / supplements / multivitamins
- **branch gate** — A men's formula with a printed vitamin panel, D3 not D2, B12 and folate near the RDA, no iron.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Two cards came off. Revital H Women Complete is a women's formula with 21 mg of iron and 250 mg of calcium, vitamin D printed as D2 at 300 IU, folate at 80 mcg and B12 at 0.8 mcg: the wrong customer, not a failed gate. MuscleBlaze MB-Vite passed a Trustified mineral assay, iodine testing 112.88 mcg against a 140 claim, but no vitamin panel with doses could be read on a rendered page, and the vitamins are the reason it exists, so nothing honest could be written for why it and not another. What opens this: a men's formula with the vitamin panel printed with doses, D3 rather than D2, B12 and folate near the RDA, no iron without a reason. Note for the reader: ingredient counts are coverage, and coverage is not proof.
- **branch fieldNote** — The branch standard is set on what the panel prints, not on how many ingredients it lists. A 51-ingredient formula with six blends is a coverage number: it says how much is in the bottle, not whether any of it is dosed to do anything. Same mistake as a rating with no reviews behind it.

### Health and wellness / supplements / omega-3
- **branch gate** — The EPA and DHA printed in milligrams, not a big omega-3 number and nothing else.

**MuscleBlaze Omega 3 Fish Oil 1000 mg, 180 mg EPA and 120 mg DHA, 60 capsules**
- what: A fish oil capsule with 1,000 mg of oil carrying 180 mg EPA and 120 mg DHA. That ratio matters more than the headline 1,000 mg, which is mostly the oil the actives sit in.
- does: It gives a standard daily dose of the two omega-3 fats, which is what the evidence is for - triglycerides, and a small effect on blood pressure. It is the cheapest way to take them without eating oily fish twice a week.
- beat: It wins on the numbers being on the label: 180 and 120 mg are declared per capsule, so you know the dose, and 84,337 ratings at 4.3 back the batch consistency. Where it loses is potency per capsule against a concentrated omega-3, where 500 mg of EPA and DHA fits in one softgel instead of two, and to Tata 1mg's brand if you would rather buy from a pharmacy label. Cost to own: one capsule a day is the printed dose, so the bottle price against its 60-count is the whole sum. Suits anyone told to take omega-3; if a doctor wants a high dose for triglycerides, a concentrated prescription product is the right route.
- why: A standard daily dose of EPA and DHA at the strength the evidence is for.

**Tata 1mg Fish Oil Omega 3 Softgel Capsules, 60**
- what: Tata 1mg's own fish oil, the pharmacy chain's label rather than a sports-nutrition one, in a 60-count bottle.
- does: It does the same job as the MuscleBlaze capsule - a daily omega-3 dose - from a company whose business is dispensing medicines, which is a reasonable thing to want from a supplement.
- beat: It wins on trust and on price: the highest score in the branch at 4.4, 23,612 ratings, and a rupee or two cheaper per capsule than the MuscleBlaze bottle. Where it loses is disclosure - the EPA and DHA numbers are not as prominent as MuscleBlaze's, so you have to read the pack to know the dose - and the bottle is smaller. Cost to own: Rs 345 a bottle against its count at the printed dose. Suits someone who wants a pharmacy brand and does not care about the sports-nutrition shelf; if you are counting EPA and DHA grams, take the MuscleBlaze.
- why: The same daily omega-3 dose, from a company that dispenses medicines.

### Health and wellness / supplements / vitamin-d
- **branch gate** — The strength printed in IU, from a maker who shows the assay.

**hk vitals Vitamin D3 + K2 (MK-7) 600 IU, 60 capsules**
- what: A daily vitamin D3 capsule paired with vitamin K2 in the MK-7 form, 600 IU of D3 each.
- does: It keeps vitamin D topped up day to day, and the K2 is there because D3 raises calcium absorption - K2 is supposed to steer that calcium into bone rather than artery. It is a maintenance dose, not a correction dose.
- beat: It wins on the pairing and on the form: MK-7 is the K2 with the better half-life, and most cheap D3 tablets leave K2 out entirely. Where it loses is strength - 600 IU is a maintenance dose, and anyone with a diagnosed deficiency needs 60,000 IU a week under a doctor, which this cannot do - and it is the smallest review base in the branch. Cost to own: the bottle price against its count at the one-capsule dose the label prints. Suits someone whose levels are already fine and who wants to stay there; if you have not had a test, get one before buying any of these.
- why: Vitamin D topped up with K2, which steers the calcium into bone, not artery.

### Health and wellness / supplements / protein
- **branch gate** — Protein per scoop with the source named, and a lab test rather than a blend.

**Optimum Nutrition Gold Standard 100% Whey Protein, 1.5 kg**
- what: The default whey: a blend of isolate, concentrate and peptides at 24 g of protein a scoop, in the 1.5 kg tub. It is the tub a gym has been selling for twenty years, which is the point of it.
- does: It delivers protein at a cost per gram that is hard to beat from real food in India, and it does it with a label that has been independently assayed for years rather than a claim printed on the side. For anyone training seriously, that consistency is the whole product.
- beat: It wins on verification: Optimum's batches are tested for banned substances and for protein content, and 91,230 ratings at 4.2 mean the tubs that arrive are what the label says. Where it loses is price against the Indian brands - the AS-IT-IS tub below costs less than half per kilo - and the 1.5 kg size is a commitment if you have never used whey before. Cost to own: a 1.5 kg tub is roughly 45 to 50 scoops, so about Rs 130-140 a scoop, and it is a monthly bill if you train five days a week. Suits someone who trains hard and wants a tested product; a beginner, or anyone who just needs protein cheaply, should start with a smaller tub of an Indian brand.
- why: 24 g of protein a scoop, from a label independently assayed for years.

### Health and wellness / first-aid / kits
- **branch gate** — A box whose contents are listed and dated, with the sizes you actually use.
- **branch emptyHead** — The best-scored kits have the fewest buyers
- **branch empty** — A kit is only worth having if its contents are complete and in date. The most-rated first aid kit on Flipkart is Nitron's medicine box at 4.1 with 2,739 ratings, and the better-scored ones have very few reviews: 1mg's kit at 4.5 with 476 ratings, Sonal's at 4.4 with 692. There is nothing here with both a good score and enough buyers behind it, so the branch stays empty rather than recommending a box whose contents nobody can check.

### Health and wellness / first-aid / bandages
- **branch gate** — Sterile, individually wrapped, with the size printed, and adhesive that holds on skin that moves.
- **branch emptyHead** — No bandage has both a score and a sample
- **branch empty** — The elastic and crepe bandages on Flipkart top out at 4.1 with 3,711 ratings, and the better-scored rolls have few reviews: FIXAID at 4.3 with 973 ratings, Bright Aid at 4.3 with 902. The same roll is also sold under a dozen names, so a rating count here says very little about what arrives. The branch stays empty.

### Health and wellness / first-aid / antiseptics
- **branch gate** — The active and its strength printed, in a bottle that does not leak in a cabinet.

**Dettol Antiseptic Liquid, 1.3 L**
- what: The brown bottle every Indian house already has: a chloroxylenol antiseptic for cleaning a cut, a bite or a surface, sold here in the 1.3 litre size.
- does: It disinfects. Diluted, it is what you put on a graze before a plaster, and it is the same liquid for the bathroom floor and the laundry, which is why one bottle covers the whole house instead of a shelf of single-purpose sprays.
- beat: It wins on evidence and on price per litre: 1,21,351 ratings at 4.5 is the largest base in the category by a wide margin, and the big bottle costs less per use than any small antiseptic spray. Where it loses is on a cut that needs a gel or a cream that stays put - a liquid runs off - and it is not for a deep wound, which needs a doctor rather than a bottle. Cost to own: a 1.3 L bottle is years of use at normal dilution, and it does not expire quickly. Suits every household; a first-aid kit for a car or a bag should carry a small bottle instead of this size.
- why: One bottle for a graze, the bathroom floor and the laundry. Diluted, it does all three jobs.

### Health and wellness / first-aid / instant-ice
- **branch gate** — A hot-and-cold pack that prints how it is filled and has a real sample of owners behind it.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here rested on the brand having owners behind it, which is popularity. Nothing in the aisle prints what a cold pack has to print - how long it holds a temperature, and how cold. What would open this is a maker page with a hold time and a temperature, sold here.

### Health and wellness / pain-relief / topical-gels
- **branch gate** — A gel that prints its active and its percentage, so the strength can be compared before you buy.

**Voltaren Relief Gel, 30 g, 2% diclofenac**
- what: A topical anti-inflammatory gel: diclofenac diethylamine at 2.32% w/w, equivalent to diclofenac sodium 2% w/w, which is the strongest diclofenac sold over the counter here. The diethylamine is the salt the gel is built on; the 2% is the figure to compare with, because Volini and the 1% Emulgel are both quoted as diclofenac sodium.
- does: For a joint that is hot and swollen, or a shoulder that has been sore for days. A thin layer on the joint, not a handful worked into a muscle: this is a medicine, not a rub. Twice a day is the maker's interval, which is where the 12 hours on the carton comes from.
- beat: There are two Voltaren gels sold here and the brand does not tell them apart, the percentage does. This is the 2.32% one at Rs 87.2 for 30 g. The other, Voltaren Emulgel, is diclofenac 1% w/w at Rs 140.50 for the same 30 g on Apollo, so the weaker one costs more. Against Volini: this tube carries 0.6 g of diclofenac for Rs 145 a gram of the drug, Volini's 75 g carries 0.87 g at Rs 297 a gram. What the numbers say is strength and cost, and that is all they say; they do not say it will relieve your pain better than the 1.16% gel would. The cautions are the ones for any topical NSAID: not if you are allergic to aspirin or any NSAID, not on broken or infected skin, not under a bandage or a heat pad, not alongside oral ibuprofen or diclofenac without a doctor, and not in the third trimester of pregnancy.
- why: Twice the diclofenac of Volini's gel, 2% against 1.16%.

### Health and wellness / pain-relief / rubs
- **branch gate** — A rub whose label names every active it carries, so you know what is going on your skin.

**Moov Fast Pain Relief Cream, 3 x 50 g**
- what: A counterirritant rub, not an anti-inflammatory: oil of wintergreen, which is methyl salicylate, mint extract, eucalyptus oil and turpentine oil at 11% w/w, with no diclofenac in it at all. What it does is the counterirritant job, working on the nerve endings in the skin over the muscle, cooling and then warming them, which is why a stiff back loosens within minutes.
- does: For the ordinary stiff back after a day of lifting, or a bruise coming out, that is enough, and it is what most people actually need. It is not doing anything to a joint underneath: nothing is reduced, nothing is repaired, the pain signal is just quieter while you move.
- beat: Its place is the muscle. A joint that is hot and swollen needs the gels branch, which carries diclofenac at 2% and at 1.16%; this has none. The price is Rs 512 for three 50 g tubes, Rs 3.41 a gram of rub. What the label does not print is a percentage for anything except the turpentine, so what you are getting per gram of the actives is not stated. The limit worth saying plainly: if the pain has lasted weeks, or runs down an arm or a leg, or comes with numbness, this is not the thing to buy, and a doctor is.
- why: Warms and settles an ordinary stiff back. Nothing for a hot, swollen joint.

### Health and wellness / pain-relief / sprays
- **branch gate** — Reaches where a hand cannot, with the active named on the label.

**Volini Activ Pain Relief Spray, 2 x 60 g**
- what: A spray rather than a rub, in two 60 g cans: diclofenac diethylamine with methyl salicylate at 10% w/w, menthol at 5% w/w and virgin linseed oil at 3% w/w, which is the same set of actives as the gel in a form you can aim. The can sprays at any angle, upside down included, which is the one thing it does that a tube cannot.
- does: For a shoulder you cannot reach, a calf, or a back you cannot twist to rub, it puts an anti-inflammatory on the spot without help and without touching the skin. The trade is dose: a spray lays down less per application than a measured rub, so a broad lower back takes more of it and the can empties faster.
- beat: The cautions matter more than the convenience. It is flammable, it does not go on broken skin, and heat must not go on top of it: no hot water bottle and no heating pad over the sprayed area, because the methyl salicylate is already warming the skin and stacking heat on that is how people burn themselves. It is not for under-12s without a doctor. Its weakness: for a large area, or for anyone who can reach the spot, the gel is cheaper per gram and puts down more per application.
- why: Reaches a shoulder you cannot twist to rub, and puts the gel on without touching the skin.

### Health and wellness / pain-relief / heat-and-cold-packs
- **branch gate** — Steady heat that needs no boiling water, with a thermostat and a cover against the skin.

**CRETO Electric Gel Heating Pad, 1 L**
- what: A gel-filled electric pad sold as a hot water bag replacement: it heats from the mains, the gel holds the warmth, and one litre of it gives steady dry heat over a back or a shoulder. The listing says it cuts off automatically; that claim is the maker's and I could not verify it against a spec sheet.
- does: It stays warm far longer than a bottle filled from a kettle, and there is no boiling water to carry, which is the part that burns people. The published case series on body heating devices counted 1,343 burn patients from hot water bottles, hot wheat bags and heating pads, mostly on the legs and feet, so the whole point of a pad like this is that it removes the kettle from the routine rather than the heat.
- beat: Treat the cut-off as unproven: never sleep on it, never use it over an area you cannot feel, and keep the cover between it and bare skin. That is the weakness, and it is the one that matters, because a heat pad used past the point of comfort is how the burns in that case series happened. It also needs a socket while it heats, so it is not the thing for a hotel or a sofa away from a plug, and for cold therapy after an injury a gel pack kept in the freezer is the right tool instead.
- why: Stays warm far longer than a hot-water bottle, with no boiling water to carry.

### Health and wellness / pain-relief / supports
- **branch gate** — A support sized in centimetres with the indications it is made for printed, not five letters and a promise.

**Bauerfeind LumboTrain back support, seven sizes**
- what: A knitted compression support for the lower back with a viscoelastic pad over the spine, built in seven size bands measured in centimetres rather than five letters.
- does: It is for the weeks when a lower back hurts to move and the muscles around it have stopped doing their share. The knit compresses, the pad presses on the spine, and the maker's stated mechanism is that the two together relieve pain during movement and sharpen proprioception so the muscles switch back on. It is worn during activity rather than instead of it, which is the difference between this and a stiff belt that does the work for you.
- beat: Against the Tynor A05 that was here, and against the mass market generally. Tynor's belt is an elastic panel with flexible splints, five waist sizes, Rs 1,057, and its job is to hold the back still. This is the object a physiotherapist names when the problem is a back that hurts while you move: seven size bands in centimetres, an indications list that says which conditions it is made for, and a stated mechanism instead of the word support. It costs about fourteen times as much, and the price is not the reason it is here - the reason is that it is built for movement and prescribes itself by measurement. What it does not do: it is not for a leg that is numb or weak, which is a doctor's question, and the same is true of any belt. Limits worth knowing: sizes 4 to 7 were out of stock in India on the day of the read, and the evidence here is the maker's printed sizing, indications and construction plus the fact that clinics prescribe it - not a trial I have read.
- why: Seven size bands in centimetres, with the indications it is made for printed by the maker.

### Health and wellness / home-diagnostics / bp-monitors
- **branch gate** — A cuff that fits an adult arm, a validated model, and memory for two people.

**Omron HEM-7124 Upper Arm Blood Pressure Monitor**
- what: Omron's standard upper-arm monitor, model HEM-7124, sold with the cuff in the box. It measures on the upper arm, which is the site clinical practice uses, rather than at the wrist.
- does: It is the one most people should buy. IntelliSense inflates only to the pressure the reading needs instead of squeezing to a fixed high point, so it is easier to sit through, and a hypertension indicator flags a reading in the high range instead of leaving you to interpret the numbers. There is nothing to configure: one button, one reading.
- beat: It wins on the two things that decide whether a home monitor is any use - a big review base behind its accuracy, 67,625 ratings at 4.3, and the lowest price of the three here at Rs 1,670 against a Rs 2,166 maker list. Where it loses is memory: it holds the reading on screen but not a history, so if you need a month of readings to show a doctor, the Bluetooth model is the one above. Cost to own is close to nothing: four AA cells about once a year, no strips, no filters, and the cuff is the only part that wears. Suits one person taking a reading a few times a week; a household tracking two people, or anyone whose doctor wants a log, should take the 7140T1.
- why: Inflates only as far as the reading needs, so it is easier to sit through.

**Omron HEM-7120 Automatic Blood Pressure Monitor**
- what: The next step up Omron's standard line, model HEM-7120, with the same upper-arm measurement and the same one-button operation.
- does: It adds the checks that stop a wrong reading before you believe it. A cuff wrapping guide tells you when the cuff is sitting badly, body movement detection warns that you moved, and an irregular heartbeat indicator flags an uneven rhythm. For a first-time user, or a parent who will not read an instruction book, that is worth more than any extra feature.
- beat: It wins on guidance: the cuff guide and movement detection catch the two mistakes that produce a wrong number at home. Where it loses is price against the 7124, roughly Rs 230 more for those guides and no more accuracy, and it still keeps no history. Cost to own is the same as the 7124 - batteries once a year, nothing consumable. Suits a first-time user or an older parent; if you already know how to sit and wrap a cuff, the 7124 does the same job for less.
- why: Tells you when the cuff sits badly or you moved, so you can trust the number.

**Omron HEM-7140T1 Bluetooth Blood Pressure Monitor**
- what: The same upper-arm measurement with Bluetooth, model HEM-7140T1, so every reading goes into Omron's app instead of onto a scrap of paper.
- does: It keeps the history. Readings sync to the phone, which means a month of morning and evening numbers you can hand a doctor, and two people can be tracked separately. It also carries the cuff wrapping guide and the hypertension indicator.
- beat: It wins on the one thing the cheaper two cannot do: a record. Where it loses is price and simplicity - it is the most expensive of the three and it depends on an app that has to keep working, so a phone-averse user gets nothing from it. Cost to own is the same batteries plus a phone that stays paired; nothing expires. Suits anyone whose doctor asked for a log, or a household where two people both need tracking; a single occasional reading is better served by the 7124.
- why: Keeps a month of readings on your phone, two people tracked separately.

### Health and wellness / home-diagnostics / glucometers
- **branch gate** — A meter whose strips are in date and easy to keep buying, with the strip code printed.

**Dr. Morepen Gluco One BG-03 Glucometer Kit with 50 Strips**
- what: A blood glucose meter sold as a starter kit: the BG-03 meter, 50 strips, a lancing device and lancets. It reads a finger-prick drop and gives a number in seconds.
- does: It is the cheap, reliable way to know what a meal did to your sugar. It needs a small drop rather than a smeared one, it codes itself so there is no matching step to get wrong, and it keeps the last readings so you can see a pattern rather than a single number.
- beat: It wins on the thing that decides what a glucometer costs you: the strips. The meter is the cheap part of every glucometer, and this kit lands with 50 strips included at Rs 779, where the OneTouch kit starts with 10. Where it loses is the record: no Bluetooth and a small memory, so a doctor who wants a download will not get one. Cost to own is strips and lancets, not the meter - at two tests a day that is about 700 strips a year, so price the strips for your area before you settle on a platform, because they are the recurring bill. Suits one person testing at home a few times a week; anyone whose doctor asked for a log should pay for a Bluetooth meter instead.
- why: Needs a small drop and codes itself, so there is no matching step to get wrong.

### Health and wellness / home-diagnostics / thermometers
- **branch gate** — An accuracy figure in the mode you will use, and a reading in seconds rather than a contact guess.

**Dr Trust DT-025 Waterproof Flexible Tip Digital Thermometer (model 604)**
- what: A digital stick thermometer with a flexible, waterproof tip, model DT-025, for under the tongue or under the arm.
- does: It reads in seconds and beeps when the number has settled, which is the whole job. The flexible tip is the part that matters with a child who will not hold still, and being waterproof means it can be washed rather than wiped.
- beat: It is the only thermometer in the branch with both a real review base and a score over 4.2 - 48,707 ratings at 4.2 - and the Omron alternative sits at 4.1 with 10,946. Where it loses is speed and memory against an ear or forehead thermometer: this is a contact reading that takes longer, and it keeps only the last one. Cost to own is one button cell every year or two, and nothing else. Suits a household that wants one cheap, accurate reading; a parent taking temperatures on a sleeping child should look at an ear thermometer instead.
- why: Reads in seconds and beeps when settled. A flexible tip for a child who will not sit still.

### Health and wellness / home-diagnostics / pulse-oximeters
- **branch gate** — Prints what it measures and how accurate it is, on a screen you can read in the dark.
- **branch fieldNote** — Seven candidates were opened for this branch: Contec's CMS50D1, CMS50-Pro and CMS50Q1 on the maker's Indian store, BPL's Smart Oxy, and Dr Trust's 217, 201 and 202. Only Contec prints an accuracy figure, and only Contec's store sells direct to a buyer in India.
- **rejected: Dr Trust Pulse Oximeter 217, Rs 937** — prints no accuracy figure on its own product record, so it cannot be judged on the branch's deciding fact; a Contec at Rs 859 prints ±2 per cent in the same band
- **rejected: Contec CMS50-Pro, Rs 859** — same maker, same price and the same printed accuracy as the D1, but its own record marks the perfusion index and the battery indication as optional, so the base unit's specification is less certain than the D1's, which prints every figure without qualification
- **rejected: Contec CMS50Q1 pediatric, Rs 938** — built for children, so it does not answer an adult spot check; its accuracy figures are the same ±2 per cent band
- **rejected: BPL Smart Oxy** — no accuracy figure is printed on the listings or the specification sheet found for it, so it cannot be judged on this branch's deciding fact

**Contec CMS50D1 fingertip pulse oximeter with pulse waveform display**
- what: A fingertip oximeter that prints its accuracy the way a measuring instrument should, and shows the pulse waveform beside the number so a reading that is not settled can be seen rather than trusted.
- does: The number on an oximeter is only worth what its accuracy figure says. This one prints ±2 per cent in the useful band and, unusually, also prints the worse figure below 70 per cent and under low perfusion, which is where a cheap oximeter quietly stops being a measurement.
- beat: Where it loses: it is a fingertip device, so it is a spot check and not a monitor, and there is no clinical validation study behind the figures, only the maker's specification. The Dr Trust 201 and 202 cost more and may print their own accuracy; until that is read, this is the only card in the branch whose claim can be checked.
- why: Prints its accuracy, including the worse figure for cold hands.

**Dr Trust Professional Series 202 fingertip pulse oximeter, blue**
- what: The Professional 202: the same fingertip reading with respiratory rate on the screen and an alarm that sounds when a reading leaves its band.
- does: Respiratory rate is the addition that earns it: breaths per minute is the number a doctor asks for first in a fever, and it is what a home oximeter usually cannot give. The audio-visual alarm is what you want on a night when someone is ill and everyone else is asleep, and the IP22 rating means a splash will not end it. It costs Rs 100 more than the Signature.
- beat: The sample behind it is 11,254 ratings against the Signature's 20,214, so at almost the same price the better-proven device is the one above. It is also the dearest card here, and like both others it prints no accuracy band.
- why: Adds breathing rate, which a home oximeter usually cannot give you.

### Health and wellness / periods / the-cup
- **branch gate** — A cup with its silicone grade and its capacity printed by the maker, in stock, sold by the maker.

**Sirona Sirona reusable menstrual cup**
- why: Silicone grade and capacity both printed: 15, 25 and 30 ml by size.

### Health and wellness / periods / cramps-and-heat
- **branch gate** — A heat source that prints the temperature it holds and the time it switches itself off.
- **branch emptyHead** — Not checked yet
- **branch empty** — Sustained heat at a steady temperature is what helps cramps, so the product that belongs here is a heat pad that prints the temperature it holds and the time it switches itself off. What is sold instead is a Rs 1,299 belt claiming 'FDA Registered', 'ISO Certified' and 'Gynaecologist Approved' with no register entry behind any of the three - that is exactly the kind of product this category exists to keep off the shelf. Nothing has been read at a maker yet.

### Health and wellness / periods / overnight-protection
- **branch gate** — A product that prints its absorbency in millilitres and the hours it is rated for.
- **branch emptyHead** — Not checked yet
- **branch empty** — The honest answer overnight is absorbency that matches the flow plus a backup layer, not a longer daytime product. What would open this branch: a maker printing absorbency in millilitres and the hours the product is rated for. Nothing has been read yet.

### Health and wellness / periods / period-underwear
- **branch gate** — A maker printing the layers, the millilitres absorbed and the fibre content.
- **branch emptyHead** — Not checked yet
- **branch empty** — Period underwear is the product most often sold on adjectives and least often on numbers. What would open this branch: a maker printing the layers, the millilitres it absorbs and the fibre content. Nothing has been read yet.

### Home air and water / air-purifiers / room-purifiers-by-cadr-band
- **branch gate** — Enough clean air for the room it stands in, with the noise at the lowest speed printed.

**Xiaomi Mi Smart Air Purifier 4 Lite**
- what: An air purifier with a 360 m³/h particle CADR, a three-stage filter and a screen that shows the PM2.5 number as it changes.
- does: In a Delhi December this is the machine that lets you shut the bedroom window and still breathe: 360 m³/h of clean air is enough for a room up to about 25 square metres, which is most bedrooms, and it turns that room over five times an hour. The quiet setting is 33.4 dB, which is a fridge hum and low enough to sleep through, so it runs all night instead of being switched off at bedtime. The 3-stage filter is the part that matters in smoke season: the pre-filter catches the visible dust, the HEPA takes the PM2.5 that the AQI is actually counting, and the carbon layer takes the smell of the stubble smoke.
- beat: It loses on the room it can hold and on the filter bill. A filter is Rs 2,999 from Xiaomi and the maker advises a change every six to twelve months without printing an interval you could turn into a yearly figure, so what a Delhi year costs is your own sum - on a machine that costs Rs 10,999 that is the number to weigh before buying. Its 43 square metres is a small flat's bedroom, not a hall, and at 360 m³/h it will not clear a living room with the door open. It also has no separate carbon weight to speak of, so it handles the smell of smoke but not a room that reeks. Buy it for one room you sleep in; buy the Philips below for a bigger room or an open plan.
- why: Shut the bedroom window in a Delhi December and still breathe, to 25 sq m.

**Philips 3200i Series AC3221/63**
- what: A 520 m³/h purifier with a three-layer NanoProtect HEPA and carbon filter, particle and gas sensors, and a filter-life countdown in the app.
- does: It is the one to buy when the room is big or the flat is open plan. 520 m³/h is half again what the Xiaomi moves, so it holds a 40 square metre living room through a Delhi December evening when the AQI outside is over 400, and the NanoProtect filter is a three-layer stack with a real carbon bed, which is the layer that does the work on smoke rather than dust. 36 W is the printed draw, about 26 units a month if you run it continuously, so the bill is your own tariff times that, and the sleep mode drops the fan and the display so it does not light up the room.
- beat: It loses on the bill and on the night. The filter price is not published on the product page, and 51.5 dB at full tilt is loud enough that you will not sleep next to it on anything above the lowest setting, so in a bedroom it has to be run hard before bed and turned down after. It is also Rs 17,999 against Rs 10,999, for a machine that does the same job in a smaller room. Buy it for the living room or a large bedroom; buy the Xiaomi for a bedroom you sleep in.
- why: Half again the air of the Xiaomi, so it holds a 40 square metre room clean.

### Home air and water / air-purifiers / smoke-and-delhi-winter
- **branch gate** — A carbon bed for smoke, not only a particle filter, with the noise at each speed.
- **branch emptyHead** — No product clears the bar
- **branch empty** — What a Delhi December actually asks for is different from what most purifiers sell: not a bigger HEPA, but more carbon, because the smell and the gases in stubble smoke pass straight through a particle filter. The machines that publish a carbon weight are the ones priced above Rs 40,000, and the ones below it either do not publish one or carry a token layer. Until a machine here publishes both its carbon weight and a CADR that matches a real room, the two picks above are the honest answer and the filter gets changed every winter. The failure this branch is built around: a coverage claim in square feet with no CADR, no filter price and no noise figure - which is what most purifier listings print, because a room size sells and a decibel does not.

### Home air and water / air-purifiers / car-purifiers
- **branch gate** — A published clean-air figure for a cabin, and a size that fits between the seats.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Car purifiers have almost no owners on either marketplace: the best is 4.0 from 18 ratings, and the Qubo is 3.8 from 27. A car cabin is about three cubic metres and a purifier in it is a small HEPA fan, so the honest answer is that the category has not been bought enough for anyone to know which one works. The failure this branch is built around: a coverage claim in square feet with no CADR, no filter price and no noise figure - which is what most purifier listings print, because a room size sells and a decibel does not.

### Home air and water / air-purifiers / replacement-filters
- **branch gate** — The model numbers it fits printed, and the grade stated rather than implied.
- **branch emptyHead** — No product clears the bar
- **branch empty** — What is sold for the popular purifiers is third-party compatibles: 4.0 from 121 ratings, 4.5 from 71. The maker's own filter is the one to buy, and those listings carry few ratings because people replace a filter once a year rather than shop for one. This opens when I can pin the exact filter code for the Xiaomi and Philips units already on the site. The failure this branch is built around: a coverage claim in square feet with no CADR, no filter price and no noise figure - which is what most purifier listings print, because a room size sells and a decibel does not.

### Home air and water / water-purifiers / ro
- **branch gate** — RO for dissolved solids, UV after it for whatever grows in the tank.

**NATIVE By Urban Company M1 Copper, 8 L RO + UV**
- what: A wall-mounted RO purifier with an 8 litre tank, sold by Urban Company under its own Native brand: ten stages of RO, UV, copper and alkaline media, built to take borewell or tanker water up to 2,000 ppm TDS. It is for a Delhi flat where the supply is hard water, or where the tanker and the borewell take turns.
- does: The parts that decide the bill are the filters and the service, and Native is the only one here that puts a number on both: filters rated for two years of use, and a fixed Rs 5,500 service every two years that covers every filter, with electricals and spares covered unconditionally for those two years. That works out at about Rs 2,750 a year for everything except electricity, which is the printed Rs 5,500 divided by the two years it covers, against the open-ended AMC most purifiers land you in. The 2,000 ppm input rating is the number that matters in Delhi: it keeps working through a bad tanker week instead of clogging in a month.
- beat: It costs nearly double the KENT below, and that is the whole argument between them. You are paying Rs 15,499 for a known service bill and a two-year cover on the parts that fail, and you are tied to Urban Company for the servicing, which is fine in a city it covers and a problem if you move. It also runs no TDS adjuster, so every drop is fully RO water: right for a hard supply, less kind to a soft one where you would rather keep the minerals. Cost to own is the machine, Rs 5,500 every two years, and the electricity.
- why: The only purifier here that puts a number on its filters and its service.

**KENT Ace Plus B, 8 L RO + UV + UF**
- what: Kent's mid-range purifier: RO with UV and UF after it, alkaline and copper media, and a TDS controller that keeps some minerals in instead of stripping the water to nothing, in an 8 litre tank with a UV lamp inside it. Twenty litres an hour is enough for a family of four to drink and cook from.
- does: Two things earn it over a cheaper machine. The TDS controller matters on Delhi municipal water, which is already low in dissolved solids: full RO on soft water gives flat-tasting water and sends more of it down the drain, and the controller lets Kent hold some minerals back. The UV LED in the storage tank is the other, because stored water is where a purifier quietly goes bad, and Kent keeps it lit. Kent's service network is also the largest of any purifier brand in India, which is worth real money in a city where the man who changes your filters decides whether you drink clean water.
- beat: It loses on the parts that fail. The warranty is one year, not two, and filters and the AMC are priced by your city rather than fixed, so the Rs 7,989 on the sticker is the start of the bill and not the end of it. Kent does not put a filter cost in front of you the way Native does, and its TDS controller is the reason it suits Delhi's municipal supply and less so a 2,000 ppm tanker. Take this one if the supply is municipal and you want the widest service net for the least money; take the Native above if the water is hard and you want a fixed service bill.
- why: A TDS controller for Delhi's low-solids water, then RO and UV.

### Home air and water / water-purifiers / uv-and-uf
- **branch gate** — UV kills what is alive and leaves dissolved solids alone, so it only works on low-TDS water.
- **branch emptyHead** — No product clears the bar
- **branch empty** — UV alone is the right answer for a Delhi flat on municipal supply that is already low in dissolved solids: it keeps the minerals and wastes no water. The problem is the machines. KENT's UV-only model is rated 4.0 from 7,909 ratings, and the rest of the UV shelf is unbranded. It goes here when one has a real owner base and a service network behind it.

### Home air and water / water-purifiers / gravity-non-electric
- **branch gate** — No pump and no electricity, for a supply already low in dissolved solids.
- **branch emptyHead** — No product clears the bar
- **branch empty** — A gravity purifier is the honest answer where the power is unreliable and the water is soft: nothing to plug in, nothing to break, and a filter you change yourself. KENT's Gold 20 L is the one that sells in volume, at 4.0 from 13,244 ratings, and that is a thin score for a device whose only job is to be trusted. It goes here when one earns it.

### Home air and water / water-purifiers / alkaline
- **branch gate** — An alkaline stage whose maker states what it adds and when the filter needs replacing.
- **branch emptyHead** — Not built yet
- **branch empty** — No alkaline purifier on either marketplace has a rating base worth reading, and none of the makers publishes what the alkaline stage adds to the water or what it does to the RO membrane's life. It stays empty until one does.

### Home air and water / water-purifiers / cartridges
- **branch gate** — The purifier models it fits, the stage it is, and a change interval in litres rather than in months.
- **branch emptyHead** — No product clears the bar
- **branch empty** — RO membranes sell at 3.9 from 2,600 ratings, and the rest of the shelf sits between 3.2 and 3.8. A membrane is the one part where a bad one fails silently, so this waits for a maker that publishes the GPD and the salt rejection rate on the same page.

### Home air and water / humidifiers-and-dehumidifiers / humidifiers
- **branch gate** — A humidifier that holds a set humidity instead of running until the tank empties.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Room humidifiers sit at 3.9 from 1,900 and 4.1 from 2,000 on Amazon, and the cheap ones at 3.9 from 4,100. Not one of them pairs a real ultrasonic plate with a hygrometer that cuts it off, which is the thing that stops a Delhi bedroom going from dry to damp overnight.

### Home air and water / humidifiers-and-dehumidifiers / dehumidifiers
- **branch gate** — A compressor dehumidifier that pulls enough water to matter, with a refrigerant and a pull rate stated.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The only compressor dehumidifiers with owners behind them are the HINISO pair at 4.6 from 607, at 15,990 and up. That is the best in the market and just short of the owners I want, so the card is one spec sheet away: a dehumidifier that cannot pull ten litres a day is a fan with a tank, and I want the pull rate and the refrigerant named before it goes up.

### Home air and water / fans-and-coolers / ceiling
- **branch gate** — A fan that moves the air a room needs, on a motor that does not run up the bill.

**Atomberg Efficio Alpha 1200 mm BLDC Ceiling Fan**
- what: A 1200 mm three-blade ceiling fan on a BLDC motor: about 35 W at full speed where an ordinary induction fan of the same sweep draws 70 to 80 W, a remote instead of a wall regulator, and a row of LEDs on the hub that shows the speed.
- does: 230 CMM of air delivery, which is ordinary-fan territory for a 1200 mm, so the saving is not bought with a weaker breeze. Atomberg rates it under 57 dB, and the speed holds when the voltage drops, which in a Delhi May is most evenings.
- beat: Atomberg gives 1+1 years on this model. The saving is real but smaller than the sticker suggests: 40 W less over eight hours a night is about 117 units a year, roughly 900 rupees at Delhi tariffs, so against an ordinary fan at about half the price it pays back over two summers rather than one. Atomberg advertises about 1,500 rupees a year saved; that figure needs more running hours than the eight a night used here, and at eight hours the honest number is nearer 900. What it is not good for: the remote is the only control, so a lost remote is a nuisance rather than a five-minute fix, and a BLDC fan starts and stops differently from an induction one, which some people never stop noticing. It is also a ceiling fan, so the fitting has to be done properly by someone who knows what a hook and a downrod are.
- why: Full-size air delivery, so the low bill is not bought with a weaker breeze.

### Home air and water / fans-and-coolers / table-and-pedestal
- **branch gate** — A fan that moves air at head height without rattling, on a stand that does not walk across the floor.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Pedestal fans sit at 4.0 from 19,300 and 3.9 from 9,800: nobody loves a pedestal fan, and the ones that sell are the cheapest. A pedestal fan is a motor on a stand, and the pick would be the one that does not rattle at speed three, which none of the listings lets you judge.

### Home air and water / fans-and-coolers / air-coolers
- **branch gate** — Air delivery in m³/h, tank litres and the power draw in watts, with a honeycomb pad rather than straw.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Air coolers sit at 4.0 from 9,300 and 4.0 from 2,600. A cooler's life is the pump and the honeycomb pad, and the listings that sell best describe neither, so there is nothing to argue from but the tank size.

### Home air and water / geysers / storage
- **branch gate** — Tank litres, the wattage and the standing heat loss, with the inner tank's material.

**V-Guard Pebble Shine 15 L Storage Water Geyser**
- what: V-Guard's 15-litre storage geyser in white with a maroon band: a titanium-enriched vitreous enamel lining on a single-weld steel tank, a rust-proof ABS shell, thick PUF insulation and a 2 kW Incoloy 800 element. It is the geyser for a normal bathroom - one shower, a bucket, a morning rush of three or four people - in a flat where the water is hard and the tank has to last.
- does: The enamel lining is what decides how long it lives, because tanks rust and scale from the inside and a glass lining with a magnesium anode standing in for the steel is the difference between ten years and five. V-Guard builds the tank from a single weld line, which it says cuts leakage, and BEE rates it five stars, so the overnight heat loss is low and the morning switch-on is cheaper to run. The dial and the temperature scale sit on the front panel, and the ABS shell stays cool enough to touch in a small bathroom.
- beat: It loses on litres for the money: Rs 10,849 buys 15 litres here, where the V-Guard below gives 25 litres for about Rs 1,600 less. There is no digital temperature readout, so you read hot water off the indicator rather than a number, and 15 litres runs out mid-shower for a family of four. V-Guard's own store sells it at Rs 11,549 with connection pipes and installation included, which is worth weighing against Flipkart plus a plumber. Cost to own is about 2 kW for 20-30 minutes a day, plus an element every few years.
- why: A glass-lined tank with a magnesium anode: that is what stops the rust.

**V-Guard Matteo DG 25 L Storage Water Geyser**
- what: V-Guard's 25-litre storage geyser, the Matteo DG: a digital display that shows the water temperature live, four-layer safety, a five-year inner tank warranty and a BEE five-star rating, in a white body with a black display panel. It is for a bigger bathroom or a hard-water supply, where a 15-litre tank runs out and a cheap tank scales up.
- does: Twenty-five litres is two showers back to back without waiting, which is the whole reason to spend more than a 15-litre box. The digital display is more useful than it sounds: you can see the tank has reached 60 degrees instead of guessing from an indicator light, which is how people end up stepping into lukewarm water. It is rated for hard water, and V-Guard backs the inner tank for five years, so the scale that kills geysers in Delhi and NCR is the maker's problem, not yours.
- beat: It loses on the rating and on the tank story: 4.3 from 9,253 ratings against 4.4 from 1,303 on the Pebble Shine above, and the Pebble names a titanium-enriched vitreous enamel lining where this listing does not. What it wins is litres and money: 25 litres for Rs 9,249, about Rs 1,600 less than the Pebble, with a digital panel that shows the water temperature live. V-Guard's own store sells it at Rs 10,399 with pipes and installation bundled, so weigh that against Flipkart plus a plumber. Take it if four or more people share the bathroom, or two bathrooms draw off one tank.
- why: Twenty-five litres is two showers back to back without waiting for the tank to refill.

### Home air and water / geysers / instant
- **branch gate** — A small tank that heats in minutes for a kitchen or a basin, with the warranty stated.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Havells' Instanio 3 L is the one with owners, 4.2 from 14,600 at 3,549, but the same name is sold in several wattages and builds: the first listing I opened for it turned out to be an 11-rating variant at 4,550. The card waits until the exact variant is pinned, which is the variant trap doing its job rather than a gap in the market.

### Kitchen / cookware / stainless-steel
- **branch gate** — Triply or heavy-gauge steel that spreads heat evenly and does not warp.
- **branch fieldNote** — Swept on 29 Dec 2026: Vinod's, Bergner's and Pradeep's own stores, Kitchen and Home, the marketplaces and the specialist cookware retailers. Three triply kadhais print their construction - Vinod Platinum, Bergner TriPro and Pradeep - and they are the field. The disc-base steel kadhais that fill the marketplaces print a base but no body thickness, which is the fact this branch turns on.
- **rejected: Prestige Platina Popular Kadhai, 26 cm, Rs 1,463** — impact-forged stainless base rather than a triply body, and no body thickness printed; it was the card here before this sweep and it cannot answer the branch's fact
- **rejected: Bergner TriPro triply kadai, 24 cm** — prints 18/10 steel inside and 18/0 outside with an aluminium core, but no body thickness, so it cannot be compared with the two carded pans on the number that decides warping

**Vinod Platinum triply kadai with lid, 26 cm, 3.2 L**
- why: Three bonded layers, so heat spreads instead of burning a ring in the middle.

**Pradeep Triply stainless tasla with lid, 26 cm, 3.25 L**
- why: Prints its body thickness, 2.5 mm, which is what stops a kadhai warping.

### Kitchen / cookware / cast-iron
- **branch gate** — Real cast iron, pre-seasoned, heavy enough to hold heat.

**The Indus Valley Pre-Seasoned Cast Iron Deep Kadai 25 cm, 3.2 L**
- what: A 3.2-litre cast iron kadhai, 25 cm across, pre-seasoned with vegetable oil and carrying no chemical coating.
- does: It is the pan for a family sabzi, a dal, a chicken curry or a batch of pakoras, on gas, induction, in an OTG or over a fire, and it will still be the same pan in twenty years.
- beat: Cast iron is the one pan here with nothing to wear out: no coating to flake, no non-stick layer to scratch, and the maker seasons it before it ships, so it goes on the heat the day it arrives. It holds heat after it comes off the ring and puts iron into the food, which is worth something in a kitchen where most cooking happens in a coated pan. Its buyers give it 4.1 from 3,355, and the complaints are the material's own terms rather than this pan failing: rust if it is left wet, a surface that stays coarse until it has been cooked on enough, and vegetables that darken in a sour or watery dish. What it is not good for: anyone who wants to wash a pan in the sink and leave it to dry, a quick low-fat saute, or a wrist that minds 3.3 kg with a full kadhai in it.
- why: Seasoned iron that improves every year, and it will still be the same pan in twenty.

### Kitchen / cookware / non-stick-pfas-free
- **branch gate** — A non-stick surface that says what it is made of and is free of PFAS.

**Wonderchef Natura Ceramic fry pan, 20 cm, 1.2 L, soft peach**
- what: A small ceramic-coated fry pan for eggs, a tadka, a single dosa: aluminium under a ceramic non-stick layer, on a stay-cool handle.
- does: It is the only pan in this aisle whose coating chemistry is printed. Ceramic is the non-stick that skips PFAS entirely rather than being a PTFE made without PFOA, and the page names what it is free of - PFAS, PFOA, PTFE, lead, cadmium - rather than saying 'non-stick' and stopping. The aluminium body takes induction as well as gas, and at 20 cm and Rs 899 it is the cheapest way into the line.
- beat: Ceramic gives up its release sooner than PTFE: expect a year or two of daily use before eggs start sticking, where a PTFE pan lasts longer but is the thing this branch exists to avoid. It also has no owners behind it - no rating is claimed, because the maker's line is not on Flipkart at all. The 24 cm card above is the same pan with more room for Rs 250 more.
- why: The only pan here that prints its coating chemistry: ceramic, with no PFAS.

**Wonderchef Natura Ceramic fry pan, 24 cm, 1.8 L, soft peach**
- what: The same ceramic pan one size up, for a family breakfast or a curry base that needs room to move.
- does: 24 cm and 1.8 L is the size most Indian kitchens actually reach for, and it keeps the printed chemistry that earns the branch: ceramic over virgin aluminium, named free of PFAS, PFOA, PTFE, lead and cadmium, induction-capable, dishwasher-safe and covered for two years. At Rs 1,149 it is Rs 250 over the 20 cm.
- beat: Same trade as the card above - ceramic releases for a shorter life than PTFE, so it is a pan you replace rather than inherit, and the brand store publishes no rating for it. If you cook for one, the 20 cm is the better buy; if you want a lid and a deeper vessel, the Natura kadhai is Rs 1,499 on the same page.
- why: The size Indian kitchens reach for, same printed ceramic over aluminium, no PFAS.

### Kitchen / cookware / pressure-cookers
- **branch gate** — A body thick enough to hold pressure safely, with a certified valve and a real warranty.

**Hawkins Contura (SSC30) 3 L, stainless steel**
- what: A 3-litre stainless steel pressure cooker with an inner lid, a 6.6 mm sandwich base and a five-year guarantee.
- does: It pressure-cooks dal, rice or a meat curry for three or four people, and it works on an induction ring as well as gas, so it survives a change of hob. Steel also does not react with tamarind or tomato the way aluminium does, so a sour dal keeps its colour and the pot does not pit.
- beat: Stainless steel conducts heat badly, so the whole question in a steel cooker is what sits under it. Here it is a 6.6 mm sandwich, an aluminium core sealed between two sheets of steel, about as thick as a 3-litre cooker gets, and that base is why this one heats across the bottom instead of scorching a ring in the middle. The body and lid are AISI 304, the outer base is magnetic 430 so an induction ring reads it, and Hawkins gives five years with free repair labour for the life of the cooker. Know what it is not: light, cheap or quick to clean. Steel with a base that thick is heavier than the aluminium Classic in this branch and costs twice as much at Rs 2,826 against Rs 1,401, food catches in bare steel if you walk away so it wants soaking rather than scrubbing, and 3 litres is three or four people. Prestige, Butterfly and Vinod all sell 3-litre stainless cookers within a few hundred rupees of this one with buyer averages in the same band, so the extra buys the thicker base and the guarantee rather than the badge.
- why: Dal for three in minutes on a low flame, and it works on induction as well as gas.

**Hawkins Classic Tall CL3T 3 L**
- what: A 3-litre aluminium pressure cooker with an inner lid, a 3.25 mm base and a five-year guarantee.
- does: It takes a dal or rice for three or four people from cold to done in a few minutes on a low flame, and the inner lid lifts off as one piece instead of unscrewing.
- beat: What sets it apart is metal: 3.25 mm of virgin aluminium that spreads the heat instead of scorching one spot, mirror polished inside and out, with Hawkins' five-year guarantee behind it. Mishry tested this 3 L model for over two months in a lab and a home kitchen and scored it 4 out of 5 for both design and usability, calling it economic, sturdy and a good buy for a medium family. Know that it is aluminium, so it is not dishwasher safe and it will not go on an induction ring, and 3 litres is a two-to-four person cooker rather than a family-sized one.
- why: The inner lid lifts off in one piece instead of unscrewing on a hurried morning.

### Kitchen / cookware / bakeware
- **branch gate** — A pan that will not warp at oven heat, with an honest non-stick or bare-metal surface.
- **branch emptyHead** — The figure is printed at one maker; the owners are not
- **branch empty** — Re-read on 29 Dec 2026 including the structured record, and the temperature this branch said nobody prints is printed. Femora's own store sells a borosilicate glass loaf pan, 1800 ml, 30 x 12 x 7 cm, described as oven safe up to 300 degrees C, microwave, freezer and dishwasher safe, with a one-year replacement warranty, at Rs 418 for one and Rs 790 for two - and its carbon steel loaf pan states 232 C. So the gate is answerable at Femora on the glass type and the temperature together. What is missing is owners: Femora's own page carries no rating count at all, and the marketplace listings for the same pan are a different capacity - a 1 L loaf pan on Bigbasket, a 1000 + 1600 ml dish set on Flipkart - so neither count belongs to this SKU. What would fill the branch: a rating count on this exact pan, or another maker that prints the glass type and the temperature and has one.

**Femora Borosilicate glass loaf pan, 1800 ml**
- what: A borosilicate glass loaf pan for a banana bread, a meatloaf or a small bake, at Rs 418.
- does: Borosilicate is the right glass for an oven: it takes the heat shock of a cold batter in a hot oven, and 300 C is well above what a home oven reaches, so the pan is not the limit in a bake. It is also the pan you can serve from and put in the dishwasher, which a non-stick tin is not.
- beat: The listing disagrees with itself on size - 30 x 12 x 7 cm in the description, 27 x 14 x 7 cm in its own dimension drawing - so measure the oven shelf before you buy. And it is glass: no grill, no stovetop, and no drop.
- why: Borosilicate takes cold batter into a hot oven, and you watch the loaf rise.

### Kitchen / small-appliances / mixer-grinders
- **branch gate** — A motor with real wattage for Indian grinding, and a warranty on the motor.

**Bosch TrueMixx Pro 1000 W MGM8842MIN**
- what: A 1000-watt mixer grinder with four jars, lids that lock themselves down, and a blunt pounding blade for dry spices.
- does: It grinds idli-dosa batter smooth in under a minute without warming it, and it will powder a jar of whole spices while you get on with something else, because the lids hold without a hand on them.
- beat: Most grinders in Indian kitchens run 500 to 750 watts. This one is 1000 watts of copper winding with an overload cut-off, and an independent index scores it 90 out of 100, third of the thirty-three grinders it lists and second of the twenty-six mixer grinders. A separate review that tested it with a tachometer and a decibel meter found the wet grinding better than most and the service a doorstep pickup. Know what it is not: a continuous-duty machine. The motor is rated for 30 minutes with rest cycles, so a long batter session has to be broken up, the blender jar is plastic rather than steel, it is loud at 95 to 100 dB in that test, and the chutney jar leaves coarse bits.
- why: Grinds idli-dosa batter smooth in under a minute without warming it.

### Kitchen / small-appliances / air-fryers
- **branch gate** — A basket big enough for a family portion, with heat that circulates evenly.

**Philips 1000 Series Airfryer NA120/00**
- what: A 4.2-litre air fryer with a dial for time and a dial for temperature, at 1500 watts.
- does: It turns out a batch of fries or nuggets evenly in about ten minutes without a pan of oil, and the basket and tray go straight into the sink.
- beat: An independent index scores it 90 out of 100, second of the thirty-five air fryers it lists, which is a real placing for a 4.2 litre basket, and a reviewer who tested it found the cooking even across the basket and the matte finish solid. Philips gives two years on it. Know what it is not: a family machine or a machine you can watch. There is no window to see the food through, the timer dial is marked every ten minutes so a three-minute or fifteen-minute cook is guesswork, and 4.2 litres suits two to four people rather than five. At 1,500 W it uses about 1.5 units, roughly 11 to 12 rupees, for an hour at full power.
- why: Fries or nuggets in ten minutes without a pan of oil, basket to the sink.

### Kitchen / small-appliances / kettles
- **branch gate** — A steel body, a concealed element and a cut-off that works.

**Havells Aqua Plus 1.2 L Electric Kettle**
- what: A 1.2-litre electric kettle with a stainless steel interior and a double wall that stays cool on the outside.
- does: It boils two or three cups in a couple of minutes with no plastic touching the water, and it switches itself off when it is done.
- beat: What matters in a kettle is what touches your water: a 304 stainless interior behind a cool outer wall, boil-dry protection and a two-year warranty. An analysis of more than 1,700 verified reviews for this model found the cool-touch exterior and the auto shut-off both hold up, and buyers reporting daily use for one to five years without failure. Know what they complain about: the cord is short at 40 to 45 cm, which is the single most common criticism and sends people to an extension cord, 1.2 litres is two or three cups so chai for four means two boils, the spring-loaded lid needs force to hold open while filling, and a small share under five per cent report it occasionally not heating on the first switch-on, which the warranty covers.
- why: Boils two or three cups in minutes with no plastic touching the water.

### Kitchen / small-appliances / ovens
- **branch gate** — Even heat across the cavity, with a capacity that fits your trays.

**AGARO Marvel 30 L OTG 33393**
- what: A 30-litre oven toaster grill with six heating modes, a fan behind the element and a motorised rotisserie rod.
- does: It bakes a nine-inch cake or a tray of muffins without you standing over it, roasts a whole chicken on the turning rod, and takes a standard baking tray, which the small toaster ovens will not.
- beat: Most toaster ovens are 9 to 20 litres with one element and no fan, so a cake browns on top while the middle stays raw. This one has the 30-litre cavity, six modes, the fan and the motorised rod, and at Rs 4,999 it is the cheapest way into a cavity that takes a full cake tin. Know that its evidence is the listing's buyers rather than a test: 1,548 ratings at 4.3, and the complaint that repeats is that the body and the glass door run very hot in use, so give it room and keep it away from a wall. No independent test of this 30 L Marvel exists in the indexes I use, and the AGARO model those indexes do score is a different oven, so this card does not borrow that score.
- why: Bakes a nine-inch cake or roasts a chicken, and takes a standard tray.

### Kitchen / storage-and-bottles / steel-bottles
- **branch gate** — Double-walled steel that keeps a litre at temperature through a working day.

**Milton Aura 1000 thermosteel bottle, ISI certified, 1000 ml**
- what: A one-litre steel flask with a double wall, a vacuum gap and a copper coating between the two skins, sealed by a screw lid with a carry strap.
- does: It holds a litre of water at temperature for most of a working day, which is the job: the copper layer is there to stop heat crossing the vacuum gap by radiation, and it is the difference between a flask that is still cold at four o'clock and one that is merely not warm. The ISI mark is the one claim here that a third party checked rather than the maker.
- beat: Where it loses: a litre of steel weighs about a kilo full, so it is a bag bottle rather than a desk bottle, and the wide body does not fit a car cup holder. The coating is a finish, not armour, so a drop on a hard floor dents the outer skin and a dent can break the vacuum seal. At Rs 903 it costs three times a plastic bottle that does the same job badly. Suits someone carrying water to an office or a site all day, not someone who wants a light bottle for a walk.
- why: Holds a litre at temperature most of a working day, on an ISI-certified body.

### Kitchen / storage-and-bottles / plastic-bottles
- **branch gate** — Food-grade plastic with a lid that seals, and the food-grade claim traced to its source.

**Milton Hector PET water bottle, 1 litre**
- what: A one-litre plastic bottle that costs what a bottle should, with a buyer record big enough to trust.
- does: It carries a litre of water, seals with a screw lid and a silicone washer, and takes being dropped in a school bag. It is the bottle for a desk or a commute where a steel flask is more than the job needs, and at this price losing one is not a disaster.
- beat: The case is the record rather than the plastic: 35,103 ratings at 4.4 with 2,145 written reviews is the largest sample in this branch by an order of magnitude, and the one-star share is 3.9 per cent. Two limits belong on the card rather than under it. The food-grade statement is collection-level - Milton says its PET and PP collection is food-grade and FDA-approved, not that this bottle is - and the maker's own Hector page describes the PP version while the listing sells the PET one, so a reader who clicks through will find a different material described. And no maker in this market prints a smell-resistance figure, so that half of the branch gate is unmet rather than met.
- why: A litre, leakproof, BPA-free, with 35,103 buyers behind it at Rs 249.

### Kitchen / storage-and-bottles / glass-containers
- **branch gate** — Borosilicate glass that takes a microwave and a freezer, with lids that seal.

**Borosil Klip N Store set of 3**
- what: Three clip-lidded containers in Type 3.3 borosilicate, the glass whose numbers Borosil prints rather than names.
- does: It goes from fridge to microwave or oven without cracking at ordinary cooking temperatures, seals with a clip lid rather than a push-on one, and stacks square so it takes less shelf than round boxes. The maker's own sheet still warns that a sudden change can break a vessel, so it is not indestructible.
- beat: Nothing else in this branch has a buyer record at all, so this is carded on a thin 98 rather than on a large crowd - and the count is on the face so nobody mistakes it for a popular product. What makes it the pick is the documentation: Borosil prints an expansion coefficient, a strain point and a hydrolytic class, which is the difference between borosilicate as a word on a box and borosilicate as a measured material. A cheaper set will say 'borosilicate' and print none of it.
- why: Type 3.3 borosilicate with the expansion and heat figures printed, not just named.

### Kitchen / storage-and-bottles / lunch-boxes
- **branch gate** — A box that keeps courses apart and does not leak in a bag.

**Milton Legend Deluxe insulated tiffin box, 2 x 400 ml**
- what: Two 400 ml steel containers stacked inside an insulated plastic shell with a carry strap, so a hot lunch stays hot until one o'clock without a microwave.
- does: It keeps the two courses apart in their own sealed containers, which is the thing a single steel box cannot do: dal in one, rice in the other, no mingling on the walk to work. The insulated shell is what a plain tiffin lacks - steel alone loses heat in twenty minutes, and this holds it for a few hours.
- beat: Where it loses: the shell is plastic, so it cannot go in a microwave or an oven, and the containers must come out of it to be reheated. Two 400 ml containers is a modest lunch; a full meal for a big eater wants the three-container set at Rs 954. The strap is short and the whole thing is bulkier in a bag than a flat box. Suits someone who leaves home with a cooked lunch and eats it four hours later.
- why: Keeps dal and rice in their own sealed containers, so nothing mingles.

### Kitchen / dinnerware / dinnerware-ceramic
- **branch gate** — A set whose material and care are printed, that you can add a plate to later.

**The Table Fable Azure porcelain dinner set, 13 pieces**
- what: A 13-piece porcelain dinner set in a pale sky blue with a hand-thrown ring detail: four 10-inch dinner plates, four 7.5-inch quarter plates, four katoris and a serving bowl, all microwave and dishwasher safe.
- does: Three things make this the set to buy in a market of unbranded four-packs. The material is stated as porcelain rather than the vague "ceramic" the marketplace uses, and porcelain is the denser body that does not craze in a dishwasher. The finish is glossy and the care instructions are printed, so a buyer knows it will survive both the microwave and the machine. And the store sells single plates at Rs 900, so a set can be extended or repaired one piece at a time instead of being thrown away when one plate chips - which is the thing that actually happens to a dinner set in a house with a sink.
- beat: Where it loses: Rs 7,500 is four to five times an unbranded 13-piece set, and nothing here is rated by anyone, so the money is buying a stated material and a shape rather than a record. The katoris are small at 3.6 inches, which is a dal portion rather than a serving. And hand-glazed porcelain varies piece to piece - the maker says so in its own copy - so a buyer who wants six identical plates should expect slight differences, not a defect.
- why: Porcelain, stated as porcelain, so it takes heat and a dishwasher without crazing.

### Kitchen / dinnerware / melamine
- **branch gate** — A melamine that is food-grade and rated for hot food, with a print that does not lift.
- **branch emptyHead** — The big samples still print no food-grade claim
- **branch empty** — Read again on 29 Dec 2026, this time looking for a name behind the volume. Flipkart's own brand is now the biggest seller in the aisle: the SmartBuy Emerald Bloom 40-piece at Rs 1,498 carries 4.2 from 16,693 ratings, and its specification table prints dishwasher safe, freezer safe and stain resistant - and microwave safe: no. It prints no food-grade claim and no hot-food claim. Sigri-wala's 40-piece at Rs 1,410 carries 4.3 from 5,731 and the same gap. The branded sets are still the other way round: Cello's Flavia Grace, 31 pieces at Rs 1,899, reads 4.2 from 38 ratings, and its Magneta Onex, 40 pieces at Rs 2,399, reads 4.3 from 15. So the choice is still a name with no sample or a sample with no food-grade claim, and this branch's gate asks for exactly that claim.

### Kitchen / dinnerware / steel
- **branch gate** — Food-grade steel heavy enough not to bend in the hand, with rims that stay round.

**Wonderchef Verona SS304 dinner plates, 30 cm, set of 6**
- what: Six 30 cm dinner plates pressed from 304 stainless steel at 0.6 mm, mirror polished, sized for a full thali rather than a single serving.
- does: It takes a hot dal, a knife and a dishwasher without chipping, staining or holding a smell, which is what steel buys over melamine and what melamine buys over ceramic. The 304 grade is the one that does not rust or pit in Indian kitchens; cheaper plates are often 201, which spots within a year.
- beat: Where it loses: 0.6 mm is the light end for a dinner plate, so it will flex a little under a hand pressing hard on it and it dents more readily than a 0.8 mm plate; the maker's phrase is warp-resistant, and the number is the thing to judge it by. Steel also gets hot in a microwave, so these are plates for serving, not for reheating. Suits a household that wants a stack of plates that outlives a set of crockery, and Rs 333 a plate is honest for 304.
- why: Takes a hot dal, a knife and a dishwasher without chipping or holding a smell.

### Kitchen / wrap-and-foil / foil
- **branch gate** — Thick enough to line a tray without tearing, with the micron printed.
- **branch desc** — The foil that lines a tray or wraps a chapati, in the thickness the maker prints.

**ALU ALU Aluminium foil, 11 micron, 18 m roll**
- what: An 18 metre roll of 11 micron aluminium foil, at Rs 301 - about Rs 17 a metre.
- does: Eleven micron is the thickness that matters: thinner foil (9 micron and under) tears along the fold when you line a tray or wrap a chapati, and thicker catering foil is stiff enough that it will not sit into a corner. This is the kitchen weight, and it is the same 11 micron the supermarket rolls print.
- beat: It is not microwaveable and the record says so - metal in a microwave arcs, so this is for the oven, the tray and the fridge, not the microwave. No owner count anywhere, so nothing rests on other buyers, and 18 m is about three months of daily use for a family.
- why: Eleven micron is thick enough not to tear along the fold when you line a tray.

### Large appliances / refrigerators / side-by-side
- **branch gate** — The biggest fridge a normal kitchen takes, so the freezer litres and the build decide it.
- **branch emptyHead** — Not decided yet
- **branch empty** — Four side by sides are read and none is picked yet: LG GL-X257AMC3 (630 L net, 3 star BEE, 524 units a year, Rs 1,90,990), Bosch KAN92VI35I (658 L gross, listed 5 star, no net figure published, Rs 1,29,420), Hitachi R-W720FPND1X (638 L, listed 5 star, Rs 1,52,900) and Samsung RS76CG8003S9HL (653 L net, 3 star, no price verified). The BEE label figures for the Bosch and the Hitachi are not yet read, and without them the running cost - the number this branch turns on - cannot be compared. Nothing is carded until it can.

### Large appliances / refrigerators / french-door
- **branch gate** — Two doors and wide shelves: only worth it if the kitchen has the width for it.
- **branch emptyHead** — Not checked yet
- **branch empty** — A French door is the widest fridge most kitchens can take. This branch opens when a French door has been read against the side by sides it competes with, not before.

### Large appliances / refrigerators / convertible
- **branch gate** — The conversion modes named, with what each one does to the litres.
- **branch desc** — Can a fridge switch between fridge, freezer and both, and how much space does each mode actually give you?
- **branch emptyHead** — Not checked yet
- **branch empty** — The convertible branch reopens when a convertible has been compared against the side by sides and double doors at the same money, on freezer litres, build and finish.

### Large appliances / refrigerators / double-door
- **branch gate** — A double door at 250 to 400 litres: units a year and freezer litres are what separate them.
- **branch emptyHead** — Not checked yet
- **branch empty** — The double door cards were pulled on 29 Dec: at 236 to 256 litres they were entry-level appliances answering a question this category is not asking. The branch reopens with a double door that would be the best of its kind.
- **rejected: Samsung RT34HG5A23BXHL 330 L 3 star** — The better fridge on this branch's own axis: 210 units a year and a 75 litre freezer against this card's 202 and 53, and Samsung prints twin cooling and the same digital inverter. It is not carded because no seller in India names it at a price - Flipkart returns a title with no price, Amazon is unreachable from here, Reliance Digital and Croma list the 330 litre class only under older SKUs, and Smartprix shows an MRP. A better fridge with no named price is a lead, not a card.

### Large appliances / refrigerators / single-door
- **branch gate** — For a second fridge, a small flat or a rented room, not the main fridge for a family.
- **branch emptyHead** — Not checked yet
- **branch empty** — A small fridge for a second kitchen, a small flat or a rented room. The 201 litre card was pulled on 29 Dec because it was answering this question while the page was being read as a main-fridge category.
- **rejected: Samsung RR21H2H25S8 189 L 5 star** — Samsung's own sheet and the BEE register both print 189 litres at 115 units a year, which is twelve litres less than this card for four more units, and its freezer is smaller again. Read on Samsung India and in the register; not carded because it loses both numbers this branch is decided by.

### Large appliances / washing-machines / front-load
- **branch gate** — Capacity in kg and spin speed printed, with the water and energy per cycle, and a drum warranty in years.

**LG AI Direct Drive Front Load, 9 kg, FHP1209Z5M**
- what: A 9 kg front loader with LG's direct-drive motor: the drum is driven from the back of the drum itself, with no belt and no pulley between the motor and the load, which is the whole mechanical argument for it.
- does: Nine kilos is a week of clothes for four people in one load, and the direct drive is what makes the drum balance a heavy load without the thump a belt-driven machine gives when a duvet lands on one side. The steam cycle is the part that earns its keep in an Indian winter: it is the allergy and dust-mite cycle, not a gimmick.
- beat: The merit case is mechanical, not popular: no belt to stretch or snap, no pulley bearing to wear, and LG warrants the motor for ten years, which is the part that normally fails. What it is not: ten years is the motor only, not the machine, and the AI sensing that adjusts the wash works in three cycles out of the list. A front loader also means longer cycles and a door gasket that needs drying, and at 42,990 it costs more than the Bosch at 29,390 for two kilos less, so the extra buys capacity and the motor rather than a better wash.
- why: Nine kilos is a week of clothes for four, balanced without the thump of a belt drive.

**Bosch Series 2 Front Load Washing Machine, 7 kg, WAJ24266IN**
- what: A 7 kg front loader with an in-built heater and a steam cycle, in silver. This is the machine for a household that wants clothes washed gently and rinsed properly without pouring a bucket of water at every load, and that can give it a permanent inlet connection and a level floor.
- does: The drum tumbles rather than agitates, so the same wash uses a fraction of the water a top loader needs and puts far less strain on the weave; a shirt washed here lasts longer than the same shirt washed in a top loader. The in-built heater is the part that matters most day to day: it holds a genuinely hot wash, which is what lifts oil and sweat out of cottons and what sanitises towels. Bosch's build is the reason it sits first here - a brushless motor, a quiet spin, and a door and drum assembly that stays true over years rather than months.
- beat: It is the value pick and it loses to the LG above on capacity, on features and on how it looks: 7 kg against 9, no steam refresh worth the name, no app, and a silver box with a knob where the LG has a black glass front and a touch panel. What it wins on is simplicity and money - Rs 29,390 against Rs 42,990, a Bosch drum and door assembly that stays true for years, and no software deciding your cycle. Take it if the loads are simple and the budget is the point.
- why: Tumbles rather than agitates, so a shirt lasts longer and the water bill is small.

### Large appliances / washing-machines / top-load
- **branch gate** — Capacity in kg, the wash system named (agitator, pulsator, impeller) and a lint filter you can reach.

**LG 7.5 kg 5 Star Top Load Washing Machine, T75VBMB1Z**
- what: A 7.5 kg fully automatic top loader with LG's inverter motor and TurboDrum, in middle black. This is the machine for a household that wants to drop clothes in from the top, needs no plumbing work to install it, and washes a full family load in one go.
- does: The inverter motor is the part that decides how long the machine lasts and how loud it is, and it is the reason this one sits first: it has no brushes to wear out and it spins up smoothly instead of thumping. TurboDrum moves the water in a stronger current than a plain pulsator, which is what actually shifts mud and grime out of cotton rather than just wetting it. The 7.5 kg drum takes a family's daily load plus a bedsheet, and a top loader lets you add a forgotten sock mid-cycle, which a front loader does not.
- beat: It loses to a front loader on water and on gentleness - a top loader uses several times the water per wash and works the fabric harder, so it is the wrong choice for delicate clothing. Among top loaders, Whirlpool and Samsung machines that clear the same numbers cost about the same; LG wins on the motor and on how far its service reaches. The 98,473 is the count on this TurboDrum listing rather than a per-model figure, and it is the largest in the category. Cost to own is water and power - the inverter motor keeps the power modest, but you will use noticeably more water than a front loader every single wash.
- why: A motor with no brushes to wear out, which is why it should still run in ten years.

### Large appliances / washing-machines / semi-automatic
- **branch gate** — Wash kg and spin kg printed separately, with the spin speed, in a body that will not rust on a wet floor.

**Samsung 7.5 kg 5 Star Semi Automatic Washing Machine, WT75B3200GD/TL**
- what: A 7.5 kg semi automatic with separate wash and spin tubs, an Air Turbo drying cycle and a rust-proof body. This is the machine for a rented flat, a home with no permanent inlet, or a house that loses water pressure - you fill it yourself and it needs nothing but a drain.
- does: Two tubs do two jobs properly: the wash tub soaks and agitates, and the spin tub dries far harder than any top loader's spin, so clothes come out close to line-dry and dry in a fraction of the time in monsoon. Air Turbo pushes air through the spin tub, which is what keeps a heavy load from sitting damp. Because nothing is plumbed in, it works through a water cut, moves house with you, and can be repaired by any local technician.
- beat: It loses to a fully automatic on effort - you fill it, you drain it, and you move the clothes across by hand, every single load. Whirlpool's ACE Wash Station sits at the same numbers at 4.4 from 36,630 ratings and adds a collar scrubber, which is the better pick if shirt collars are your problem; Samsung wins on the drying cycle and on a body that resists rust in a wet bathroom. The 51,027 is the count across Samsung's 7.5, 8 and 8.5 kg semi automatic listings rather than this model's own. Cost to own is low and predictable: no filters, no service contracts, and repairs are cheap because the mechanism is simple.
- why: Two tubs, two jobs: one washes, the other spins harder than any top loader.

### Large appliances / washing-machines / washer-dryer
- **branch gate** — Wash kg and dry kg printed separately, because they are never the same number.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Washer dryers do not have the buyer base that plain washers do: the best count in the category is LG's 11 kg at 387 ratings, and nothing in the branch has the record behind it that would let a card stand. A washer dryer is two machines in one body, and the ones on sale here are mostly washers with a drying cycle bolted on, so the branch stays empty rather than being filled with a machine whose dry half nobody has vouched for.
- **rejected: LG 11 kg washer dryer** — 4.3 from 387 ratings: a good rating, too few buyers
- **rejected: LG 10.5 kg washer dryer** — 4.4 from 143 ratings: a good rating, too few buyers
- **rejected: IFB 7 kg steam wash** — 4.3 from 1,198 ratings: a washer, not a washer dryer

### Large appliances / air-conditioners / split-inverter
- **branch gate** — Tonnage, ISEER and star rating printed, with the running cost at a stated tariff.

**Panasonic EU 8-in-1 Convertible 1.5 Ton 5 Star Inverter Split AC**
- what: A 1.5 ton five-star inverter split with a copper condenser and a PM0.1 filter, built for Indian summer heat.
- does: It holds a bedroom at temperature without the on-off swing of a fixed-speed unit, and the finer filter is the part that matters in Delhi from October to February, when the air itself is the problem.
- beat: The case for it is running cost and filtration together: a five-week tested review of the 1.5 ton five-star Panasonic convertible measured the highest ISEER in its group at about 5.80 and the lowest running cost of the six units at a settled 24 degrees, and it carries a PM 0.1 filter and nanoe-X, which is the part that matters in Delhi from October to February. What it is not: quick to service. The same review scored after-sales at 5.4 out of 10, with slow installation and repair in some cities, and found cooling slower than the LG at 45 degrees. It also costs more than the Carrier for similar cooling.
- why: Holds a bedroom at temperature without the on-off swing, with a finer filter for Delhi.

### Large appliances / air-conditioners / window
- **branch gate** — Tonnage and star rating, with the cooling capacity in watts and the window opening it needs.

**Carrier ESTRELLA GXi 1.5 Ton 5 Star Inverter Window AC**
- what: A 1.5 ton window AC with an inverter compressor, a 5-star 2026 BEE label at ISEER 3.8, R32 refrigerant and a dust filter.
- does: It cools a bedroom from a window opening and holds the temperature by slowing the compressor instead of switching it off and on, which is the part you hear at night and see in the bill.
- beat: A window unit is the right answer when the room has a window and nowhere to hang a split, and this is the cheapest 5-star inverter one I could stand behind: ISEER 3.8 on Carrier's own spec sheet, R32 refrigerant, and a stated working range to 52 degrees, which matters in a Delhi summer when the wall behind the unit is in direct sun. It also lists a blue anti-corrosion coating on the coil, which is the thing that rusts first on a window machine. What it is not: quiet. Carrier's own spec gives 56 dB on high and 54 on low, which is loud for a bedroom, and the only filter is a dust filter, with no carbon or electrostatic stage, so it does nothing for smell or smoke. It takes the window, and no independent test of this exact model exists that I could find.
- why: Cools a bedroom and holds it by slowing the compressor instead of stopping.

### Large appliances / air-conditioners / cassette
- **branch gate** — Capacity in tonnes with the ceiling cut-out dimensions and the airflow pattern printed.
- **branch emptyHead** — No product clears the bar
- **branch empty** — No cassette unit on any marketplace carries a rating and a count I can point at, so this branch is empty. Cassette ACs are sold through installers rather than listed, and the split units that do carry counts are not cassette machines.

### Large appliances / air-conditioners / portable
- **branch gate** — Cooling capacity in watts or BTU with the exhaust kit included, and a drain route for the condensate.
- **branch emptyHead** — No product clears the bar
- **branch empty** — What sells as a portable AC in India is mostly a personal air cooler: the best-rated is a 4-litre cooler at 3.4 from 22 ratings, and the rest sit under 3.4 with a handful of ratings each.

### Large appliances / microwaves-and-ovens / solo
- **branch gate** — Cavity litres, microwave wattage and the turntable diameter printed, with no grill or convection claimed.
- **rejected: LG 20 L Solo (MS2043BP)** — 4.3 from 14,096 ratings at Rs 7,690: no clean maker frame yet
- **rejected: Samsung 23 L Solo (MS23A3513AK)** — 4.4 from 3,333 ratings at Rs 8,250: Samsung's frames are black-ground renders

**Panasonic NN-ST26JMFDG 20 L Solo Microwave Oven**
- what: A 20 litre solo microwave with 800 W of power, 51 auto cook menus written for Indian food, a vapor-clean cycle and a child lock.
- does: It reheats, defrosts, warms milk and boils, and the auto cook menus take the guesswork out of dal, rice and sabzi, which is what most kitchens actually use a microwave for.
- beat: The reason to pick this one over the cheaper solos is power and the menu: 800 W against the 700 W of the LG that used to sit here, which is the difference between a plate that is hot at the edges and cold in the middle, and 51 auto cook menus against LG's 45. The vapor-clean cycle is the other part worth having, because the inside of a microwave is the thing nobody wants to scrub. What it is not: a second oven. It cannot grill or bake, 20 litres is tight if you cook for four, and the warranty is one year on the machine with one year on the magnetron, which is the part that fails.
- why: Reheats, defrosts and boils, with auto menus for dal, rice and sabzi.

### Large appliances / microwaves-and-ovens / grill
- **branch gate** — Grill wattage and microwave wattage printed separately, with the cavity litres.
- **rejected: Samsung 23 L Grill (MG23A3515AK)** — 4.3 from 2,754 ratings at Rs 9,350: frame is a black-ground render
- **rejected: LG 21 L Tandoor Grill** — 4.4 from 4,255 ratings at Rs 12,990: no clean frame found

**Samsung MG23A3515AK Grill Microwave Oven, 23 L**
- what: Samsung's 23-litre grill microwave in black, with a ceramic enamel cavity, 800 W of microwave power and an 1100 W sheath grill, run by a button panel and a dial. It is the machine for a kitchen that wants to brown as well as heat: grilled sandwiches, tikka, paneer, chicken pieces, cheese on toast.
- does: The ceramic enamel cavity is the real difference from a Rs 7,000 solo. It does not scratch or discolour the way painted steel does, Samsung warrants it for ten years, and splatter wipes off with a damp cloth instead of soaking. 800 W against the solos' 700 W takes a minute off a full plate, and the grill element browns the top of a dish instead of steaming it, which is the whole point of the branch. Browning Plus and keep-warm are the two functions that keep being used after the novelty passes.
- beat: It loses on money and on counter space: Rs 9,350 buys a solo and change, and 23 litres is a big box - measure the shelf before you commit. It is also not a convection oven, so no baking; a four-week tested review scores it 7.7 out of 10 and says plainly that cakes, cookies and pizza bases are off the table. The other thing that test found is worth knowing before you buy: the grill is a single heater, so anything you want browned on both sides has to be flipped by hand, and the wattage printed on the sticker and the wattage in the retailer listing do not agree, so trust the sticker. It measured 54 dB, which is normal for a microwave and noticeable in a small kitchen. Cost to own is electricity plus, eventually, a grill element, and the ceramic cavity means no re-coating later.
- why: A ceramic cavity that does not scratch or discolour the way painted steel does.

### Large appliances / microwaves-and-ovens / convection
- **branch gate** — Convection temperature range and microwave wattage both printed, with the accessories listed.

**LG 28 L Convection Microwave Oven, MC2886BRUM**
- what: A 28 litre convection microwave with a quartz heater, LG's 251 auto-cook menu tuned to Indian food, and a ghee-setting program that works in about twelve minutes. This is the oven for a kitchen that wants to bake, grill and reheat from one box rather than buy a microwave and an OTG.
- does: Convection means it moves hot air, so it bakes - cakes, biscuits, tandoori, a whole chicken - where a solo microwave only heats water inside food and a grill only browns a surface. This one adds a motorised rotisserie that turns the bird in front of the element so it browns all round without you opening the door, and Diet Fry, LG's name for cooking with little or no oil on the same hot-air fan. The stainless cavity wipes clean instead of staining, and 28 litres takes a full tray, which the 20 litre boxes cannot.
- beat: A convection microwave is two appliances in one box: a microwave for the everyday reheat and a fan-driven oven for baking and grilling, which is why it costs more than a solo and less than an oven plus a microwave. This one adds a rotisserie, so a whole chicken turns under the element. An independent index scores it 84 out of 100, fifth of the fifteen ovens it lists and third of the three rotisserie convection models, which is a fair placing rather than a triumph. Its weakness is the warranty and the price of the extra: one year, where a solo from the same brand gets the same single year, and the rotisserie model costs about 2,500 more than LG's own 28 L convection without one for the same score, so the rotisserie has to be something you will actually use.
- why: Moves hot air, so it bakes a cake or a chicken, which a solo microwave cannot.

### Large appliances / microwaves-and-ovens / built-in-ovens
- **branch gate** — Cavity litres, the cabinet cut-out and the total wattage, plus the ventilation gap needed.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The ovens worth buying here are countertop units, like the IFB 28 L at 4.4 from 83,293. The built-in ovens on the marketplaces sit at 4.2 with a few hundred ratings, not yet enough of a record to recommend.

### Large appliances / dishwashers / freestanding
- **branch gate** — Place settings and litres per cycle printed, with the drying method named.

**Bosch SMS66GW01I Free Standing Dishwasher, 14 Place Settings**
- what: A 13 place setting free standing dishwasher with a kadhai cycle built for Indian cooking and no pre-rinse step. This is the machine for a household that cooks with oil and masala daily and wants the vessels, not just the plates, to come out clean.
- does: The kadhai and intensive programs run hotter for longer, which is what lifts burnt-on masala and oil film that a European eco cycle leaves behind, and no pre-rinse step means you scrape and load instead of standing at the sink first. Bosch's own sheet puts it at 14 place settings, 9.5 litres of water on the eco cycle and 228 kWh a year at 220 washes - less water than washing the same load by hand. It has a built-in water softener, so hard water does not scale the elements the way it does on machines without one, and Bosch warrants the tub against rust-through for ten years.
- beat: Fourteen place settings is the size that makes a dishwasher worth having: a day of dishes for four people fits in one load, so it runs once, at night, on the cheap tariff. Bosch's own build is the reason it is here rather than the price: the spray arms and the filter are serviceable, and the salt and rinse-aid dosing is adjustable, which is what a hard-water city needs. What it is not: free. Detergent, salt and rinse aid come to 200 to 400 rupees a month for a family, and the machine only pays that back against running a tap. Service is the other cost: Bosch is better than most, but parts for a rare breakdown can take a week outside the big cities, and owners of older machines describe the service as good at first and less attentive later.
- why: Kadhai and intensive programs run hotter for longer, which lifts burnt-on masala.

### Large appliances / dishwashers / built-in
- **branch gate** — Place settings with the cut-out width, height and depth, and the water and energy per cycle.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The dishwasher to buy is the Bosch 13-place freestanding at 4.3 from 5,384, and it is in the freestanding branch. The built-in units here carry a few hundred ratings at 4.2 or lower.

### Large appliances / dishwashers / tabletop
- **branch gate** — Place settings and litres per cycle, and whether it needs a tap or carries its own tank.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The best tabletop listing is 4.1 from 620 ratings at Rs 34,990, and the cheaper 8-place machines sit at 4.0 from 5,314 to 7,467 ratings. The gate asks for place settings and litres per cycle, and whether the machine needs a tap or carries its own tank - the fact that decides whether it can live in a rented kitchen. None of the listings read prints litres per cycle. What would open this is a tabletop machine whose maker prints water consumption per cycle and the tank-or-tap answer.

### Large appliances / chimneys-and-hobs / chimneys
- **branch gate** — Suction in m3/h with the pressure, the filter type, the duct diameter and the noise figure in dB.

**Faber Hood Coral BLDC HC SC FL BK IN 60-T, 1500 m3/hr**
- what: A 60 cm wall-mounted chimney with 1500 m3/hr of suction, a BLDC motor and Faber's filterless auto-clean cycle. This is the one for a kitchen that actually fries and tempering that smokes - the suction rating is the number that decides whether the smell leaves the room or settles on the cabinets.
- does: 1500 m3/hr is the top of the domestic range, and it is the difference between a chimney that clears a tadka and one that merely looks like it is trying. The BLDC motor is the part that matters day to day: it draws noticeably less power than a conventional motor at the same suction and runs quieter, so you can leave it on through a long cooking session without the noise driving you out of the kitchen. Filterless auto-clean means the oil runs into a collector instead of clogging a mesh filter you have to degrease by hand.
- beat: The case for it is the motor: a BLDC unit at 1,500 m3/hr that pulls hard on the first three speeds and is quiet enough to talk over on them, with auto-clean so the oil does not become a job. An independent score of 86 out of 100 puts it fifth of the 28 chimneys that reviewer lists and second of the nine T-shape wall-mounted ones, which is a real placing rather than a badge. What it is not is the value: the Elica 60 cm 1,500 m3/hr BLDC filterless costs about 1,431 less and scores two points higher on the same scale, so at 17,430 this is the one to buy if you want Faber's service network and the black T-shape look, not if you want the most suction per rupee.
- why: The top of the domestic range: the difference between clearing a tadka and looking.

**Faber Hood Sydney IN HC SC FL 60, 1200 m3/hr**
- what: A 60 cm curved-glass chimney with 1200 m3/hr, touch and gesture controls and Faber's auto-clean. This is the buy for a normal Indian kitchen: enough suction for daily cooking, a shape that suits a standard 60 cm hob, and one cup to empty instead of a mesh filter to scrub.
- does: 1,200 m³/hr is the number that matters in an Indian kitchen: it is enough to pull smoke off two or three burners at once, so frying at high heat does not end with the alarm going off. The hood is filterless, which means there is no mesh to soak and scrub - the oil that would clog a baffle collects in a cup you empty - and the auto-clean cycle runs heat over the blower so what does settle burns off and drains. Touch and gesture controls mean a greasy hand never touches the panel.
- beat: It loses to the Coral BLDC above on running cost and on motor life: the Coral's brushless motor is the more efficient of the two, and it carries a longer motor warranty. What Sydney wins is price - Rs 11,780 against Rs 17,430 - and a simpler filterless body with one cup to empty. An independent review of this 60 cm 1,200 m3/hr model is honest about the limits: it puts noise at 58 to 65 dB, quiet on low and noticeable on high, says it is a chimney for daily Indian cooking rather than heavy frying, and notes that installation is charged on top and that the noise figure varies between sources. Take it if the kitchen is a normal Indian one that fries daily and you want the smoke gone for the least money; take the Coral if the hood runs for hours, the kitchen is open to the rest of the flat, or you want it quiet. Cost to own is electricity, the occasional auto-clean cycle, and nothing else - no filter to buy.
- why: Enough to pull smoke off two or three burners, so frying does not smoke you out.

### Large appliances / chimneys-and-hobs / gas-hobs
- **branch gate** — Burner count with the kW of each, the body material, and auto-ignition with a thermocouple.

**Elica 703 CT VETRO BK, 3 Burner Glass Hob, 70 cm**
- what: A 70 cm black toughened-glass hob with three brass burners on a steel body, from Elica - the Italian hob brand that has been making these in India for years. Ignition is manual, so a lighter lives beside it. This is the hob for a kitchen that wants a black glass top that wipes down in one pass, real brass burners rather than plated caps, and a brand whose service is reachable in most cities.
- does: Brass is the part that decides how a hob ages: plated caps flake and rust after a few years of daily cooking, and brass holds its flame pattern for a decade. The burners are sized for Indian vessels - two medium and one small on Elica's own sheet - so a pressure cooker and a tadka pan sit on the right flame instead of everything running on one big burner. The grids are round and eurocoated rather than bare cast iron, which is what keeps them from rusting at the corners, and 70 cm of width takes a kadhai and a pan side by side. The glass top is the daily win: oil and turmeric wipe off in one pass where a steel top needs a scrub.
- beat: What it loses on is the spark. Ignition is non-auto on this model, so a lighter lives beside it; the auto-ignition versions are different SKUs, not this one. An independent index scores it 86 out of 100, second of the twelve gas stoves it lists, and names the same two limits: no auto ignition, and no large burner, with one small and two medium, so a big kadhai runs on a medium flame. Take it if the build and the wipe-clean top matter more than lighting it with a button, and if you would rather not pay for a spark module, which is the first thing to fail on a cheap hob. Cost to own is LPG and nothing else - no filter, no electricity - with one caution glass asks for: never put a pan straight off the flame onto a cold part of the top, and lift heavy vessels rather than sliding them.
- why: Brass caps hold their flame pattern for years where plated ones flake.

### Large appliances / chimneys-and-hobs / induction-hobs
- **branch gate** — Wattage per zone and in total, the pan size range, and the electrical load it needs.

**Philips HD4938/01 Induction Cooktop, 2100 W, sensor touch**
- what: A 2100 W induction cooktop with a full glass top and sensor-touch keys, from Philips. Ten preset menus built around Indian cooking, a timer that runs to three hours, and a 24-hour preset that starts a dal while you are out. This is the cooktop for a kitchen that cooks on induction every day - a second burner beside the gas, a rented flat with no gas line, or a room where a cylinder is not an option.
- does: 2100 W is the top of the domestic induction range, so a pressure cooker reaches full whistle on high and a dosa tawa gets hot enough to brown instead of steam. The keys are capacitive and sit under the glass, so there is no membrane to split and no knob for oil to collect in, and the whole top wipes clean in one pass. The presets are what gets used day to day - roti, curry, deep fry, idli, milk, soup - each one setting power and time for you rather than you working out what 1200 W means.
- beat: It loses on money and on pans. Philips' own store page for this model carries no price and reads out of stock when I looked today, so Flipkart is the only place with a live price; check both before buying, and induction only heats flat-bottomed magnetic cookware - an aluminium kadhai or a copper-bottom pan simply will not work, so budget for one or two induction-ready vessels if the kitchen is not already set up. An independent index scores it 86 out of 100, third of the twenty-three cooktops it lists and second of the twenty-two single-zone ones, and its two complaints are the same as mine: it costs more than the best-selling Philips model below it, and the warranty is only one year. Take it if the kitchen is induction-first and you want the presets and the flush panel; take the Prestige below if you want the same job for less than half the money. Running cost is electricity and nothing else, and the index puts an hour at full power at about 2.1 units, roughly 15 to 17 rupees.
- why: The top of the domestic range: a cooker reaches full whistle, a dosa browns.

**Prestige Atlas Touch Induction Cooktop, 2000 W**
- what: Prestige's Atlas Touch: 2000 W, a full glass top, a touch panel with the Indian presets written on it in words, and a timer, in black. It is the induction cooktop most Indian kitchens end up with, and the one to buy if you want a known brand, a service centre you can reach, and a touch panel without paying Philips money.
- does: 2000 W brings a litre of water to the boil in about six minutes and then holds a simmer without hunting up and down, which is what most cooking here asks for. The presets are labelled curry, pressure cook, deep fry, idle rather than with wattages, so anyone in the house can use it without learning the panel. The real argument is service: TTK Prestige has centres in most tier-two towns, and a cooktop that fails in year three gets repaired rather than thrown out.
- beat: It loses to the Philips above on power and on the timer: 2000 W against 2100 W is close enough not to matter, but the Philips adds a 24-hour preset and a longer menu list, and its panel is a generation newer. What this wins is money - Rs 2,599 against Rs 5,748, still under half - and reach, with Prestige service centres in most tier-two towns. The listing reads Rs 2,599 today, which keeps it the budget pick by a distance: it stays that until it gets within about a thousand rupees of the Philips, which it is not. There is no independent test of this exact Atlas Touch model that I could find, so its case rests on Prestige's own specification and on 11,492 buyers rather than on a measured score; the index scores Prestige's other 2000 W cooktops at 82 to 84 out of 100, which is a fair expectation and not a figure for this machine. Take it if the cooktop is a second burner or a first buy on a budget; take the Philips if the presets and the flush glass are worth the difference. Cost to own is electricity only, plus induction-ready pans if you do not have them.
- why: Boils a litre in six minutes, then holds a simmer without hunting up and down.

### Large appliances / chimneys-and-hobs / hobs-and-chimney-sets
- **branch gate** — Both halves specified to the standard of the single cards, with the suction and the burner kW printed.
- **branch desc** — When the hob and the chimney are sold as one set, is the set better than the two parts bought separately?
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing to judge yet: the marketplace combo listings bundle a hob and a chimney without publishing a rating or a count for the pair, so there is no number to hold them to.

### Lighting and decor / ceiling-and-pendant-lights / pendants
- **branch gate** — The bulb base or the built-in wattage stated, with the diameter and how low it hangs.
- **branch desc** — What hangs over a counter or a table, and what does it take to light it?
- **branch emptyHead** — No product clears the bar
- **branch empty** — The volume seller is a 500 mm pendant at 4.2 from 13,757 ratings (Rs 407), and the Adwait crystal pendant behind it is 4.2 from 2,289.

**Philips Diffused Pendant Light, 595 mm linear**
- what: A 595 mm linear pendant with the LED built in, in a black aluminium tube, for hanging over a counter or a table.
- does: It hangs on its own cable and lights a kitchen counter, a breakfast bar or a dining table with nothing to buy afterwards: the LED sits inside the tube and the diffuser at the end spreads it along the length rather than into one hotspot.
- beat: What it wins on is being a complete light. There is no bulb to buy, match or replace, one 7 W integrated LED runs it, and the 595 mm body puts light along a counter instead of a pool in the middle of it, in a black aluminium finish that suits a modern kitchen. What it is not good for: anyone who needs to know how bright it is, because Philips prints 7 W and no lumens and no colour temperature for this fitting, so its output is the maker's silence rather than a number; a room where you want to change the colour of the light or swap the lamp when it fades, because the LED is sealed inside the tube and the driver is not dimmable; and a wide table, because the shade is 56 mm across and throws a narrow line, not a wash.
- why: Lights a counter from above with nothing to buy but the bulb.

### Lighting and decor / ceiling-and-pendant-lights / chandeliers
- **branch gate** — Lumens printed, or the number of bulbs and their base, with the drop and the diameter.
- **branch desc** — What lights a room from the ceiling as a centrepiece, and what does it take to keep it lit and clean?
- **branch emptyHead** — No product clears the bar
- **branch empty** — Chandeliers are 4.2 from 2,289 ratings (Rs 1,389) and 4.1 from 4,415 (Rs 1,769).

**Philips Magnifiq 34H Pendant Light**
- what: A 34-head chandelier in shiny gold with matte white opal glass, 1.2 m across, for a room with the height to hang it in.
- does: It fills a double-height living room, a stairwell or a large foyer with 11,800 lumens from 34 small G9 lamps on gold arms, and the drop adjusts from 1,310 mm to 3,100 mm so it can hang down into the void rather than sit against the ceiling.
- beat: What it wins on is scale with a stated output. At 1,200 mm square it is a piece for a room with height, the drop covers 1.8 m of adjustment, and of the chandeliers Philips sells in India it is the one that prints its lumen figure, 11,800 lm from the 34 bulbs in the box, where the rest state a bulb holder and leave the light to you. What it is not good for: an ordinary 2.7 m flat ceiling, where it hangs in the way; a ceiling that cannot take a 12.49 kg fixing plus its bracket; a room where the colour of the light matters, because no colour temperature or CRI is printed for the G9 bulbs; and a dimmer circuit, because nothing on the page promises dimming.
- why: Thirty-four small lamps that light a stairwell rather than spot it.

### Lighting and decor / ceiling-and-pendant-lights / ceiling-panels
- **branch gate** — Lumens and colour temperature printed, with the cut-out size for a false ceiling.
- **branch desc** — What fits into a false ceiling, and how much light does it put into the room?
- **branch emptyHead** — Held on a photograph
- **branch empty** — The maker's own page is the better source here, and it is where this branch should be judged. Havells sells the LED Trim NXT 10 W round panel at 4000 K direct: 950 lumens from 10 W, 220-240 V, a two-year warranty, non-dimmable, Rs 311 against an MRP of 729, and no reviews on its own page at all - Havells prints "be the first to review" under the price. The marketplace panels the branch was judged on before are MVL's 10 W at 4.1 from 2,440 ratings and Orient's 12 W at 4.1 from 2,152, neither of which is a record that settles a lighting decision. What holds this branch is the photograph: Havells' page does not expose a usable product image to a reader, and the marketplace frames are claim graphics. It also needs one more check before a card: a 10 W panel at 950 lumens is a bathroom, corridor or kitchen-task light, not a room light, so the larger panels in the same range have to be read the same way on Havells' page and the lumens put in the title.

### Lighting and decor / ceiling-and-pendant-lights / surface-mounted
- **branch gate** — Screws flat where there is no false ceiling, with lumens and colour temperature stated.

**Philips Full Glow LED Surface Light 18 W round, 20 cm**
- what: A surface-mounted ceiling light, 20 cm across and under three centimetres deep, that screws flat to the ceiling where there is no false ceiling to recess a panel into.
- does: It lights a kitchen, a corridor, a bathroom or a balcony at 1,800 lumens from 18 W, in warm white, neutral or cool day light, and because it sits on the surface rather than inside a cavity it needs no cut-out and no false ceiling to hold it.
- beat: What it wins on is the fit: a recessed panel needs a false ceiling and a hole cut to size, and this screws to whatever ceiling the flat already has, at 2.9 cm deep it barely shows, and the rimless face gives the even wash a panel gives without the carpentry. The maker's numbers are the maker's: 1,800 lm printed on the pack, 100 lm/W, CRI 80, 15,000 hours, two-year warranty. What it is not good for: a room where you want the light to disappear into the ceiling, because it does not; a dimmable circuit, because this one is not dimmable; and anyone who needs more than about 1,800 lumens from a single fitting should be looking at two of these rather than one bigger unit.
- why: Even light in warm or neutral white, and flush, so nothing catches dust.

### Lighting and decor / ceiling-and-pendant-lights / track-lights
- **branch gate** — Lumens per head, the track standard, and a CRI figure, with the number of heads per metre.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Track and spot lights are 3.9 from 1,358 ratings, and the wall lamp behind them carries 928 - both under the floor. The gate asks for lumens per head, the track standard and a CRI figure, with the number of heads printed. None of the listings read prints lumens per head or a CRI, which is what decides whether a track light flatters a room or makes it look like a shop. What would open this is a branded track head with its lumens, beam angle and CRI printed, sold with a stated track standard.

### Lighting and decor / lamps / table-lamps
- **branch gate** — The bulb base or built-in wattage stated, with the height and whether it dims.
- **branch desc** — What sits on a side table and lights a corner that has no ceiling point?

**Havells LTS Moderna Plus 3 IN 1 Rechargeable Table Lamp, 6 W**
- what: A rechargeable table lamp on a flexible neck, 302 mm tall, that runs for five hours off its own battery and changes colour temperature.
- does: It sits on a bedside table or a study desk and keeps working when the power goes, dims in three steps, moves between warm and cool white, and turns into a torch off the same battery.
- beat: What it wins on is the power cut. A 2,200 mAh battery with up to five hours at full brightness for Rs 1,110 is the thing a bedside lamp in this city actually has to do, and the tunable white plus three dimming steps let the same lamp read at night and work in the day. What it is not good for: a room where you need to know how much light you are getting, because Havells prints 6 W and no lumens and no beam angle, so the brightness is unstated; a lamp you plan to keep, because the warranty is six months on a thing that will be charged every day; a bulb you can replace, because the LED is sealed into the head; and anything that needs a switch you can find in the dark, because the touch control sits on the base. One thing to check before you buy: Havells lists three dimming steps in its key features and prints "Non Dimmable" in the specification table on the same page, so if dimming is the reason you are choosing this lamp, confirm it with the seller first.
- why: Keeps working in a power cut, dims in three steps, needs no cable.

### Lighting and decor / lamps / floor-lamps
- **branch gate** — Lumens and colour temperature, the height, and a base heavy enough to survive a knock.
- **branch emptyHead** — No product clears the bar
- **branch empty** — The tripod floor lamps all come from the same handful of sellers under different names, and the counts behind them have thinned: the Perfect Homes tripod reads 4.6 from 696 ratings at Rs 1,699, a Feixe at 4.5 from 64, a Crosscut at 4.6 from 49, a Trinkets at 4.3 from 4. The lamp is a fair buy at that price - a three-legged metal stand, a fabric drum shade, a warm bulb - but with a few hundred owners at most there is not enough to stand behind it, and the frames published for them are living-room scenes with a printed callout over the shade rather than the lamp alone. Nothing here has earned a place yet.

### Lighting and decor / lamps / lamps-study-lamps
- **branch gate** — Wattage and lumens stated, with the colour temperatures and how the head adjusts.
- **branch desc** — What do you read or work under at a desk, and does it last an evening without tiring your eyes?

**Wipro Aries 6W Rechargeable LED Table Lamp**
- what: A rechargeable LED desk lamp on a flexible neck, 36.3 cm tall, with three brightness steps and a touch control on the base.
- does: It lights a study table for three hours at a stretch on its own battery, dims in three steps, and folds down to the desk when the work is done, so it keeps working through a power cut and does not need a socket beside the books.
- beat: What it wins on is being the rechargeable desk lamp with a record behind it: 4.3 from 5,683 ratings, brightness rated 4.4 by the people who own it, three dimming steps and a glare-free head at Rs 860 from Wipro rather than from a name made up for the listing. What it is not good for: a long evening of study, because Wipro claims five hours of backup and the reviews under the listing report about two and a half at full brightness; anyone who needs to know the light output in lumens or the colour rendering, because neither Wipro nor Flipkart prints either, and the brightness figure above is the buyers' rating rather than a measurement; a desk you share, because the body is light ABS and the reviewers say so; and a socket-free desk lamp with a replaceable battery, because this one is sealed in.
- why: Lights a study table for three hours on its own battery, dims in three steps, and folds flat.

### Lighting and decor / lamps / lamps-monitor-light-bars
- **branch gate** — Lumens, colour temperature range and CRI, with the monitor thickness it clamps to and how it is powered.
- **branch emptyHead** — No product clears the bar
- **branch empty** — What comes back as a monitor light bar is a clip-on fill light at 4.0 from 3,710 ratings; no proper bar with a rating and a count to point at appears.

### Lighting and decor / smart-lighting / smart-bulbs
- **branch gate** — The protocol named, lumens and colour temperature printed, and it works when the internet does not.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Havells' 9 W Wi-Fi bulb is 4.1 from 1,338 ratings at Rs 703 and TP-Link's Tapo is 4.0 from 642 at Rs 970 - both below the standard this shelf holds bulbs to, which for a device you fit once and forget is unforgiving. Checked again on 29 December: Wipro's smart bulbs show out of stock on both of their listings, and Philips' WiZ is 3.7 from 24 ratings on the E27 and 3.9 from 345 on the B22. Nothing here has earned a place yet, and a smart bulb that needs an app, an account and a working router had better be excellent before it goes on a shelf like this.

### Lighting and decor / smart-lighting / strips
- **branch gate** — Lumens per metre, the LED density and the colour range, with the driver and the adhesive included.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. What sells as an LED strip here is a rice-light string: 4.1 from 11,517 ratings at Rs 298 and 4.1 from 6,498 at Rs 187. Philips' WiZ 2-metre smart strip prints its 20 W, its 16 million colours and its warm-to-cool white range, and prints no lumens per metre - which is the gate's first fact. What would open this is a strip that prints lumens per metre and LED density; the nearest thing read, Wipro's Garnet 25 W 5 m warm white, does print 2,250 lumens and 60 LED per metre at Rs 451, and it is a plain single-colour strip with no driver in the box, so it belongs to a lighting branch rather than this smart one.

### Lighting and decor / smart-lighting / panels
- **branch gate** — Lumens and colour range with the protocol, and a local control path that survives an outage.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Smart panels come back in ones and twos: the best is 4.1 from 26 ratings, and the rest are motion sensors at 3.4 to 3.6. The gate asks for lumens, colour range, the protocol and a local control path that survives the cloud going down. Nothing read prints lumens or names a protocol. What would open this is a panel from a lighting brand - Philips Hue, Wipro, Syska - with lumens and the protocol printed and a local fallback described.

### Lighting and decor / mirrors / wall-mirrors
- **branch gate** — Glass thickness and the mounting hardware, with the size in centimetres rather than a guess.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Wall mirrors here are sticker mirrors: 4.2 from 6,070 ratings at Rs 243 for a 24 cm acrylic strip, and the next is 3.8 from 2,969. The gate asks for glass thickness and the mounting hardware with the size in centimetres, because an acrylic sheet is not a mirror and a sticker is not a mounting. What would open this is a glass mirror that prints its thickness, its size and the brackets, which in this market means a mirror sold by a glass or bathroom brand rather than a marketplace sheet.

### Lighting and decor / mirrors / full-length
- **branch gate** — Height and width in centimetres, the mounting type, and glass that does not distort at the edge.

**ARTMENT Vista floor mirror, 160 x 50 cm**
- what: A 160 x 50 cm floor mirror with an aluminium frame and hardware for both leaning and wall mounting.
- does: It gives a full-length reflection in 50 cm of width, which fits a bedroom wall without a wardrobe's worth of space, and it can lean or be hung - the maker ships the wall hardware rather than selling it separately. The frame is aluminium rather than the painted MDF most mirrors at this price use, so the edge does not swell in a bathroom-adjacent room. What is not printed is the glass thickness.
- beat: Full-length mirrors in this branch are sold by the photograph, and the two facts that decide one - the mounting and the frame material - are usually missing. This prints both, with the hardware in the box, at a price that is not the cheapest sheet of acrylic on the market. It is carded on a thin sample: 70 ratings is the whole count on this variant, so the score is on the face rather than presented as a crowd. The maker's own copy claims distortion-free glass, and the card says that is a claim, not a measurement.
- why: 160 x 50 cm, aluminium frame, and hardware for both leaning and wall mounting.

### Lighting and decor / mirrors / bathroom
- **branch gate** — A demister or fog resistance named, an IP rating, and mounting that holds on a wet wall.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Bathroom mirrors here are stick-on acrylic sheets: 3.8 from 34,269 ratings at Rs 298 and 4.0 from 11,239 at Rs 411. The gate asks for a demister or a named fog resistance, an IP rating, and mounting that holds on a wet wall - an acrylic sheet has none of the three. What would open this is a mirror with an IP rating and a demister printed, which is a bathroom-brand product rather than a marketplace accessory.

### Lighting and decor / mirrors / with-storage
- **branch gate** — The shelf depth or litres printed, the mirror's thickness, and hinges that carry the door's weight.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet. The mirror cabinets that sell are plastic wall units: 4.3 from 8,890 ratings at Rs 863, and 4.3 from 15,174 for the shelf version behind it.

### Lighting and decor / wall-art-and-frames / wall-art
- **branch gate** — The print size in inches, the paper or canvas named, and a frame with glass or acrylic stated.
- **branch emptyHead** — Not built yet
- **branch empty** — Sizing is where most walls go wrong. A single frame wants to be about two thirds the width of the furniture under it, hung so its centre sits at eye level, roughly 145 to 155 cm off the floor. A gallery wall gets laid out on the floor first, 5 to 8 cm between frames, before anything goes on a nail. Print quality shows at size: a 3,000 px image is sharp at A3 and soft at A1, so ask for the pixel size before ordering a canvas. A mount makes a cheap print look considered, and glass over a canvas is a waste of money.

### Lighting and decor / rugs-and-carpets / hand-knotted
- **branch gate** — Knots per square inch, the wool or silk content, and the size in feet.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet as a hand-knotted rug. The one listing that comes closest is a 3x3 ft jute area rug at 4.4 from 1,323 ratings (Rs 485), which is a machine-finished jute mat, not a hand-knotted carpet.

### Lighting and decor / rugs-and-carpets / machine-made
- **branch gate** — Pile height and material, the size in feet, and whether it is tufted or woven.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Machine-made carpets are 4.0 from 28,977 ratings at Rs 338 for a 5x7 and 3.8 from 25,748 - a huge crowd for a cheap object, and the scores say what the buyers think of it. The gate asks for pile height and material, the size in feet, and whether it is tufted or woven. None of the listings read prints pile height. What would open this is a carpet that prints its pile height, its material and its construction, which in India means a carpet brand with a range rather than a marketplace roll.

### Lighting and decor / rugs-and-carpets / dhurries
- **branch gate** — The material and weave named, the size in feet, and a care route that survives a wash.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Cotton dhurries sell as 4x6 floor coverings at 4.0 from 22,674 ratings, and the silk-blend ones behind them carry 750. The gate asks for the material and weave named, the size in feet, and a care route that survives a wash. The listings read print none of the three. What would open this is a dhurrie from a weaving house or a state handicrafts outlet that names the cotton, the weave and the size.

### Lighting and decor / curtains-and-blinds / curtains-and-blinds-blackout
- **branch gate** — The blackout percentage or the lining named, and the size in centimetres with the header type.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet. The room-darkening curtain that sells in volume is 4.3 from 49,051 ratings, but it is an unbranded polyester panel and the velvet ones behind it carry 344 to 712 ratings.

### Lighting and decor / curtains-and-blinds / sheer
- **branch gate** — The fabric and how much light it passes, in a width that gathers to twice the window.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet as a sheer curtain. The one listing that comes closest is a 7 ft transparent door net at 4.3 from 2,117 ratings (Rs 339), which is a mosquito net, not a sheer.

### Lighting and decor / curtains-and-blinds / roller-blinds
- **branch gate** — The fabric's opacity, the width and drop in centimetres, and the mounting brackets included.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Roller blinds sell in ones and twos: the best carries 41 ratings at 4.1 and the next is 4.6 from 23, so there is no crowd to judge. The gate asks for the fabric's opacity, the width and drop in centimetres, and the mounting bracket. None of the listings read prints opacity. What would open this is a blind from a made-to-measure supplier that prints the fabric's opacity and the exact bracket, which is a different kind of seller from a marketplace listing.

### Lighting and decor / curtains-and-blinds / roman-blinds
- **branch gate** — The fabric weight, the fold type, and the exact width and drop with the mounting.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Roman blinds are 4.1 from 171 ratings and 4.0 from 117, with a 4.7 listing carrying 16 - thin at every price. The gate asks for fabric weight, the fold type and the exact width and drop with the mounting. Nothing read prints fabric weight. What would open this is a made-to-measure roman blind that prints its fabric weight and fold type.

### Lighting and decor / curtains-and-blinds / motorised
- **branch gate** — The motor's protocol and whether it runs without a hub, with the width it can carry.

**SwitchBot Curtain 3 Rod, retrofit motor for existing curtain rods**
- what: A motor that clamps onto the curtain rod you already have and pulls the curtain along it. Two of them meet in the middle for a centre-opening pair, and it runs off its own rechargeable battery, so there is no wire to the window.
- does: It solves the problem without a renovation: no new track, no electrician, no channel cut into the ceiling. The QuietDrift mode moves the curtain slowly and quietly enough to wake you with light instead of noise, and a gentle pull on the fabric starts it, which is the feature that makes it usable by someone who has not opened the app. With a SwitchBot Hub it joins Alexa, Google and Siri; with Hub 2 specifically it joins Matter, so it can sit inside Apple Home or Home Assistant alongside everything else.
- beat: Nothing on the market reads a hand gesture at the window. On Aqara's motor the hand gestures are the Apple Watch's - clench a fist or double tap - and the Watch fires an Apple Home scene; a presence sensor detects a person in the room, not a wave; and SwitchBot's Touch & Go is a tug on the fabric. What this one gives you instead is the least invasive way into a curtain that opens itself, with two catches printed rather than buried: the hub is a separate purchase, and Matter needs Hub 2 specifically, not any SwitchBot hub. It is also a rod motor for up to 15 kg - a heavy lined curtain or a long span wants the rail version or a mains motor.
- why: Opens the curtains from bed with no new track and no electrician.

### Lighting and decor / fragrance-for-the-home / home-fragrance
- **branch gate** — The format with its burn or life hours and the notes named, not a mood word.
- **branch emptyHead** — Not built yet
- **branch empty** — What lasts and what does not. A candle burns for the hours on its label only if the wax is soy or a soy blend and the wick is trimmed to about 5 mm before each burn; a cheap paraffin candle smells of soot once it is half down. Reed diffusers run two to three months and are the safest thing to leave out in a room. Incense and room sprays are the ones that read synthetic, because they hit hard for a minute and then vanish. Anything with an open flame goes on something that will not burn, away from a curtain, and never stays lit in a room nobody is in.

### Lighting and decor / wall-clocks / wooden-case
- **branch gate** — A wooden case named by species, a quiet sweep movement named, and a dial at least 30 cm across.
- **branch emptyHead** — No wooden quiet-sweep clock sold in India
- **branch empty** — Checked at the makers on 30 Dec 2026. Seiko's own India store sells ten wall clocks and every one whose listing names a quiet sweep movement has a plastic case: QXA791A, QXA812K and QXA815K all read 'Plastic case' with 'Quiet sweep second hand' in Seiko's clocks catalogue, and the one wooden model on the store, QXA800B at Rs 15,500, is a 49.6 cm wooden case with 3D numerals and no quiet sweep named at all. The wooden quiet-sweep models do exist in the catalogue - QXA432BN in oak at 30 cm with MRP Rs 9,200, and QXA389BN in alder at 38 x 31.2 cm with a glass dial at MRP Rs 7,800 - but neither is on Seiko's India store, and the one Indian retailer naming QXA389BN shows it out of stock at Rs 6,200. What would open this: a maker or an authorised distributor selling a wooden-case clock with a named quiet sweep movement in India, with a price on a page that names the model.

### Lighting and decor / wall-clocks / metal-case
- **branch gate** — A metal case named, a quiet sweep movement named, and a dial at least 30 cm across.

**Titan Metallic wall clock, 30 x 30 cm, silent sweep**
- what: A 30 cm metal-framed wall clock whose maker names the movement as a silent sweep.
- does: It runs without the tick that makes a wall clock audible in a quiet room, and at 30 cm the dial is readable across a room rather than from a metre away. The frame is metal, which is the point at this price: the plastic-cased clocks that dominate the market yellow and crack, and the quiet ones are almost all plastic.
- beat: Wall clocks are where the two facts that matter - a case that is not plastic and a movement that does not tick - are almost never printed together. Seiko's own India store sells ten wall clocks and every one whose listing names a quiet sweep has a plastic case; this is the metal-cased one that names its movement. It is carded on the maker's page, with no marketplace score because the model could not be matched to a listing, and with the alloy and the warranty named as unprinted rather than guessed.
- why: A metal case, a silent sweep movement, and a 30 cm dial.

### Personal care / oral-care / toothpaste
- **branch gate** — A paste that prints its fluoride and names its abrasive; a thousand ppm is the line that protects teeth.
- **branch desc** — Judged on the printed ppm and the printed abrasive. 1000 ppm or above prevents caries on moderate-to-high-certainty evidence (Delivering Better Oral Health, chapter 9, updated September 2025); 1350 to 1500 is advocated for higher-risk patients and from age 7. In India that tier cannot be bought: Cosmetics Rules 2020, rule 38(i), G.S.R. 763(E) of 15 December 2020, caps fluoride in toothpaste at 1000 ppm, so the only thing above it is a dentist-directed 5000 ppm paste. Safety, once: EFSA's 2025 tolerable daily intake is 3.3 mg of fluoride for adults and children over 8, and a gram of 1450 ppm paste carries 1.45 mg of which most is spat out - normal use is nowhere near the ceiling.

**Curaprox Be You toothpaste, 60 ml**
- what: The gentle option in this branch: 950 ppm fluoride with a printed RDA of 50 and no SLS, in a 60 ml tube, for a mouth that reacts rather than a mouth that needs more fluoride.
- does: This is the paste for sensitive gums, enamel erosion or a reaction to foaming agents - the printed RDA of 50 is low enough for twice-daily use on worn enamel, the abrasive is silica-led rather than calcium carbonate so the fluoride it does carry stays available, and it is SLS-free. It is the only paste in the branch that prints its abrasivity at all, which is the figure a person with erosion actually needs.
- beat: The numbers are the evidence for that: RDA 50.0 is low abrasivity, printed on the maker's Swiss page, and 950 ppm fluoride is a real figure rather than a maximum. At 950 ppm it sits under the 1000 ppm line that caries prevention turns on, so it is not the paste to choose for decay risk; that is the lead card's job. At Rs 1,200 for 60 ml it is roughly twenty times the price per gram of a supermarket paste, and the reasons to pay it are the printed RDA, the silica system and the SLS-free formula rather than the fluoride figure. Anyone who needs the high band needs a dentist's 5000 ppm paste, which is a clinical decision rather than a purchase.
- why: Mild enough to use twice a day, with no foaming agent to sting a sensitive mouth.

### Personal care / oral-care / toothbrush
- **branch gate** — A brush that prints how fine its bristles are, because soft is a measurement and not a word on the box.
- **branch desc** — Judged on the printed filament diameter. 0.09 to 0.12 mm is what extra soft means; a brush that prints no diameter rests on nothing.
- **branch fieldNote** — Swept on 29 Dec 2026: Curaprox's Indian store and its whole manual range, TePE through the Indian listings, and the supermarket brushes at Colgate, Oral-B and Sensodyne. Only Curaprox prints the filament diameter at all - 0.1 mm on the CS 5460 - which is why this branch has one card and why the rest of the shelf's brushes are recorded as rejects rather than carded.
- **rejected: Curaprox CS 1560 soft, Rs 625** — same maker, same price, a softer and smaller head for a smaller mouth, but its Indian page prints no filament diameter, so it cannot be compared on this branch's fact
- **rejected: TePE Select extra soft, imported** — names its bristles extra soft and tapered but prints no diameter, and the Indian listings are imports with no consistent route
- **rejected: Colgate Gentle Enamel, Oral-B and Sensodyne brushes** — call their bristles soft or extra soft and print no measurement, which is the word this branch exists to replace with a number

**Curaprox CS 5460 ultra soft toothbrush**
- what: The ultra-soft brush that the word soft is actually a measurement for: 5,460 Curen filaments, each 0.1 mm across, packed densely enough that the pressure comes down without the cleaning going with it.
- does: This is the brush for gums that bleed or a mouth that has been brushed too hard for years: 0.1 mm filaments sit in the range that makes a brush genuinely soft, the density means plaque still comes off with light pressure, and Curen holds its stiffness when wet instead of going floppy the way nylon does after a few weeks. The compact head reaches the back molars without forcing the jaw open.
- beat: It is Rs 625 for one brush, against roughly Rs 50 for a supermarket brush, and it lasts the same two to three months - so the cost is the point of the card, not a detail. The maker prints no head measurement, so head size is a judgement from the photographs rather than a figure. Anyone who wants a brush they can replace without thinking about the price is better served by the mass-market ones, as long as they print a diameter.
- why: Soft enough for bleeding gums, dense enough that plaque lifts with light pressure.

### Personal care / oral-care / interdental
- **branch gate** — A brush sized by the class a dentist specifies, for the gap a toothbrush cannot reach.
- **branch desc** — For the gaps between teeth. The ISO class is the printed fact; where the maker publishes the millimetre equivalent it is stated, and where they do not, the card says the class is all there is.

**STIM Interdental Angular brushes, ISO 2 narrow gap, pack of 10**
- what: A reusable interdental brush in the ISO 2 class - the middle of three sizes - for the gaps between teeth that a toothbrush cannot reach, with an angled head for the back ones.
- does: This is the piece of oral care that a brush and floss both miss: the space just under the gum line between two teeth, where the plaque that causes bleeding starts. The ISO class is how a dentist specifies the size, and buying by class rather than by guesswork is what stops a person forcing a brush that is too wide through a tight gap. The angular head reaches the molars without the contortions a straight brush needs, and the brushes are reusable until the filaments splay.
- beat: The maker prints no millimetre figure, so the class is the only size fact on the pack - if your dentist has told you a diameter, you are translating. The price is Rs 230 for ten, and they are consumables: used daily, a pack lasts a couple of months, so the real cost is a few hundred rupees a year. Anyone with very tight contacts may need the ISO 1, and anyone with bridges or implants should be sized by their dentist rather than from a shelf.
- why: Cleans the gap under the gum line, where bleeding starts and a brush cannot reach.

### Personal care / oral-care / electric
- **branch gate** — A brush whose cleaning action and pressure feedback are worth the heads it needs every three months.
- **branch desc** — For anyone who wants the best clean rather than the cheapest brush. The Cochrane review of powered versus manual brushing (CD002281, 2014, 56 trials) found oscillating-rotating brushes remove more plaque and reduce gingivitis more than manual in the short term, with the effect smaller in longer studies. Two brushes clear the shelf: one prints its frequency, the other is far cheaper to keep in heads. The card gives the annual head cost beside the purchase price, because that is the number nobody prints.

**Philips Sonicare ProtectiveClean 4300 (HX6807) electric toothbrush**
- what: A sonic brush that vibrates its head 31,000 times a minute, with a pressure sensor that tells you when you are pressing too hard, and a head that costs about as much per year as the handle did.
- does: This is the electric that prints the number: 31,000 vibrations a minute is the maker's own figure, and sonic action of that order is what shifts plaque from the gum line without the scrubbing a manual needs. The pressure sensor is the part that matters for a person who has been brushing hard for years - it lights up before the enamel is worn, which is the failure a manual brush cannot warn you about.
- beat: The heads decide it: Rs 1,220 for one, replaced every three months, is about Rs 4,880 a year - within a few hundred rupees of the brush itself, every year, for as long as you own it. That is the cost nobody prints on the box. The handle is the cheaper of the two electrics here and the only one that publishes its frequency; it is not the one with the cheaper running cost.
- why: Buzzes when you press too hard, which is the habit that wears the gum away.

**Oral-B iO9 electric toothbrush**
- what: The expensive electric: a magnetic-drive oscillating-rotating brush with a pressure sensor and a display, whose heads cost about Rs 476 each instead of Rs 1,220.
- does: This is the one to buy if the running cost is the deciding fact. At Rs 476 a head against the Sonicare's Rs 1,220, the heads cost about two-fifths as much per change - which over three years is more than the difference in purchase price. The oscillating-rotating action is also the one the Cochrane review found reduces plaque and gingivitis more than manual brushing in the short term, with the effect smaller in longer studies.
- beat: It prints no frequency. Oral-B describes oscillating-rotating movement with micro-vibrations and never says how fast, on the page or in the manual, so the one number that compares it with the Sonicare is missing - and the heads it takes are rated 9.6 from 197 ratings, which is the weakest buyer record in this branch. At Rs 10,898 it costs twice the Sonicare before a single head is bought.
- why: Shows on screen which quarter of your mouth you keep missing.

### Personal care / dental / electric-toothbrush
- **branch gate** — A rechargeable brush whose cleaning and pressure feedback are worth the heads it needs.

**Philips Sonicare 2100 series, HX3661/04, rechargeable sonic toothbrush**
- what: A sonic brush: the head vibrates side to side at high speed and pushes fluid between the teeth rather than scrubbing at them. Two intensity settings, a 2-minute timer with a quadrant pulse, a pressure sensor that stutters when you push too hard, and about two weeks per charge. One C1 head and a USB charger in the box, no wall plug and no travel case.
- does: The pressure sensor is the part that earns the money. Almost everyone who switches to an electric brush presses harder than they did with a manual one, and this is the model in the range that tells you when you are doing it. The two intensities matter for the first fortnight, when the vibration feels like too much. Brushing with it is quiet and the head is small enough to get behind the last molar without gagging.
- beat: It is the best-cleaning brush here and the most expensive to keep. Where it loses is India: the handle is easy to buy, the genuine C1 heads are not. Philips' own 4-pack is listed on Amazon but has been out of stock when I checked, and what is actually in stock on Flipkart is third-party compatible heads at Rs 328 to Rs 483 for a pack, which is not the same bristle. Cost to own: Rs 4,751 up front with a head in the box, then the head price each time you change one, and Philips prints the interval for its own heads rather than for these. Suits someone who will hunt the heads down and wants the most forgiving brush for gums that bleed; if you want a brush you can feed without thinking, take the AGARO below.
- why: One button, one mode, and a timer that stops you quitting at forty seconds.

### Personal care / dental / purple-toothpaste
- **branch gate** — A paste that makes teeth look whiter for a day that matters, without pretending it changes the enamel.

**Colgate Visible White Purple color correcting toothpaste, 120 g**
- what: A fluoride toothpaste with a purple film that cancels the yellow look of teeth, at Rs 237 for 120 g, for the moment before a photo rather than for the long run.
- does: The purple is optical: violet opposite yellow on the colour wheel, so a thin film over the enamel makes teeth read whiter under most light for a few hours. It also does the ordinary toothpaste job, with fluoride and a mild abrasive, so it cleans as well as a normal paste. That makes it genuinely useful the morning of a wedding or a video call.
- beat: It removes no stain, so coffee and tea marks stay exactly where they were, and the effect washes off with the next brush or a meal. It sits at 4.0 from 18,766, the lowest score on this page, and it keeps its card because nothing else here does the colour-correcting job at all. Anyone expecting it to whiten should buy nothing in a toothpaste aisle and go to a dentist instead. Suits a man who wants his teeth to look better for a specific day, not one chasing a whiter smile in general.
- why: The purple film cancels yellow so teeth read whiter. It washes off at the next meal.

### Personal care / dental / manual-toothbrush
- **branch gate** — Soft bristles, a head small enough to reach the back molars, and a pack that makes sense to rebuy.

**Colgate Gentle Enamel Ultra Soft Toothbrush, pack of 4**
- what: Four manual toothbrushes with ultra-soft bristles, aimed at enamel that has already been worn by hard brushing or acid.
- does: Soft bristles are the single most under-bought thing in oral care: most people brush too hard with a medium brush and wear a groove at the gum line. This is the cheap correction, and at Rs 45 a brush it is also the one you can replace every three months without thinking about it.
- beat: It wins on the score and on price: 4.5 with 31,226 ratings at under Rs 50 a brush. Where it loses is cleaning power against a firmer brush if you have heavy plaque and healthy gums, and against an electric brush for anyone who will not brush for two minutes by hand. Cost to own: about Rs 45 a brush; four changes a year is the usual dental advice, not a figure the maker prints. Suits anyone with sensitive teeth, receding gums or a habit of brushing hard; a heavy plaque builder with healthy gums should take a medium brush instead.
- why: Soft bristles for enamel worn thin at the gum line, and four, so one is always dry.

### Personal care / dental / kids-toothpaste
- **branch gate** — A paste a child will actually use, at a strength that suits the age on the carton.

**Colgate For Kids 2-5 Years anticavity toothpaste, Bubble Fruit, 500 ppm fluoride, 50 ml (65 g)**
- what: A 500 ppm fluoride toothpaste for a child of two to five, in a bubble fruit flavour, with the age band printed on the tube so it cannot be confused with the adult paste in the same bathroom.
- does: It is the paste the guidance actually asks for at this age: fluoride at child strength rather than none, which is the difference between a paste that protects new teeth and one that only tastes nice. 500 ppm is the right dose for a child who cannot spit reliably, because a small swallow at that strength is harmless, and the flavour is mild enough that a two-year-old does not fight the brush.
- beat: The count is small on purpose: 4.3 comes from 292 ratings, because parents buy this in a shop rather than online, so 292 is the internet's sample and not the product's. It does nothing for a child over five, who wants 1,000 ppm and a different flavour, and it will not help a child who already has decay - that is a dentist. A pea-sized amount is the dose, and a child who swallows the whole tube still needs a call to the doctor. Suits a household with a two to five year old who is learning to brush and cannot yet spit.
- why: Fluoride at a child's strength, in a taste a two-year-old will accept.

### Personal care / dental / kids-toothbrush
- **branch gate** — A head small enough for a child's mouth and bristles soft enough that they do not scrub the gum line.

**Colgate Gentle Kids Fluffy Paw toothbrush, 5+ years, set of 2**
- what: Two manual brushes in a blister pack, aimed at five-year-olds and up: a small head, ultra-soft bristles and a fat rubbery handle a child can grip with a fist. The paw print on the handle is the only decoration.
- does: The head is the point. A five-year-old has a mouth roughly two-thirds the size of an adult's, and an adult brush misses the back molars and makes them gag. This one fits, and the soft bristles matter because children brush hard and fast rather than gently.
- beat: Where it loses is longevity and grip. Soft bristles splay within about three months of a child chewing on them, so the two-pack is really a six-month supply, and the handle is fat enough that a seven- or eight-year-old will find it babyish and start asking for an adult brush. There is also nothing here for a child who refuses to brush: no timer, no light, no character they care about. Cost to own: Rs 225 for two brushes, about Rs 112 each, with the change interval a matter of dental advice rather than a printed one. Suits a five- or six-year-old brushing on their own; under five, take a smaller head, and past eight, move to an adult soft brush.
- why: A small head that fits a child's mouth, so the back teeth get brushed.

### Personal care / dental / sensitive-teeth
- **branch gate** — A paste that blocks the nerve at the dentine, not one that just tastes mild.

**Sensodyne Repair & Protect Toothpaste (pack of 2 x 100 g)**
- what: A fluoride toothpaste for sensitive teeth, sold as a two-tube pack of 100 g each.
- does: It is the paste you keep using rather than the one you reach for when it hurts: the pack claims daily sensitivity protection alongside strong teeth and healthy gums, so it covers the everyday job instead of only the flare-up.
- beat: It has the deepest rating base of any sensitivity paste here, 15,480 ratings at 4.4, and the two-tube pack works out at about Rs 209 per 100 g against Rs 237 for the 80 g single tubes. Know that it is a maintenance paste, not a fast fix: Sensodyne's Rapid Relief is the one for pain right now.
- why: For the wince on cold water: twice a day and the patches settle in a fortnight.

### Personal care / dental / gum-care
- **branch gate** — An active aimed at bleeding gums and plaque at the gumline.

**Colgate Total Advance Health Toothpaste (pack of 4 x 120 g)**
- what: Colgate's antibacterial fluoride paste in four 120 g tubes for Rs 684, the buy that puts one in every bathroom and leaves you nothing to think about for most of a year.
- does: It is the one paste that goes after the whole mouth: the pack lists germs, gum problems, plaque, tartar, stains, sensitivity and bad breath, and the seller answers that it contains fluoride.
- beat: Where it loses: it is a strong mint paste and that is all the flavour there is, so anyone who finds mint harsh, or who reacts to sodium lauryl sulphate, should take a sensitive or an SLS-free paste instead. The gum claim is stannous-fluoride territory and Total's own line has moved between formulations, so buy it for a plain effective fluoride paste and not for a gum cure. Cost to own is about Rs 170 a tube; how many tubes a year is brushing habit, which no pack prints.
- why: One paste for plaque, tartar, stains and breath. Strong mint, so not for everyone.

### Personal care / dental / enamel-repair
- **branch gate** — A paste that puts back the minerals acid takes out.

**Colgate Strong Teeth Calcium Boost with Arginine (pack of 2 x 200 g)**
- what: An anticavity fluoride paste with a calcium boost and arginine, sold as two 200 g tubes.
- does: It works on the enamel side rather than the sensitivity side: the pack claims two times stronger teeth, with arginine and calcium named in the formula.
- beat: Where it loses: arginine is a real sensitivity active but it does not rebuild enamel that has already gone - nothing you can buy does - so a card that promises repair would be selling you a dentist's job in a tube. It has no whitening action at all, and the two 200 g tubes are about a year of toothpaste for one person, which is a long commitment to a paste you have not tried. Anyone with sensitive teeth should be on a stannous-fluoride or potassium-nitrate paste instead; this is the everyday cavity paste.
- why: Puts mineral back where acid has taken it. Surface only, not a cavity.

### Personal care / dental / fluoride-free
- **branch gate** — A fluoride-free paste with a real cleaning agent in it, not just flavoured chalk.
- **branch emptyHead** — No fluoride-free paste here prints its hydroxyapatite percentage
- **branch empty** — Checked on 29 Dec 2026. The Himalaya Botanique Whitening+ card came off: its own product record prints no percentage of hydroxyapatite, no fluoride figure, no abrasive and no RDA, and its "clinically tested, four shades whiter in two weeks" carries no study or number behind it, so there was nothing quantitative for a card with no owner count to stand on. OraCura's own store does print the figure - 10% nano-hydroxyapatite - plus its abrasives and its fluoride-free status, so the branch is carded on that. What is still missing is owners.

**OraCura 10% nHA toothpaste, fluoride-free, 145 g**
- what: A fluoride-free paste with 10% nano-hydroxyapatite stated on the pack, at Rs 375 for 145 g.
- does: Ten per cent is the number that matters here: nano-hydroxyapatite is the mineral enamel is made of, and the published work on it uses roughly a tenth of the paste by weight, so a paste that prints its percentage can be compared with the studies and one that does not cannot. The abrasives are named too - hydrated silica with calcium carbonate - which is what a paste needs to clean without being chalk in a tube.
- beat: Fluoride still has the stronger evidence for preventing cavities, and OraCura says so on its own page; this is the paste for someone who has decided against fluoride, not a better cavity paste. No owner count anywhere, so nothing rests on other buyers. Rs 375 for 145 g is about Rs 2.6 a gram, roughly twice a mainstream fluoride paste.
- why: Hydroxyapatite instead of fluoride, at the strength the studies use.

### Personal care / dental / everyday-toothpaste
- **branch gate** — A plain fluoride paste in a pack big enough that nobody is rationing it.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card that stood here argued that it was the paste most people already know, which is popularity, not merit. An everyday fluoride paste is a commodity aisle and nothing in it has yet cleared the bar on merit; what would open this is a paste that prints a clinical measure of its own - a remineralisation or plaque trial on the formula, not the brand.

### Personal care / dental / dental-floss
- **branch gate** — The thing that cleans between the teeth, in a length that keeps you doing it.

**Oral-B Essential Floss, waxed, 50 m dispenser**
- what: A 50 m spool of waxed floss in a plastic dispenser at Rs 129, for the gap between the teeth that no brush reaches.
- does: Waxed floss slides between tight contacts without fraying into strings, which is what makes flossing something you keep doing rather than abandon after a week. Fifty metres is the printed length and the price is the price; how fast it goes is your flossing habit, and at any rate it costs less than one cartridge for a razor.
- beat: Floss does nothing for the back of the last molar or under a bridge, and it takes two hands and a mirror if your contacts are tight; a water flosser reaches further but costs ten times as much and needs a socket. The dispenser is plastic and the lid is the part that breaks. Suits anyone whose dentist has said the word floss; if you have never managed the habit, the floss picks in the same aisle are easier to start with.
- why: Waxed, so it slides between tight teeth instead of fraying into strings.

### Personal care / dental / mouthwash
- **branch gate** — A rinse whose active ingredient is named and that does not stain teeth, with the alcohol content stated.

**Himalaya Active Fresh Miswak mouthwash, 215 ml**
- what: A 215 ml alcohol-free mouthwash built on miswak rather than on chlorhexidine, in a bottle with a measuring cap.
- does: Miswak is the reason this is worth a card rather than the mint rinses beside it. The stick it comes from is a mechanical cleaner that has been used on teeth for centuries, and the mouthwash carries its extract rather than only a flavour - the maker states it inhibits plaque build-up, which is the job a mouthwash can actually do. No alcohol means no burning and no dry mouth afterwards, and it is the version a person with a dry mouth or a sensitive gum line can use twice a day without paying for it later.
- beat: Where it loses: it is not a medicated rinse. Chlorhexidine, the one mouthwash ingredient with a clinical claim behind it, is a prescription-strength product sold through dentists, and it stains teeth with long use - which is why this branch's gate rules it in only when a rinse does something beyond mint without staining. Miswak extract is a botanical, so the evidence behind it is traditional rather than trial-based, and the brand store publishes no rating at all, so this card rests on the printed ingredients and the label rather than on owners.
- why: Alcohol-free, so it does not burn, and it slows plaque rather than flavouring water.

### Personal care / dental / tongue-cleaner
- **branch gate** — A cleaner that reaches the back of the tongue without making you gag, in a pack you can share out.

**Nurpi Copper Tongue Cleaner, pack of 5**
- what: Five plain copper tongue scrapers, the U-shaped kind that sit flat on the tongue and are pulled forward. No handle, no plastic, nothing to come loose.
- does: The job is mechanical: you draw the edge from the back of the tongue forward two or three times and the coating that causes morning breath comes off on the metal. It takes about ten seconds and it does more for breath than mouthwash does, because mouthwash masks what this removes. Copper is the traditional choice and it rinses clean under a tap.
- beat: Where it loses is comfort and upkeep. A U-shaped scraper with no handle puts your fingers near your mouth, and anyone with a strong gag reflex will prefer a handled steel scraper. Copper also needs drying after use or it goes dull and green at the edges, which is why this is a five-pack - you use one while the others dry. At Rs 238 for five it is under Rs 50 each, so the cost of owning it is a one-off and then nothing: no refills, no heads, no batteries. Suits a household that will split a pack; if you want one good tool rather than five cheap ones, take a handled steel scraper instead.
- why: Two passes and the morning coating comes off on the metal. Ten seconds.

### Personal care / dental / water-flosser
- **branch gate** — A tank and a jet that reach under a bridge where floss cannot.

**Oracura FamilyCare OC450 Pro water flosser, 450 ml, with eight nozzle tips**
- what: A larger water flosser with a 450 ml tank, two modes, five pressure settings, a 6 mm jet and a carry pouch, sized for a household rather than a handbag.
- does: 450 ml is the whole point: it is more than two full mouths at a moderate setting, so two people can floss one after the other without refilling, which is what makes a shared unit actually get used. The 6 mm jet is stated, which is the number that decides whether the stream reaches under a bridge rather than splashing the gum.
- beat: Where it loses: fewer settings than the OC200 - two modes and five pressures against four and eight - so a person with sensitive gums has less room to start low and climb. It is also the household unit rather than the travel one: bigger tank, bigger body, and the pouch is for storage rather than for a suitcase. If one person is the only user, the OC200 does the same job for Rs 2,200 less and with finer control.
- why: 450 ml is two full mouths, with eight tips so each person keeps their own.

**Oracura Optimal Care OC200 water flosser, 200 ml**
- what: A rechargeable water flosser with a 200 ml tank, four modes and eight pressure settings, a nozzle that rotates through 360 degrees, and two tips: a standard one and a tongue scraper.
- does: The pressure settings are the reason to buy this over the Rs 800 pocket flossers. A water flosser is only useful if you can start at a pressure that does not make your gums bleed and move up as they toughen; eight steps gives you somewhere to start. Four modes including a pulse mode is the other half: a steady jet rinses, a pulsed jet lifts, and the difference matters most around a crown or a bridge where the food actually sits. 200 ml is about one full mouth at a moderate setting, so it is a flosser you refill once rather than carry a reservoir around.
- beat: Where it loses: 200 ml is small for two people, and the tank is not the 450 ml the family model carries, so a household sharing one unit refills between users. The brand store publishes no rating at all, so this card rests on the printed spec rather than on anyone's experience of the motor lasting. And a flosser is not a substitute for floss where teeth touch - it cleans under a bridge and around a brace, which is the job in the gate, not the job between two tight molars.
- why: Eight pressure steps, so you can start where your gums do not bleed.

### Personal care / skincare / salicylic-acid-face-wash
- **branch gate** — The printed salicylic strength, the surfactant system, no parfum, and a stated price per 100 ml.
- **branch desc** — A wash that keeps pores clear on a face that is dry rather than oily, so the acid has to come with something that puts moisture back.
- **branch fieldNote** — A reader comparing percentages gets this backwards. A wash is on the skin for thirty seconds, so 0.5% salicylic acid with ceramides beats 2% with none on a dry face. Read 30 Dec 2026.

**CeraVe SA Smoothing Cleanser, 236 ml**
- what: A fragrance-free exfoliating wash with 0.5% salicylic acid, three ceramides and niacinamide, for dry, rough and bumpy skin.
- does: Salicylic at 0.5% is the wash strength that clears pore debris without stripping a dry face, and it comes with gluconolactone, niacinamide and the ceramide-and-cholesterol set, so the exfoliation does not leave the barrier worse. Mild surfactants throughout.
- beat: The Minimalist below carries 2% salicylic plus LHA for Rs 299, but it is built for oily skin and carries no ceramide. On a dry face washed twice a day the 0.5% with ceramides is the better trade, and the card says so rather than chasing the bigger number. CeraVe sells this one for face and body both, so it is also the body-wash pick.
- why: 0.5% salicylic with ceramides: clears pores without stripping dry skin.

**Minimalist Salicylic + LHA 2% Face Cleanser, 100 ml**
- what: A 100 ml gel cleanser with salicylic acid, LHA and lactic acid at 2% combined, zinc PCA and panthenol, unscented.
- does: It is the stronger pore wash of the two: salicylic acid with LHA, which is oil-soluble and stays in the pore longer, plus lactic acid and zinc PCA for oil. It cleans with mild glucosides and betaines and carries no fragrance.
- beat: It beats the CeraVe on price and on acid strength, and loses on the barrier: no ceramide, no cholesterol, and a formula aimed at oily skin. Take it if the pimples are the bigger problem than the dryness; take the CeraVe if the face is tight after washing.
- why: 2% salicylic and LHA for Rs 299, fragrance-free: the stronger pore wash.

### Personal care / skincare / gentle-face-wash
- **branch gate** — The printed surfactant system, no parfum and no sulphate, and a stated price per 100 ml.
- **branch desc** — A wash for a dry face that takes off sunscreen and the day's oil without leaving it tight.

**CeraVe Hydrating Cleanser, 473 ml**
- what: A non-foaming cream cleanser for dry and normal skin, with three ceramides, cholesterol and hyaluronic acid in a 473 ml pump.
- does: It lifts sunscreen and oil with a very mild, low-foam system and leaves the barrier lipids behind rather than rinsing them off: ceramides NP, AP and EOP with cholesterol and phytosphingosine, plus glycerin and hyaluronic acid. Twenty-four ingredients, no fragrance, no sulphate.
- beat: Cetaphil's Gentle Skin Cleanser is the shorter formula at ten ingredients and the bigger record, but it carries no ceramide and costs Rs 319 per 100 ml against Rs 215 here. For a dry face washed twice a day, the one that puts ceramides back is the better pick, and it is the cheaper of the two per millilitre.
- why: Ceramides and no fragrance in a non-foaming wash that leaves dry skin un-stripped.

**Cetaphil Gentle Skin Cleanser, 118 ml**
- what: A ten-ingredient cream cleanser, fragrance-free, that can be wiped off or rinsed, for dry and sensitive skin.
- does: It cleans with one mild surfactant, sodium cocoyl isethionate, and leaves glycerin, panthenol and niacinamide on the skin. Ten ingredients is the shortest list of any face wash read here, which is the point of it on skin that reacts.
- beat: It loses to the CeraVe above on barrier lipids, since it has no ceramide, and it costs more per millilitre. It stays as the one to take if a wash has ever stung: ten ingredients and no fragrance is as little as a cleanser can be.
- why: Ten ingredients, no fragrance, no sulphate: the mildest wash on the shelf.

### Personal care / skincare / salicylic-acid-serum
- **branch gate** — A leave-on acid that keeps pores clear between washes.

**Minimalist 2% Salicylic Acid Face Serum, 10 ml**
- what: A 2% salicylic acid serum in a 10 ml dropper bottle. Salicylic acid is oil-soluble, so it works inside the pore lining where blackheads and closed bumps actually form, rather than on the surface of the skin.
- does: It is the strength that does something. Two per cent is the concentration the dermatology literature settles on for over-the-counter use, and the label states the number rather than hiding an acid behind a blend name. It is fragrance-free and thin, so it goes under a moisturiser without pilling, and it is the one serum here aimed at texture and clogs rather than at colour.
- beat: It wins on honesty and price of entry: a named 2% active, no fragrance, and a bottle price that carries you a couple of months at three drops a night, a rate the label does not print. Where it loses is coverage: it does nothing for pigmentation or old marks, and it makes skin sun-sensitive, so a sunscreen every morning is part of what it costs to own. It is not a spot treatment either - on an inflamed pimple a benzoyl peroxide gel works faster. Suits oily and combination skin with blackheads and closed bumps; dry or already-flaking skin should take the vitamin B5 moisturiser instead.
- why: Clears the blocked pore that becomes a spot, at a strength that works.

### Personal care / skincare / vitamin-c-serum
- **branch gate** — A stable vitamin C at a strength that brightens without stinging.

**Plum 15% Vitamin C Face Serum, 20 ml**
- what: A 20 ml dropper bottle of the stronger of the two vitamin C serums here, sold on glow, brightness and dark spots. Two months of nightly use at four or five drops.
- does: Vitamin C is the one active here with a job you can see: it fades the mark a pimple leaves and evens out the tone a Delhi summer and a Delhi winter both make worse. At 15% it is the stronger of the two doses here, and the 58,744 ratings behind it are the larger base of the two.
- beat: It wins on strength and on evidence: 15% against the 10% the other carries, 58,744 ratings, and 2,010 rupees per 100 ml, which is the dearer of the two per millilitre despite being the stronger. Where it loses is in what the label does not say. The listing names a percentage and not the form of the vitamin C, and that is the thing that decides whether a serum works: L-ascorbic acid at a low pH is the one with the trials behind it and it stings and oxidises, while a derivative is gentler and slower. A serum that will not name its form is asking you to trust the number. Suits someone chasing marks and tone who will use it every night and keep the bottle in a drawer, not on a sunny shelf.
- why: Fades the brown mark a pimple leaves and evens the tone a Delhi summer worsens.

**Chemist at Play 10% Vitamin C Face Serum, 30 ml**
- what: A 30 ml bottle at 10%, the lower of the two doses here, in the larger bottle: three months of nightly use rather than two.
- does: It does the same job as the Plum at a lower dose, which for a first vitamin C serum is the sensible place to start, and the 30 ml bottle makes it the cheaper of the two per millilitre at 1,897 rupees per 100 ml.
- beat: It wins on cost per millilitre and on bottle size, and a 10% is the dose most people should begin at. Where it loses is evidence: 10,526 ratings against 58,744, and the same silence on which form of vitamin C it uses. Suits a first serum, or someone whose skin stung under a 15%.
- why: The sensible first vitamin C: a lower dose that is less likely to sting.

### Personal care / skincare / niacinamide-serum
- **branch gate** — Oil control and barrier repair in one bottle.

**Minimalist 10% Niacinamide with Zinc Face Serum, 20 ml**
- what: A 20 ml bottle of 10% niacinamide with zinc, the pair that cuts oil and calms the redness a spot leaves behind. This is the one serum on the shelf with an owner base in six figures.
- does: Niacinamide at 10% is a real dose for sebum and for the dark mark left after a spot, and zinc is there to take the shine off by morning. It layers under a sunscreen without pilling, which is more than most serums manage.
- beat: It wins on evidence: 1,03,833 ratings, the base that makes the dose worth trusting, on a formula whose two actives are printed on the front. Where it loses is that 10% niacinamide is a strong dose and stings on skin that is already irritated, the bottle is small at 20 ml for 426 rupees, and the zinc makes it chalky on a dry cheek. Suits oily, acne-prone skin and anyone fighting marks rather than tone; a first-time niacinamide user should start with the 5%.
- why: Takes the shine off by morning and fades the mark a spot leaves behind.

### Personal care / skincare / sunscreen-oily-skin
- **branch gate** — SPF that does not turn shiny or pill under a shirt collar.

**Re'equil Ultra Matte Dry Touch Sunscreen Gel SPF 50 PA++++, 50 g**
- what: A sunscreen gel at SPF 50 and PA++++ that uses mineral and modern chemical filters together.
- does: It dries down matte and stays put through a hot, sweaty day, and it layers under makeup without turning greasy, which is what oily and combination skin needs from a daily sunscreen.
- beat: The filters are the reason it wins: zinc oxide and titanium dioxide alongside Uvinul A Plus, Tinosorb S and Iscotrizinol, a more stable set with better UVA cover than the older filters most Indian sunscreens still use, and the PA++++ is measured rather than claimed. Know that it is thick and pasty rather than a light gel, it pills if you put a hyaluronic serum underneath, and it leaves a white cast for about ten minutes.
- why: Dries down matte, stays through a sweaty day, and makeup goes over it.

**Fixderma Shadow Sunscreen SPF 50+ PA+++ Gel, 40 g**
- what: A gel sunscreen at SPF 50+ and PA+++, 40 g, from a pharmacy-facing brand that sells through dermatologists as well as marketplaces.
- does: It is the tube you can replace without thinking about the money: Rs 404 for 40 g, about Rs 1,010 per 100 g against Rs 1,162 for the Re'equil above, and the gel goes on clear. The listing claims no white cast and the tube prints non-comedogenic, which is the pair of claims oily and acne-prone skin is actually shopping for. It is also the lighter of the two on the skin: a gel that sinks in rather than the dry-touch paste above.
- beat: Where it loses is one grade of UVA cover. This is PA+++ and the Re'equil card above is PA++++, and that grade is about the UVA that drives pigmentation and ageing rather than the UVB that burns you, so if you use a retinoid, have melasma, or are outdoors through the afternoon, the extra Rs 177 on the 50 g Re'equil is buying the thing this tube does not have. The saving is smaller than it looks, about 13 per cent per gram, and you get 40 g here against 50 g there, so at a gram a day this is about six weeks and the Re'equil is about seven. Know that neither is a measured comparison: the grades are what the packs print. Not good for anyone who wants the highest UVA grade, or who wants a finish that stays matte into a Delhi evening - a gel is lighter than a paste but it is not matte.
- why: Goes on clear with no white cast, one UVA grade under the Re'equil.

### Personal care / skincare / oil-free-moisturiser
- **branch gate** — Water-based hydration that sinks in before you leave the bathroom.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The card here was the Minimalist Vitamin B5 10% gel at Rs 349, 4.3 from 79,339 ratings, a good product written for oily and combination skin. This face is dry with recurring pimples, so an oil-free gel is the wrong step and the branch is closed rather than kept for a customer he is not. What would open it is a gel that prints a barrier lipid alongside its humectant, unscented, at a stated price per 100 g.

### Personal care / skincare / dark-spot-serum
- **branch gate** — An active aimed at pigment left behind by old breakouts.

**Minimalist Alpha Arbutin 2% Face Serum, 10 ml**
- what: A 2% alpha arbutin serum with hyaluronic acid. Alpha arbutin is a tyrosinase inhibitor: it slows the enzyme that makes new pigment instead of bleaching what is already there.
- does: It is the slow, gentle route to fading melasma and old acne marks, and 2% is the top of the range that is sold without a prescription. It is fragrance-free, it layers under sunscreen without balling up, and it does not thin the skin the way an acid does, so it can be used every night for months.
- beat: It wins on evidence and on label honesty: a named 2% active with no fragrance or essential oils, at a bottle price that runs a few months at three drops a night. Where it loses is speed and scope: alpha arbutin takes eight to twelve weeks to show, it will not touch active acne, and it is not in the same league as prescription tretinoin or hydroquinone for melasma. It also only works if a sunscreen goes on every morning - without that the pigment comes straight back. Suits melasma and post-acne marks on settled skin; if the marks are actually blocked pores, the salicylic serum is the right one.
- why: The slow, gentle way to fade old marks: no acid, no sting.

### Personal care / skincare / acne-treatment
- **branch gate** — Something that treats the spot, not just the skin around it.
- **branch emptyHead** — Acne treatment is a pharmacy product, not a shelf pick
- **branch empty** — The actives that actually treat acne are the problem. Benzoyl peroxide and adapalene are sold here as pharmacy products with rating counts in the hundreds, and the high-volume acne listings on Flipkart are cleansers and moisturisers for acne-prone skin - The Derma Co Sali-Cinamide wash at 4.2 with 2,50,895 ratings, Dot & Key Cica at 4.3 with 21,822 - which do a different job and belong in their own branches. There is no treatment here with the ratings to stand behind, so the branch stays empty rather than taking a wash and calling it a treatment.

### Personal care / skincare / fragrance-free-moisturiser
- **branch gate** — A cream that prints a barrier lipid and a humectant, no parfum, and a price per 100 g.
- **branch fieldNote** — Gate rewritten on 30 Dec 2026 for a dry face with recurring pimples. It used to ask for an oil-free product, which is the wrong step for this skin. The bar is now a printed barrier lipid with a humectant, unscented.

**CeraVe PM Facial Moisturizer, 50 g**
- what: A light unscented night cream with niacinamide fourth in the list, three ceramides, cholesterol and hyaluronic acid.
- does: Niacinamide at that position does the two jobs his skin needs at once: it calms the inflammation behind a pimple and it reduces water loss, while the ceramides and cholesterol replace the lipids a dry face is short of. It is light enough to sit under nothing and carries no fragrance.
- beat: The aloe gel in his routine is water and a humectant with no lipid at all, so it adds water and lets it evaporate. This is the step that stops the evaporation; at Rs 2,210 per 100 g it is the dearest thing per gram in this batch, and it is a face product used in pea-sized amounts, not a body cream. The crowd is the thinnest in this batch, 1,567 against the Cetaphil cleanser's 459,889 next door; the pick is the formula, not the count.
- why: Niacinamide and three ceramides, unscented: the night cream for dry, spotty skin.

### Personal care / hair / anti-dandruff
- **branch gate** — An active at a printed strength, on a wash mild enough for a scalp that is already sore.
- **branch desc** — For flaking, itching and seborrheic scalp - a mild one with printed actives for ordinary dandruff, and the prescription strength for the case that will not settle.

**Minimalist Anti-Dandruff Shampoo 3.5%, 200 ml**
- what: An anti-dandruff shampoo with three actives and a mild detergent base: piroctone olamine and climbazole against the fungus, salicylic acid to lift the flakes, and a sulfosuccinate and glutamate system doing the washing.
- does: This is the anti-dandruff shampoo you can use like a shampoo. The actives are the two modern fungistats plus the exfoliant, which is the combination a dermatologist lists first for ordinary flaking, and the detergent base is mild enough that the scalp is not being stripped at the same time as it is being treated - no SLS, no SLES, pH printed at 5.0 to 6.0, which is where a healthy scalp sits.
- beat: It is not the strongest thing in the branch and it is not meant to be: for persistent, treatment-resistant dandruff a doctor goes to ketoconazole at 2%, which this is not. It also publishes no average score, so the card rests on the printed formula and the doctor's assessment rather than on a buyer number. Cost to own is Rs 374 for 200 ml, roughly two months at twice a week.
- why: Clears ordinary flaking without wrecking the hair, so it can be everyday.

**Nizral 2% ketoconazole solution, 50 ml**
- what: Ketoconazole at 2%, the strength a dermatologist reaches for when ordinary anti-dandruff shampoos have stopped working. Sold on a prescription.
- does: This is the stubborn case answered: ketoconazole is the antifungal a dermatologist names first for dandruff, and at 2% it is the treatment strength rather than the maintenance one. Two to four weeks of it, used as directed on the slip, is what clears a scalp that has shrugged off a shop-bought shampoo.
- beat: It is a medicine, not a shampoo to keep in the shower: the pharmacy marks it prescription-only, the dermatologist on the record says the 2% strength should be used on a doctor's advice, and using it long-term on your own is how a scalp ends up irritated rather than clear. Try the mild anti-dandruff shampoo above first, and go to a doctor if the flakes come back within weeks of stopping. Rs 286.70 for 50 ml is the cheapest thing in the branch and the only one you cannot simply buy.
- why: The treatment strength for flaking that has not budged: weeks, then back to normal.

### Personal care / hair / hair-fall
- **branch gate** — What the label actually claims, on a wash that does not strip the scalp it is meant to help.
- **branch desc** — For shedding and breakage, where the shelf has to say plainly that no shampoo on the market carries evidence for it.
- **branch emptyHead** — No shampoo carries evidence for this
- **branch empty** — Hair fall is not a shampoo job. D'Souza and Rathi (Indian J Dermatol 2015;60(3):248-254) describe a shampoo's role as cleaning, conditioning and acting as an adjunct in scalp disorders; neither that paper nor the 2025 multicentre review (Int J Trichology 2025;17(6):450-457) supports a shampoo changing shedding, and the patients in that review were on minoxidil or antifungal treatment, not on a shampoo alone. So this branch stays empty on purpose rather than filled with bottles whose front label names onion, biotin or caffeine and whose ingredient list starts with a lauryl sulfate. What to do instead: treat the scalp if it is flaking or itching - that is the anti-dandruff branch, and it is the one case where a shampoo does something measurable - and if the shedding is real, diffuse or lasting more than a few weeks, that is a doctor's question, not a shelf's.

### Personal care / hair / sulphate-free
- **branch gate** — Mild surfactants and no heavy fragrance, because sulphate-free alone does not mean gentle.
- **branch desc** — For treated, coloured or reactive scalps, where the whole formula matters. This card rests on the printed list alone: no dermatologist assessment of this product was found and none is claimed, because sulphate-free is a fact about the bottle rather than an effect. Just Herbs stays off the shelf for the opposite reason - it publishes no ingredient list anywhere, which is an answer in itself.

**SoulTree Licorice Hair Repair Shampoo, 250 ml**
- what: A glucoside-washed herbal shampoo with licorice and bhringraj, 250 ml, for hair that has gone dull or brittle rather than a scalp that is misbehaving.
- does: This is what sulphate-free looks like when it is real: every surfactant in the list is a glucoside or a glutamate, which are the mildest class in the dermatology literature, and the fragrance sits well below the herbal extracts rather than at the top where a cheap formula hides it. Licorice and bhringraj are the printed actives, and henna, hibiscus and methika are in the infusions.
- beat: Rs 1,400 for 250 ml is the most expensive wash in this category by a wide margin, and that is what the formula costs to make: an all-glucoside surfactant system is dearer than a lauryl sulfate one, so the price is the formula rather than the label. The maker prints no pH, which is the one number that would tell you how kind it is to a scalp that is already irritated, and a glucoside system lathers less than people expect, so it takes a couple of washes to stop reaching for more. Suits treated, coloured or dry hair that reacts to a lauryl sulfate; a flaking scalp needs the anti-dandruff branch instead.
- why: Washes without the stripping feeling, for hair gone dry on ordinary shampoo.

### Personal care / hair / everyday
- **branch gate** — Mild enough to use as often as you actually wash, at a pH close to the scalp's.
- **branch desc** — The one bottle for someone with no scalp complaint who washes several times a week - mild surfactants, no added fragrance, a printed pH.

**Minimalist Maleic Bond Repair Complex 3.5% shampoo, 100 ml**
- what: A fragrance-free everyday shampoo with a mild anionic base at pH 5.0, built around a maleic acid bond-repair complex with amino acids, panthenol and ceramide.
- does: This is the bottle for someone with no scalp complaint who washes three or four times a week: the detergent system is mild anionics rather than a lauryl sulfate, there is no added fragrance, and the pH is printed at 5.0 rather than left to the imagination. The bond-repair part is for hair that is coloured, heat-styled or simply long enough to have worn ends - maleic acid and the amino acid blend are what the maker prints on the front of the bottle, and the doctor on the record reads that list and says she would use it herself.
- beat: It is not an anti-dandruff shampoo and it will not treat a flaking scalp - that is the branch above. At Rs 198 for 100 ml it is roughly double the cost per wash of a supermarket bottle, and the bond-repair claim is a maker's claim with no percentage attached to the repair itself, only the 3.5% name on the front. No average score is published, so the card rests on the printed formula and the doctor's read of it.
- why: For hair with no complaint that just needs washing three or four times a week.

### Personal care / hair / conditioner
- **branch gate** — Smooths the mid-lengths and ends without weighing the root down.

**L'Oreal Paris Hyaluron Moisture 72H conditioner, 175 ml**
- what: A hyaluronic-acid conditioner for dry and frizzy hair, sold in a 175 ml tube. Meant to be left on for a minute and rinsed, not used as a leave-in.
- does: It is the conditioner that makes the most difference for the least money on hair that frizzes in Delhi air: a small amount through the mid-lengths and ends, a minute, rinse, and combing stops being a fight. It does not weigh fine hair down the way a keratin conditioner can.
- beat: It is silicone-based, so it coats the hair shaft and smooths it rather than repairing it; stop using it and the frizz comes back. Cost to own is the sachet or bottle price against what you use a wash; the maker prints no dose, so a per-wash figure would be this card's guess. Suits fine to medium hair that frizzes; coarse hair needs something heavier.
- why: Turns combing after a wash into a minute's work. Ends only, rinse.

### Personal care / hair / hair-oil
- **branch gate** — A scalp oil you will actually use often enough to matter.

**Pilgrim Spanish Rosemary and Biotin anti-hairfall hair oil, 100 ml, comb applicator**
- what: A rosemary and biotin oil in a 100 ml bottle with a comb nozzle, made to go on the scalp rather than the length, and to be washed out after an hour.
- does: It is the modern version of the hair-oil habit: thin, rosemary-scented, and delivered straight to the scalp by the comb nozzle instead of poured into a palm, which is the part that makes it usable on a weekday. The rosemary is there because one small trial put it near minoxidil over six months, and biotin is there because the label says so; what the oil reliably does is condition the scalp and make the hair you have look denser while it is in.
- beat: No oil grows hair, and this one's own buyers say so: the hair-growth sub-rating on the listing is 3.9 against 4.2 overall, which is the most honest number on the page. The rosemary trial behind the claim was small, and the effect, if any, takes months of use. It is a wash-out oil, so it is a twenty-minute job plus a shampoo, twice a week at best, and at Rs 336 for 100 ml it costs more than four times what a plain coconut oil does. Suits someone who wants a scalp treatment that does not leave them looking oiled, not someone hoping to regrow a hairline.
- why: A comb nozzle puts oil on the scalp, not the palm, so it takes seconds.

### Personal care / hair / leave-in-serum
- **branch gate** — Something left in the hair that takes frizz out without weighing it down.

**Livon Anti-Frizz Hair Serum with argan oil and vitamin E, 200 ml (2 x 100 ml)**
- what: Two 100 ml pump bottles of a clear serum with argan oil and vitamin E on the label, sold as a 200 ml twin pack.
- does: The first four ingredients are silicones - cyclopentasiloxane, dimethiconol, C10-11 isoparaffin and dimethicone - and that is exactly what a leave-in serum is for: a light film over the shaft so a humid morning cannot swell the hair and lift the cuticle. Two pumps through damp hair before you comb it, and the flyaways lie down and stay down. Argan oil and vitamin E are in the formula, but they sit behind three silicones, so treat them as label company rather than treatment.
- beat: It is a coating, not a repair: wash it out and the hair is exactly as it was, and over-applied it builds up and drags fine hair flat. Silicone belongs on the hair, not the scalp, so keep it below the ears if your scalp is oily or flaky. Cost to own is the price per millilitre; how many uses a bottle gives is your own rate, and the twin pack means buying two bottles whether you want them or not. The listing files it under women's products, though the label says all hair types.
- why: A light film so a humid morning cannot swell the hair into frizz.

**Beardo Hair Serum with argan oil, 50 ml**
- what: A 50 ml pump bottle of clear serum with argan oil, sold in a kraft box, made and marketed for men.
- does: The small bottle is the point: 50 ml fits a wash bag, and one pump covers short hair, so it is the bottle you finish before it turns. It takes the frizz out of a grown-out cut and puts a little shine on short hair without the wet look a pomade leaves.
- beat: Its own buyers rate hair growth 3.6 out of 5 against 4.2 for the serum overall, so the growth line on the box is the weakest claim it makes - buy it for frizz and finish, not for regrowth. At 50 ml it is the dearest per millilitre here, several times the Livon's price for the same volume, though short hair uses less, so the two even out over a few months. Suits someone who wants one small bottle in a bag rather than a twin pack in the bathroom.
- why: A small bottle for a wash bag, one pump for short hair, so it finishes before it turns.

### Personal care / hair / colour
- **branch gate** — A colour you apply at home that covers grey without wrecking the hair you have.

**Bigen B-102 Brown Black men's beard colour, 40 g colour plus 40 g developer**
- what: A no-ammonia cream colour in two tubes with a comb applicator, sold for beard and hair grey coverage rather than for changing your shade.
- does: The cream is thick enough not to run, which is what makes it usable on a beard you are doing yourself in front of a mirror, and the comb gets it down to the skin between short hairs. Brown Black reads as natural rather than flat black, so a first grey patch does not announce itself. No ammonia means the smell is mild enough to sit through at home. Two 40 g tubes mix one-to-one, which is several beard applications to a pack.
- beat: The pack is small for the money: reviewers on the listing say the quantity is less and call it over-priced for what arrives, so a full beard needs a second pack on the shelf. At Rs 459 a pack it is the dearer way to cover grey than a Garnier box, and it is slower to apply because you work it in with the comb rather than brushing a cream on. If you want to shift your shade rather than cover grey, this is the wrong product. Suits someone touching up a beard or sideburns every few weeks and willing to pay for no drip, no ammonia and a shade that does not look dyed.
- why: A thick cream that does not run, for a beard you are colouring in a mirror.

**Garnier New Naturals ammonia-free keratin hair colour, Shade 3 Darkest Brown, 70 ml + 60 g**
- what: A permanent cream colour with no ammonia, in a dark brown dark enough to cover grey without reading as black, one application to a box.
- does: This is the shade that does the job a man with a fixed routine actually has: grey at the temples and in the beard shadow, covered without a colour that announces itself. Darkest Brown lands close to natural Indian hair rather than the flat black most men's dyes give, and with no ammonia the smell and the sting on the scalp are both milder, which is what makes doing it at home on a Sunday tolerable. Mixes one to one, thirty minutes, rinse.
- beat: It is still a permanent dye with a developer, so the grey comes back in four to five weeks and the root line is the thing you keep paying for: about Rs 240 a box, and five touch-ups a year is the habit this assumes rather than anything Garnier prints. It will not lift your hair lighter - going up in lightness needs bleach and a salon - and one box covers short hair only. Suits covering grey or even-ing out the beard shadow at home, not a visible shade change.
- why: Covers grey at the temples without the flat, inky look that says dyed.

### Personal care / hair / styling
- **branch gate** — A product that holds a short cut in shape through a working day and still looks like hair.

**Arata Medium Hold Styling Cream, 100 ml**
- what: A styling cream: a leave-in that holds shape with polymers instead of wax, so the hair stays soft and can be re-run with the fingers through the day.
- does: Medium hold with a natural finish is the pair a short cut actually needs. It keeps the shape without the hair reading as coated, and the maker prints a humidity claim, which is the thing that flattens a style in a Delhi summer by two in the afternoon. It is water-soluble, so shampoo takes it out and it does not build up along the hairline.
- beat: It will not hold a slicked wet look or a spike that has to survive a helmet - that is the gel below. No rating is claimed, because the brand store publishes none, so this rests on printed claims rather than on owners. At a fingertip a day, 100 ml is roughly two months of use, which is the cost to own.
- why: Holds the shape through a working day and the hair still moves. For flop by lunchtime.

**Arata Strong Hold Styling Gel, 100 ml**
- what: A strong-hold gel for a set, slicked or spiked style: the polymer film is the hold, and the wet look is the point.
- does: This is the one that keeps a shape through a full working day and past it - 72 hours of hold and a humidity claim on the pack, with enough flexibility that the hair does not crack when it moves. At Rs 449 for 100 ml it is the cheaper of the two Arata products.
- beat: The glossy wet look is the trade: at six in the evening the hair reads as product, which is exactly what this branch's gate asks a card not to do. Take the cream above when the hair has to look like hair; take this when the shape matters more than the finish. No rating is claimed, because the brand store publishes none.
- why: A firmer hold than the cream, still not stiff: for hair that falls flat by noon.

### Personal care / hair / tools
- **branch gate** — Something that gets short hair dry and pointed the right way before product goes in.

**Nova NHP 8232 Professional hair dryer, 2000 W, with concentrator, comb and diffuser**
- what: A 2000 W dryer with a concentrator, a comb attachment and a diffuser, at Rs 1,799, for a man who wants his hair dry and sitting where he put it before the clay goes in.
- does: The concentrator is the part that matters: it aims the air at the roots and along the direction you want the hair to lie, which is how you get volume at the front and a flat side without a brush and ten minutes. Two thousand watts dries short hair in under two minutes, and the cool shot sets the shape so it holds longer than it would after hot air alone. The comb attachment is useful for longer hair, the diffuser for anyone with any curl.
- beat: It is a salon-shaped dryer, so it is bulky and it wants a 15 A socket at full power; on a shared extension it will trip a 6 A circuit. The same brand's NHP 8215 is Rs 1,398 with 1800 W and 1,02,451 ratings, and for short hair it does nearly the same job for Rs 400 less. There is no ionic or brushless claim here, so it is a plain hot-air dryer, not the fast modern kind. Suits someone who blow-dries most days and wants attachments and a cool shot rather than the cheapest thing that blows hot air.
- why: The concentrator aims air where you want it, for volume at the front without a brush.

**Winston Ionic foldable hair dryer, 1400 W, with snap-on concentrator**
- what: A 1400 W dryer with a folding handle, ionic claim and a magnetic snap-on concentrator, at Rs 949, for a small bathroom shelf or a bag.
- does: It folds into roughly the size of a paperback, which is the whole reason to own it: it goes in a cabin bag and does not need shelf space. The snap-on concentrator gives enough direction for short hair, the cool shot sets the shape, and the ionic claim is meant to cut frizz on hair that goes fluffy in Delhi humidity.
- beat: At 1400 W it is slower: thick or long hair takes a few minutes more than the Nova, and the motor is a small one, so it will not last as long as a salon dryer under daily use. The plastic body and the hinge are the parts that fail first, and the ionic label on a Rs 949 dryer is a claim rather than something you will feel. Suits short hair, a shared bathroom, or a dryer that lives in a bag; anyone drying daily should spend the extra on the Nova.
- why: Folds to the size of a paperback, with enough power for short hair.

### Personal care / shaving-and-grooming / razors-and-blades
- **branch gate** — A razor that shaves close and edges a beard line without a second tool, on blades you can keep buying.

**Gillette Fusion 5 manual razor with one cartridge and a stand, five blades plus a back trimmer**
- what: A five-blade manual razor with a single blade on the back for edging a beard or a sideburn, sold with one cartridge and a stand for Rs 399.
- does: The back blade is the part that earns this over a cheaper razor: it edges a beard line and gets under the nose without a second tool, which is what a man who keeps a beard actually needs. Five blades with a lubricating strip give a close shave on the neck with fewer passes, and the metal handle has enough weight that you are not pressing to make it cut.
- beat: The handle is cheap and the cartridges are not: a ten-pack is Rs 1,709, about Rs 171 a cartridge, and at two to three weeks a cartridge that is roughly Rs 250 to 350 a month for as long as you shave. A Mach3 costs less per cartridge and shaves nearly as well; a double-edge safety razor costs almost nothing per blade and takes a month to learn. It is also the wrong tool for anyone who shaves once a week, because five blades and a strip clog on long stubble. Suits a daily or every-other-day shave with a beard to edge, where the back blade saves a second tool.
- why: The back blade edges a beard line and gets under the nose without a second tool.

### Personal care / shaving-and-grooming / trimmers
- **branch gate** — A cordless trimmer that keeps a beard even and does body hair without a second device.

**Philips Multigroomer MG3724/30, 7-in-1 trimmer**
- what: One cordless body with seven heads: a beard trimmer, a body groomer, a nose and ear trimmer, a detailer and combs. Fully waterproof, sixty minutes of runtime, and a five-year warranty if you register it.
- does: It is the one-tool answer for a man who keeps a beard and does not want three devices in the bathroom. The body groomer head is the part that earns its place, because body hair is where a beard trimmer alone leaves you; the waterproof body means the whole thing goes under the tap afterwards instead of being picked at with a brush. Sixty minutes is about two months of beard trims on one charge.
- beat: Charging is the weak point and the buyers say so: about sixteen hours on the plug, so it is a charge-overnight tool and a flat battery is a day, not an hour. The sub-ratings are the honest read: battery backup 3.9 and precision 3.9 against 4.2 overall, which means it trims a beard well and does not cut a sharp fade line the way a barber's clipper does. It is not a shaver - it will not take you to bare skin - and the heads are small, so a full body groom takes a while. Suits one tool for beard, body and nose on a budget, not someone chasing a fade.
- why: One tool for beard, stubble and body, so the shelf stops filling with gadgets.

### Personal care / shaving-and-grooming / shaving-gel-and-cream
- **branch gate** — Something between the blade and the skin that stops razor burn without hiding the jaw line.

**Gillette Series shave gel for sensitive skin with aloe, 60 g tube**
- what: A 60 g tube of shave gel with aloe, sold for skin that stings after a shave, at a price that makes it the cheap way to stop razor burn.
- does: Gel rather than foam is the point: it goes on thin, stays where you put it and lets the blade run over the jaw and neck without the cushion collapsing, which is where most razor burn comes from. Aloe does the soothing rather than the shaving, and the tube means no aerosol and no can to throw away. At Rs 99 a tube it costs less than one Fusion cartridge, which is Rs 171 in a ten-pack.
- beat: Sixty grams is small: at Rs 165 per 100 g it is dearer by weight than a shaving cream in a bigger tube, so a daily shaver will be buying it often, roughly a tube a month. It does not lather like a soap or a cream, which some people miss, and it will not fix a blade that is past its life - most razor burn is a blunt blade, not the gel. Suits a sensitive neck and a cheap trial of whether gel suits you at all; anyone shaving daily should price the larger tube or a cream before settling on this one.
- why: Goes on thin and stays put, so the blade runs over the jaw without the cushion collapsing.

### Personal care / shaving-and-grooming / aftercare
- **branch gate** — What goes on the skin after the blade stops: a scent to finish with, or something that calms the redness.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. Both cards failed. The Bombay Shaving Company turmeric and sandalwood after shave lotion has alcohol as its first ingredient and denatured alcohol as its last, perfume third, menthol sixth and a yellow dye: on freshly shaved skin that stings, dries, and hides the sting with cold, which is a scented toner wearing the word lotion. The LetsShave after shave balm publishes no full ingredient list anywhere reachable, and a brand that will not print its list has answered the question by refusing to. What would open this is an aftercare product with a printed list, no alcohol high in it and no fragrance; if nothing in the Indian market meets that, the branch stays empty.

### Personal care / shaving-and-grooming / deodorant
- **branch gate** — Something that keeps the underarm from smelling through a working day, without stinging.

**Nivea Men Fresh Active deodorant roll-on, alcohol-free, 50 ml**
- what: A 50 ml roll-on deodorant with no alcohol and an ocean-clean smell, at Rs 161, for the everyday job of not smelling at the end of a day in Delhi.
- does: It goes on dry from a roll-on, so nothing lands on a shirt, and the antibacterial part works on the smell rather than covering it with a stronger smell. No alcohol means it does not sting freshly shaved skin, which matters if you shave your underarms or your neck. Fifty ml sits in a bag without leaking, and one pass under each arm is enough.
- beat: It is a deodorant, so it will not stop you sweating - nothing without aluminium does, and this has none. The 72-hour claim is a lab number; in a Delhi summer you will want it again the next morning. The ocean smell is pleasant and forgettable, which is the point, but it is not a fragrance anyone will notice in a good way. Suits daily wear under a shirt, hot commutes and a man who wants the cheapest thing that reliably works.
- why: Goes on dry, so nothing lands on a shirt, and it works on the smell itself.

**Chemist at Play 5% AHA underarm roll-on with lactic acid, aqua fragrance, 40 ml**
- what: A 40 ml roll-on that puts 5% lactic acid under the arm instead of perfume, at Rs 359, for someone whose problem is smell that comes back by afternoon and dark, irritated underarm skin.
- does: This is the modern answer in the branch: an AHA exfoliates the dead skin and the bacteria that turn sweat into smell, so the odour is reduced at the source rather than masked for a few hours. No alcohol, so no sting, and the aqua smell is light. Used daily it also fades the darkened skin that years of shaving and old deodorants leave behind.
- beat: It costs nearly double the Nivea per millilitre - Rs 897 per 100 ml against Rs 322 - and 40 ml goes quickly at daily use. The pigmentation results come from a consumer study, not a dermatology trial, and an AHA can sting if you have just shaved or have broken skin, so it is not a post-shave product. Like every deodorant here it does not stop sweat. Suits a man who has tried ordinary roll-ons and still smells by evening, or who wants the dark patches under his arms to fade.
- why: Exfoliates where the smell starts, so it lasts into the evening rather than hours.

### Personal care / body-and-bath / body-wash
- **branch gate** — A wash for the body that cleans without stripping, in a size that survives daily showers.

**CeraVe SA Smoothing Cleanser, 236 ml**
- what: A fragrance-free salicylic cleanser with three ceramides, mild surfactants and a published full ingredient list.
- does: It clears the blocked pores on upper arms, back and chest over weeks rather than in one wash, and it does it without stripping - the surfactants are the mild ones, and the ceramides and niacinamide are there to leave the barrier better than they found it. It works on the face as well, which is why one bottle covers both.
- beat: This is the card the new bar asks for: the full ingredient list is published, the actives are named with their partners, and the surfactants are the gentle class rather than SLS. The card it replaces, Be Bodywise's 1% salicylic wash at Rs 349, named its active and no complete formula, and on a rinse-off the surfactant system is most of what touches the skin. Price is not the reason either way: at Rs 1,169 for 236 ml this costs more per wash than the D2C bottle, and it earns the place on what is in it. It is a face wash as much as a body one, and it is the pick in the salicylic face wash too.
- why: Salicylic acid with three ceramides and niacinamide, in a fragrance-free mild base.

### Personal care / body-and-bath / body-lotion
- **branch gate** — A cream that prints its ceramides and its petrolatum, no parfum, and a per-100 g price you can keep paying.
- **branch desc** — A cream or lotion for dry skin that carries barrier lipids and no fragrance, at a price a daily user can keep paying.

**CeraVe Moisturising Cream, 454 g**
- what: A rich, unscented cream for dry to very dry skin, face and body, built on three ceramides, cholesterol and petrolatum in a 454 g tub.
- does: It puts back the lipids dry skin is short of rather than only sealing water in: ceramides NP, AP and EOP with cholesterol and phytosphingosine, petrolatum as the occlusive, glycerin and sodium hyaluronate holding water. Twenty-four ingredients, none of them fragrance.
- beat: Cetaphil's cream costs Rs 401 per 100 g and carries no ceramide or cholesterol at all, only petrolatum and glycerin; Bioderma's Atoderm costs Rs 805 per 100 ml. This is the only cream in the set that carries the full ceramide-and-cholesterol pair at a price a daily full-body user can keep.
- why: Ceramides, cholesterol and petrolatum in one unscented cream, at Rs 393 per 100 g.

**Cetaphil Moisturising Cream, 453 g**
- what: A thick unscented cream of petrolatum, glycerin and dimethicone with panthenol, niacinamide and two seed oils, in a 453 g tub.
- does: It seals water in and holds it there: petrolatum third, glycerin second, dimethicone smoothing the finish, with panthenol and niacinamide for comfort. Twenty-six ingredients and no fragrance, which is the whole of what most dry skin needs.
- beat: It loses to the CeraVe above on the one thing that decides a barrier cream, since it carries no ceramide and no cholesterol, and it is eight rupees dearer per 100 g. It wins on the sample: 175,707 ratings against 12,116, and it is the cream to take if petrolatum alone has always been enough.
- why: The unscented workhorse: petrolatum, glycerin and panthenol, and the largest buyer record here.

### Personal care / body-and-bath / body-lotion-very-dry
- **branch gate** — A cream that prints a ceramide with cholesterol or a named anti-itch agent, no parfum, price per 100 ml.
- **branch desc** — For shins and arms that flake and itch through a Delhi winter, and for skin that has had eczema flares.

**Bioderma Atoderm Intensive Baume, 200 ml**
- what: An unscented balm for very dry to atopic-prone skin, with three ceramides and cholesterol for the barrier and PEA for the itch.
- does: It does two jobs at once: rebuilds the lipid barrier with the ceramide-and-cholesterol set, and quiets the itch with palmitamide MEA, which is the ingredient most lotions for dry skin do not carry at all. Mineral oil sits third as the occlusive and glycerin second as the humectant.
- beat: Aveeno's Dermexa below is the shorter formula and the cheaper-looking tube, but it carries one ceramide and no cholesterol and costs more per millilitre, Rs 837 against Rs 805. This is the one for skin that scratches at night rather than skin that is merely tight.
- why: Ceramides plus PEA for the itch, unscented: the one for skin that scratches at night.

**Aveeno Dermexa Daily Emollient Cream, 200 ml**
- what: An unscented cream for very dry, atopic-prone skin, built on colloidal oatmeal and one ceramide in a 19-ingredient formula.
- does: Oat does what a lipid cannot: the avenanthramides in colloidal oatmeal calm the inflammation and the histamine release behind the itch, while petrolatum and ceramide NP seal and patch the barrier. Eighteen ingredients is the shortest list of any cream here.
- beat: It loses to Bioderma on the barrier - one ceramide, no cholesterol - and costs more per millilitre, so it is not the first pick for very dry skin. It stays because oat is a different mechanism and the formula is the least likely of the set to react on skin that has already flared.
- why: Colloidal oatmeal and one ceramide in 19 ingredients, unscented, for flaky atopic skin.

### Personal care / body-and-bath / body-lotion-rough-bumpy
- **branch gate** — A cream that prints its keratolytic and its strength, urea or salicylic or lactic acid, with no parfum.
- **branch desc** — For the hard bumps on the back of the arms and the fronts of the thighs, and for shins that stay scaly however much cream goes on.

**CeraVe SA Smoothing Cream, 177 ml**
- what: An unscented cream that exfoliates and repairs at once: 10% urea with salicylic and lactic acids, three ceramides and cholesterol in a 177 ml tube.
- does: Urea at 10% both holds water and breaks down the hard keratin that makes a bump feel like a bump, and the salicylic and lactic acids loosen the plugs on the arms and thighs. The three ceramides and cholesterol are there so the exfoliation does not leave the barrier worse than it started.
- beat: Be Bodywise below does the urea for a third of the price but publishes no ingredient list to check, and carries no acid and no ceramide that can be read. This is the only carded product in the branch that exfoliates and repairs from one printed list; its weakness is that it is an imported 177 ml tube with 167 ratings behind it.
- why: 10% urea and salicylic acid with ceramides: the one that smooths bumpy arms.

**Be Bodywise 10% Urea Body Lotion, 300 ml**
- what: A 300 ml lotion built on 10% urea with shea, mango and kokum butters, for very dry and flaky skin.
- does: Urea at 10% is the right strength for flaky shins and hard bumps, and it costs Rs 183 per 100 ml, which makes it the cheapest way to find out whether urea works on his skin before spending on the CeraVe SA.
- beat: It is here as the value option and not as the pick: the urea percentage is printed, but the brand publishes no ingredient list, so what sits beside the urea cannot be judged, and it carries no acid to go at the bumps. At a third of the CeraVe SA's price that is a fair trade for someone trying urea for the first time.
- why: 10% urea for Rs 183 per 100 ml: the cheap way to try urea on flaky shins.

### Personal care / body-and-bath / body-lotion-scented
- **branch gate** — A cream whose fragrance is named and placed in the list, and whose price buys more than the scent.
- **branch desc** — Where the reason to buy is how it smells, and the question is whether the formula underneath earns the price.

**L'Occitane Almond Smoothing Milk Concentrate, 200 ml**
- what: A scented almond body cream, 200 ml, sold as firming and smoothing, in a jar that costs Rs 2,800 per 100 ml.
- does: It moisturises with glycerin fourth and sweet almond oil eighth, and it smells like almond marzipan because of a fragrance built from nine named components plus bergamot peel oil. It is pleasant to use, which is the point of it.
- beat: It does not beat anything on formula: no ceramide, no cholesterol, no urea, no petrolatum, and a fragrance load that the patch-test data names as the commonest cosmetic allergen family. Against the CeraVe cream it costs seven times as much per 100 ml for less barrier repair. Buy it if the scent is what he wants, not as a treatment for dry skin.
- why: A scent, not a treatment: nine fragrance components, no barrier lipid, Rs 2,800 per 100 ml.

### Personal care / body-and-bath / foot-care
- **branch gate** — A cream that prints its urea strength and a keratolytic, with no parfum, and a price per 100 g.
- **branch fieldNote** — Swept on 30 Dec 2026 against the new bar, which is printed strength rather than a scent. The reference product for a split heel is Flexitol Heel Balm at 25% urea, and in India it is an import: Rs 1,919 for 56 g from one reseller and Rs 2,099 from another, no Indian marketplace listing and no local buyer count, so there is no price or crowd to read. The Indian 25% and 40% products all print a defensible strength and none of them has a crowd: Clensta 25% urea roll-on Rs 249 on Amazon at 4.5 from 23 reviews, smartdrops 25% roll-on Rs 158 on Flipkart with no rating, NMF e 40% Rs 490 at 4.1 from 2 reviews, HALPERN 40% with 2% salicylic Rs 197 and NOXUVO 40% with 2% salicylic Rs 298 with none. A 40% urea cream is the right answer for a cracked heel and none of those is a product a person can buy on a stranger's say-so, so the branch keeps the one card that has both a printed strength and 1,985 ratings, and the note says what would open a second card: any of those brands reaching a four-figure rating count.

**Fixderma Foobetik 20% Urea Foot Roll On with 5% Lactic Acid, 60 ml**
- what: A 60 ml roll-on with 20 per cent urea claimed and 5 per cent lactic acid, shea butter, tea tree leaf oil and camphor, with no parfum.
- does: Lactic acid sits second and urea fourth, so the acid does the exfoliating and the urea holds water in. For a heel that has actually cracked, 20 per cent urea is treatment strength, where the 10 per cent cream it replaces is maintenance.
- beat: The 10 per cent urea cream it replaces carries 48 ingredients with parfum among them, so this is stronger and unfragranced both. Three things weigh against it: urea sits fourth, so the 20 per cent is the label's claim and the order does not support it; 251 ratings is a thin crowd; and tea tree with camphor can sting skin that is already broken.
- why: 20% urea claimed, 5% lactic, no parfum: treatment strength, not maintenance.

### Personal care / body-and-bath / intimate-wash
- **branch gate** — A wash that prints its pH number, carries lactic acid, and names where the fragrance sits.

**i-feel Gentle Intimate Hygiene Wash with Tea Tree, Neem and Tulsi, 100 ml**
- what: A 100 ml wash for the vulva, printed at pH 3.5 and built on glucoside surfactants with lactic acid, no sulphate and no alcohol.
- does: The base is the point: lauryl, decyl and coco glucoside with cocamidopropyl betaine clean without the soap and sulphate that strip that skin, and lactic acid at a printed 3.5 holds the acidity the area keeps on its own. Sixteen ingredients, all printed, and no alcohol or paraben among them.
- beat: Where it loses is the fragrance: parfum sits twelfth of sixteen and the tea tree oil perfumes as well, so it is not the wash for skin that has already reacted. What it beats is the shelf's default, a scented shower gel on a soap base with no pH printed at all. Cost to own is about 700 rupees a year at daily use, Rs 94 per 100 ml in the 300 ml.
- why: A 3.5 wash on sugar surfactants, with lactic acid and the fragrance named at 12 of 16.

### Personal care / fragrance / discovery-sets
- **branch gate** — A set that says which scents, what volume and what strength, so you can try before committing.
- **branch desc** — A discovery set is not judged like the bottle it samples, and the difference is the point. The bar exists to stop a bad product being recommended; a sampling set produces information, the money at risk is small and bounded, and the buyer is deliberately buying an experiment. So the gate here is composition, concentration, price per millilitre and an authorised channel, and the buyer score is reported rather than used as the door. This set prints all three: 13 named fragrances, 2 ml each, extrait de parfum at over 20 per cent oil, from the house own site.

**NEESH Discovery Set, 13 x 2 ml extrait de parfum**
- what: A box of 13 two-millilitre vials of NEESH extrait de parfum, 26 ml in all for Rs 2,950, which is the cheapest honest way to find out which of a house fragrances you actually want to wear.
- does: Each vial is two millilitres, which is around twenty sprays, enough to wear a fragrance for two or three days rather than sniff it once on a paper strip. That is the difference between a sample and an experiment: you find out how it behaves on your skin at hour six, not just what it smells like in the first minute. The house prints all 13 names and their families, so you know what you are getting, and the extrait concentration at over 20 per cent oil is why 2 ml goes as far as it does.
- beat: Where it loses: Rs 113 a millilitre is more than a designer eau de toilette costs per millilitre at retail, so this is not a cheap way to buy perfume, it is a cheap way to avoid buying the wrong bottle. Thirteen is a lot of vials and some will be wasted on you; the house prints the families, not a way to choose only the ones you want. It is an Indian house rather than a French one, which matters if you want a known name on the bottle. Suits anyone about to spend Rs 10,000 or more on a full bottle, and anyone who wants to wear something nobody at the office has.
- why: Each vial is about twenty sprays: two or three days of wearing, not a paper strip.

### Personal care / fragrance / bottles
- **branch gate** — A house that prints its strength, its ageing and its notes, with a nose named and a channel into India.

**Amouage Amouage Reflection Man, 100 ml eau de parfum**
- why: 25% oil and eight weeks of ageing, printed by the house, composed by Lucas Sieuzac.

### Personal care / fragrance / indian-houses
- **branch gate** — An Indian house selling direct, that prints its concentration and its notes and names its perfumer.

**Bombay Perfumery Bombay Perfumery Calicut, 100 ml eau de parfum**
- why: A 100 ml eau de parfum by Jacques Chabert, with the whole pyramid printed.

### Pets / dog-food / dog-food-dry
- **branch gate** — Complete food a healthy adult dog can eat every day, with meat first instead of grain.
- **branch fieldNote** — Seven dog foods sold in India were opened at their own pages for a printed protein and fat figure with a named first ingredient. Four print one and are carded or recorded here; Pedigree and Purepet were carded before this pass and come off because each loses the printed fact to the two cards above, and their only case was cost. Drools prints no figure on its own page at all, Kennel Kitchen prints its analysis only in a retailer's description, and Orijen's Indian page prints its ingredient split but no percentage.
- **rejected: Royal Canin Medium Adult** — Rs 820 a kilo, the cheaper card in the branch. Complete feed for an adult medium breed, crude protein 25.0%, and the composition opens on maize, maize flour and wheat - a cereal-led recipe at 25% protein against Farmina's 33% on dry matter with 46% named chicken. It loses on the branch's own gate, which asks for meat first instead of grain, not on price.
- **rejected: Orijen Original** — The other plausible challenger at the top end: named fresh chicken and turkey with wild-caught fish, sold in India through Orijen's own store and the specialist pet retailers. Its protein figure has not been read from the maker's page yet, so it is recorded here as a candidate that is still open rather than as a food that lost.

**Farmina N&D Pumpkin chicken and pomegranate, adult medium and maxi, 2.5 kg**
- beat: What it wins on is the recipe. Chicken is the first ingredient by weight at 24% and a further 22% is dehydrated chicken protein, so 46% of the bag is named chicken before cooking, and the protein lands at about 33% on a dry-matter basis - which is what a dog food is actually judged on, since the as-fed figure is diluted by moisture. It is a complete food for the adult life stage printed on the bag, with no cereals and no artificial preservatives, and its vitamin and mineral additions are printed rather than implied. What it is not: a food with an independent Indian test behind it, and the maker's page does not print the country of manufacture, so the card says that rather than assuming Italy. What it costs: Rs 1,054 a kilo against the Royal Canin card's Rs 820, which is a real premium for a named-protein recipe rather than a badge.
- why: Chicken is 24% of the recipe and dehydrated chicken another 22%: named animal protein.

**Royal Canin Medium Adult dry dog food, 4 kg**
- why: Sized for a dog of 11 to 25 kg; dogs loose on grain food often settle on it.

### Pets / cat-food / cat-food-dry
- **branch gate** — Complete dry food a cat will finish, with the taurine it cannot make itself.

**Farmina N&D Prime adult cat food, chicken and pomegranate, 1.5 kg**
- what: A grain-free adult cat food whose protein is animal protein, not a cereal blend.
- does: It prints the animal share of its protein and the two chicken fractions at the head of the ingredient list, which is what separates it from a supermarket bag.
- beat: Whiskas, the card that stood here, argued from kibble size and a fish smell, which says nothing about what is in the bag. Farmina prints 98% of protein animal origin, no grain, and chicken as its first two ingredients.
- why: 98% of its protein is animal and there is no grain in the bag.

### Pets / grooming / clippers
- **branch gate** — Clippers that cut a coat without pulling, for a dog that needs a trim between groomer visits.
- **branch emptyHead** — The store is readable now; the decibel figure is not printed
- **branch empty** — Re-read on 29 Dec 2026. The maker route that was dead is not the only one: VGR's own store (vgrofficial.in) is readable and sells the V-209 pet clipper at Rs 4,199, and its record prints more than any marketplace listing here - a ceramic blade, five RPM steps from 5,000 to 7,000, a zoom wheel from 0.8 to 1.8 mm, IPX7 waterproofing and a 200-minute runtime. What it still does not print is the noise level in dB and whether the blade is replaceable, which are the two facts this branch is closed on: a clipper that frightens the dog is the failure mode, and a blade you cannot replace makes a Rs 4,199 tool disposable. Wahl's Indian sites still do not resolve. What would earn the place: a clipper whose own record prints its noise in dB and a replaceable blade.

### Pets / litter-and-hygiene / litter
- **branch gate** — Litter that clumps so the tray lasts, and does not track across the floor.

**Meowsi by HUFT OdourShield unscented clumping cat litter, 5 kg**
- what: Five kilos of unscented clumping clay litter with activated carbon blended in, enough for one cat for about a month of full changes with daily scooping.
- does: It clumps hard and fast, so the tray is scooped rather than emptied: the clump lifts out whole and the clean litter around it stays dry, which is what makes a bag last. The carbon is the part that matters in a small flat, because it adsorbs the ammonia instead of perfuming over it, and unscented means a cat with a sensitive nose does not refuse the tray.
- beat: Where it loses: clay is heavy and it tracks, so a mat at the tray mouth is part of the cost, and 99% dust-free still means dust when you pour a fresh bag. A bag of this size is also awkward to store in a small bathroom. Nobody has rated this litter anywhere I can reach, so the case rests on the spec and on HUFT making it themselves rather than on owners. Suits one cat in a flat where the tray sits in a room people use.
- why: The clump lifts out whole, so you scoop the tray instead of emptying it.

**Drools Clumping bentonite cat litter, lavender, 5 kg in 2 refills**
- what: A clumping bentonite litter with a lavender scent, 5 kg in two refills, at Rs 323 - about Rs 65 a kilo.
- does: Clumping bentonite is the type that holds a clump together on the scoop, which is what decides whether a tray lasts a fortnight or a week, and this is the cheapest per kilo of the litters with a real sample behind them. The lavender is doing work in a small flat: the reviews that complain about it are the ones that wanted it to cover more smell, not the ones that found it too strong.
- beat: Scented, so a cat that avoids a perfumed tray will avoid this one - take the unscented Meowsi if that is your cat. The listing's own reviews run back three years, which says the product is established rather than fresh, and one of the visible reviews asks for more quantity at the price, so a 5 kg pack is about a month for one cat. Dust-free is the bag's claim, not a tested figure.
- why: Clumps hold on the scoop, so the tray lasts longer. Lavender takes the edge off.

### Pets / carriers-and-travel / soft-carriers
- **branch gate** — A carrier the animal fits in, the airline will take, and you can carry with one hand.

**Trixie Capri 2 carrier, 55 x 37 x 34 cm, up to 8 kg**
- what: A hard-plastic carrier for a cat or a small dog, 55 cm long and 34 cm tall, rated for animals up to 8 kg, with a metal grid door at the front and a hatch in the top.
- does: The top hatch is the thing that makes this worth the money over a soft bag. A frightened cat can be lowered in from above rather than pushed through a door it can see through, which is the difference between a two-minute job and a chase round the room. The hard shell also means the carrier does not fold onto the animal when it is squeezed under a seat or into a car footwell, and the 8 kg rating covers a big adult cat or a small beagle.
- beat: Where it loses: 34 cm of height is taller than the under-seat space on most narrow-body flights, and 55 cm is exactly the length airlines allow for a cabin bag, so this is a car-and-train carrier that may not go in the cabin - check the specific airline's under-seat measurement before you plan on it. It is also 3.4 kg empty, which is weight you carry rather than weight the animal uses. For a cat that travels twice a year, the Savic below is smaller and lighter for less money.
- why: The top opens, so a frightened cat goes in from above, not through the door.

**Savic Trotter 1 carrier, 49 x 33 x 30 cm, up to 5 kg**
- what: A smaller hard carrier, 49 cm long and 30 cm tall, rated to 5 kg, in a two-tone shell with a metal grid door and a top handle.
- does: 30 cm of height is the number that matters here: it is low enough to go under more seats than the Trixie's 34 cm, and 49 cm of length sits inside the cabin-bag allowance rather than exactly at it. For a cat up to about 5 kg that is the whole case - a carrier that is small enough to be allowed in the cabin and rigid enough that the animal is not squashed when it is stowed.
- beat: Where it loses: 5 kg is a cat or a very small dog and nothing more, and the shell is thin enough that a determined animal can rattle it. There is no top opening, so a reluctant cat goes in through the front door, which is the harder of the two ways. It also has no ventilation on more than one side, so a long summer car journey will be warmer inside than the Trixie's shell.
- why: Low enough for an airline seat, light enough to carry one-handed.

### Tools and hardware / drills-and-drivers / cordless-drills
- **branch emptyHead** — No product clears the bar
- **branch empty** — The Bosch GSR 120-Li is the 12 V drill to start from, but the Flipkart kits price and rate differently. The one-battery kit with charger and case is Rs 4,290 and carries only 4.0 from 46 ratings; the kit with the GL 1220 charger is 4.1 from 338 at Rs 3,829; the two-battery 21-piece kit is 4.3 from 1,162 at Rs 6,602. The best-rated kit costs half as much again as the cheapest, and none of them has the volume of owners behind it that a recommendation needs. Nothing here has earned a place yet.

### Tools and hardware / drills-and-drivers / impact-drivers
- **branch emptyHead** — No product clears the bar
- **branch empty** — Searched as impact drivers, the listings that come back are cordless drill-drivers and corded impact drills: Bosch's GSB 500 RE kit is 4.4 from 93,781 ratings but it is a drill, and the 4 V cordless screwdrivers top out at 4.3 from 5,365. No true impact driver in the results has a rating worth pointing at.

### Tools and hardware / drills-and-drivers / hammer-drills
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet. The Bosch GBH 220 is 4.2 from 4,206 ratings at Rs 4,999 and the Hillgrove 26 mm is 4.1 from 6,656 at Rs 2,899. A 4.2 sits, so the branch stays empty.

### Tools and hardware / drills-and-drivers / rotary-hammers
- **branch emptyHead** — No product clears the bar
- **branch empty** — The volume seller is the Foster FHD 2-26DRE at 4.1 from 16,022 ratings at Rs 3,015; the Bosch GBH 220 and the INGCO 1500 W are both 4.2, from 4,206 and 1,998. None of them does better.

### Tools and hardware / hand-tools / screwdriver-sets
- **branch emptyHead** — No product clears the bar
- **branch empty** — The sets that sell in volume are precision bit kits at 4.1 from 16,639 ratings (Rs 350) and 4.2 from 814 for an 8-in-1; the 8-piece cabinet sets in the results carry a few hundred ratings each and sit at 4.0 or below.

### Tools and hardware / hand-tools / spanners
- **branch emptyHead** — No product clears the bar
- **branch empty** — A spanner set has come off this shelf, and it was the Taparia CSS12 that used to be here: 4.4 from 2,911 owners at Rs 845, drop-forged chrome vanadium, the right sizes for Indian fittings. None of that is in question. What is in question is whether it earns a card. A set that does not age is not the same as a set that makes a day better, and when you need one you need it that afternoon from the hardware shop on the corner, not delivered from a marketplace. The trade price is the only thing worth knowing and it is worth knowing here: Toolbuy sells the same CSS12 set at Rs 544 including tax against an MRP of Rs 678, which is a third less than the marketplace price. Buy it there if you need it. Nothing here has earned a place.

### Tools and hardware / hand-tools / pliers
- **alternative 70-482 Lineman Plier, 200 mm** — Rs 181 more than the Taparia and the better-finished tool: full-body hardened, black phosphate finish and a limited lifetime warranty. Worth the difference if the plier is used daily; the Taparia is the one to buy for a drawer.

**Taparia 1621-8 Lineman Plier, 200 mm**
- what: An eight-inch lineman plier from Taparia, the Indian hand-tool maker most electricians here grew up on: forged body, induction-hardened jaws and cutter, red PVC-dipped handles.
- does: It does the three things a plier is bought for - grip a screw head, twist and bend wire, cut copper - and it does them with a joint that stays tight because the body is forged rather than pressed. The owner base is the argument: 95,865 ratings, more than any other hand tool in this shelf, and an average of 4.3 that has not moved. That is not a rating curve a bad plier survives. It is still the cheap one of the pair at Rs 378 against the Stanley's Rs 453, though it is no longer the bargain it was - the price has risen 39 per cent since this card was first written, and at Rs 378 the gap to the Stanley is Rs 75 rather than Rs 181.
- beat: Where it loses: the handles are dipped PVC, not cushioned, so a long pull on thick cable digs into the palm. The cutter is for copper and aluminium, not hardened screws or piano wire. Taparia's plating is the known weak point across its range: owners report surface rust on tools kept in a bag in a humid room, so wipe it down and keep it dry. There is no lifetime warranty on it either. And at Rs 378 the price case is thinner than it was: the Stanley is Rs 75 more with the better finish and a limited lifetime warranty, so at that gap the Stanley is the better buy for anyone who uses a plier weekly. It suits household wiring and a toolbox that gets used a few times a month, and anyone who wants the standard Indian plier rather than a premium one.
- why: Grips a screw head, twists wire and cuts copper, with a joint that stays tight.

### Tools and hardware / hand-tools / claw-hammers
- **branch emptyHead** — No product clears the bar
- **branch empty** — The claw hammers that sell in volume are 4.2 from 3,127 ratings and 4.2 from 2,863, with a 300 gm mallet at 4.1 from 1,979. None of them is a hammer you would hand someone and expect to hear nothing more about it. Nothing here has earned a place yet.

### Tools and hardware / hand-tools / club-hammers
- **branch emptyHead** — No product clears the bar
- **branch empty** — Club and sledge hammers are thin on the ground here. The best reviewed is a 2 lb sledge with a fibre glass handle at 4.4 from 150 ratings, and a mason's hammer at 4.3 from 251. That is too few owners to judge a tool that takes a beating every time it is used. Nothing here has earned a place yet.

### Tools and hardware / ladders-and-steps / step-ladders

**Plantex Apex 6-Step Foldable Steel Ladder**
- what: A six-step folding steel step ladder, 190 cm tall open with a 135 cm platform height and a padded arch handrail, sold by Plantex direct at Rs 3,699.
- does: The number that matters is 135 cm: it puts your feet above the top shelf of a standard Indian kitchen cupboard and above a ceiling fan blade without your standing on the top tread, which is the thing that actually hurts people on a cheaper ladder. The treads are 30 x 20 cm - wide enough for a whole foot rather than a toe - the spacing is 20.5 cm, and Plantex publishes a 150 kg load and a five-year warranty, which at this price most ladder listings do not publish at all. It folds to 6 cm, so it goes behind a door, and the maker sells it Rs 290 under the Flipkart price.
- beat: Where it loses: it is a step ladder, not a platform ladder. You stand on a 20 cm tread, so a job that keeps you up there - painting a ceiling, cleaning a fan - has you shifting your weight from step to step instead of standing on a tray, and for that work a platform ladder is the right tool. Folded it is 207 cm tall and open it needs 116 cm of clear floor, so it lives in a corner and it does not go in a cupboard; the handrail arch is fixed, so it will not slide under a bed or into a loft hatch. The steel is powder-coated rather than stainless, and the coat chips at the joints if it lives outdoors or in a damp store. Cost to own is nothing: no consumable, no service, and the five-year warranty covers the frame. It suits a household with 2.7 m ceilings and high cupboards; a flat with a loft or a site that needs a platform wants something else.
- why: Puts your feet above the top kitchen shelf, and folds flat behind a door.

### Tools and hardware / ladders-and-steps / extension-ladders
- **branch emptyHead** — No product clears the bar
- **branch empty** — The telescopic ladders that sell in volume are 4.2 from 2,967 ratings (Smarty, 13 ft, Rs 7,953) and the better-rated Aardwolf is 4.3 from 617, on a thin count.

### Tools and hardware / ladders-and-steps / platform-ladders
- **branch emptyHead** — No product clears the bar
- **branch empty** — Nothing here has earned a place yet as a platform ladder. The listings that hold up in this search are household folding step ladders - ProHome at 4.3 from 54,870 and Plantex at 4.4 from 12,536 - and they are answered in step ladders. A ladder with a standing platform and a guard rail does not come back with a rating and a count to point at. The maker was read as well: Plantex's own store sells the Secura 4, 5, 6, 7 and 8 step folding ladders with hand rails, which are step ladders again, and no model with a standing platform and a guard rail appeared in its listings. So this is not a marketplace gap - at these prices the Indian market sells step ladders and calls the hand rail the safety feature, and a true platform ladder starts where this branch's price range ends.

### Tools and hardware / fasteners-and-fittings / fittings
- **branch emptyHead** — Not built yet
- **branch empty** — Nothing here is a decision worth researching. Buy a branded box from a hardware shop: the steel and the thread are what fail, and an unbranded bulk pack off a marketplace is where the soft screws come from. Match the screw to the material and the load - a wood screw for timber, a bugle-head drywall screw for plasterboard over a stud, a masonry anchor for brick or concrete - and pick the length so it reaches the stud rather than sitting in the plaster. Hinges and drawer channels follow the same rule: a named brand, a weight rating that covers the door or the drawer, and soft-close only if you will keep adjusting it. The money saved on a cheap box gets spent on stripped heads and a screw extractor.

### Tools and hardware / measuring-tools / laser-measures

**Bosch GLM 400 Laser Distance Meter, 40 m**
- what: A handheld laser measure that shoots a red dot at a wall and reads the distance back on a colour screen, good to 40 metres, with a 1/4-inch thread underneath so it can sit on a tripod.
- does: It replaces the part of a tape measure that is worst: the long measurement taken alone. Stand at one wall, put the unit against the other, press once, and the number is on the screen, with no second person, no blade folding at four metres and no writing down a number you will forget by the time you reach the other side. It adds and subtracts readings, works out area and volume, and measures height indirectly by shooting two points, which is how you get a ceiling height without a ladder. Fifteen readings stay in memory so you can walk the room and write them all down at the end. IP54 and a rubberised body mean it survives being set down on a dusty floor, and the colour screen stays readable in daylight where a grey LCD washes out.
- beat: Where it loses: it needs a clear line of sight, so it cannot measure round a corner, through a window, or in direct sun across a courtyard where the dot disappears. It is not a precision instrument for cabinet work: the dot is a few millimetres wide at ten metres, so anything being cut to fit still gets checked with a tape. The two AAAs are the only running cost, and there is nothing to service. At Rs 5,889 it costs more than twenty of the tapes in that branch. It suits anyone measuring rooms to quote work, buy furniture or plan a fit-out, and anyone who measures alone; for the drawer that needs a tape twice a year, the Rs 258 Freemans in Tape measures is the right tool.
- why: Measures a room on your own in one press, no tape to slip across the floor.

### Tools and hardware / measuring-tools / tape-measures
- **alternative STHT36067 measuring tape** — Rs 51 more than the Freemans and 4.4 from 499 owners - a heavier case and a stronger lock, so at this gap it is the better tape if it is used weekly. It stays an alternative only because 499 owners is not enough to put a card behind.

**Freemans GR519 GRIPP Measuring Tape, 5 m**
- what: A 5 metre pocket tape with a 19 mm steel blade in a rubber-jacketed ABS case, a front thumb lock and a belt clip.
- does: The blade is the part you live with, and the coating on this one keeps the markings readable after a year in a drawer where cheap tapes have gone grey. The front lock sits under the thumb, so you lock the blade at a measurement with the same hand that holds the case instead of turning it over. The rubber jacket is doing real work: a bare plastic case that gets dropped cracks at the mouth, the blade starts catching on the split, and the tape is finished. The case for it at this price is the guarantee and the owner base rather than the number on the tag: Freemans replaces a tape found defective in material or workmanship free of charge, for life, and 12,311 owners have rated this one 4.3.
- beat: Where it loses: five metres of 19 mm blade does not stand out far on its own, so measuring a room by yourself means walking the tape back rather than stretching it across. There is no magnetic hook, so nothing holds the end on a steel stud. The belt clip is thin spring steel and bends out after a few months in a jeans pocket, and nothing here is serviceable - when the blade kinks, the tape is replaced. At Rs 258 it is also no longer the cheap tape, and the price argument that used to carry this card is gone: Stanley's is Rs 309, Rs 51 more, with a heavier case and a stronger lock, so at that gap the Stanley is the better buy if the tape comes out of the drawer every week. It still suits a household that measures a shelf, a wall or a piece of furniture a few times a year, and the second tape that stays in the car.
- why: The coating keeps the markings readable after a year in a drawer.

### Tools and hardware / measuring-tools / spirit-levels
- **branch emptyHead** — No product clears the bar
- **branch empty** — Read on 30 Dec 2026. The levels that sell in volume are 4.0 from 2,123 ratings for a 12-inch magnetic level at Rs 189, and Taparia's SL 1012 is 4.1 from 436. The gate asks for the vials' accuracy in millimetres per metre, the body material and the length printed. Taparia is the one brand in the branch with a maker page, and its listing does not print an accuracy figure. What would open this is a level that states its accuracy per metre - Stabila and Stanley print it - sold here with a price.

### Tools and hardware / safety-gear / riding-helmets
- **branch gate** — The certification printed on the shell: ISI is the floor, ECE 22.06 above it, an independent test decides.
- **branch fieldNote** — Swept on 29 Dec 2026: SMK's and LS2's own Indian sites, the marketplaces, the specialist riding-gear retailers (Open Road, Route of Dreams, Throttlerz, Wroom), and SHARP's published results for every model that has one. The independent test is what separated this field: the two helmets that print the most standards, Axor's Apex and the LS2 FF320, score 1 star and 3 stars there, and the MT Thunder 4 SV has no SHARP listing at all.
- **rejected: Studds Raider Street, Rs 1,099** — removed on Harsh's instruction. It prints IS 4151 and a BIS licence and nothing above it, so it cannot answer this branch's fact
- **rejected: Axor Apex, Rs 5,498** — prints ECE 22.06, DOT and ISI with an ABS shell, but SHARP rates it 1 star out of 5 in its own impact tests
- **rejected: LS2 FF320 Stream II, Rs 7,800** — prints ECE 22.06 and ISI with a KPA shell and is the lightest here at about 1,450 g, but SHARP rates the FF320 Stream 3 stars and the Pinlock sheet is not supplied
- **rejected: MT Thunder 4 SV, Rs 13,999** — prints ECE 22.06, DOT and ISI with its HIRP shell at about 1,700 g, but SHARP has no listing for it, so the one independent test in this field has not been run on it

**SMK Typhoon full-face helmet, ECE 22.06 and ISI**
- why: Four stars from SHARP and a fog-free Pinlock in the box, with a washable liner.

### Tools and hardware / safety-gear / site-helmets
- **branch gate** — Certified for a site, IS 2925 and EN 397, and not legal on a motorcycle.
- **branch emptyHead** — Nothing cleared the bar
- **branch empty** — Karam PN 581(T) safety helmet shows 3.7 from 784 ratings on the listing that carries it - under the 4.0 floor with real volume. Pulled the same day the floor was set, rather than waiting for its category's turn, because the shelf is live. What would open the branch: a replacement that clears 4.0 on real volume and has a maker's own document behind it, read when this category comes up in the re-read.

### Tools and hardware / safety-gear / safety-gear-gloves
- **branch gate** — The printed code tells you what it resists; EN 388 is the standard to read.

**Ansell HyFlex 11-840 work glove, EN 388 4131**
- what: A palm-coated work glove with a printed EN 388 code rather than a hardware-shop PU glove with none.
- does: Keeps a grip when the work is wet or oily, and takes abrasion better than anything else at the price.
- beat: This branch is the one where the number and the product are the same thing: an EN 388 code is a measured result of what the glove did to an abrasive, a blade, a tear and a point, so a glove that prints 4131 has been tested rather than described. What it wins on is the printed code and what the code says. EN 388 4131 reads abrasion 4 of 4, cut 1 of 5, tear 3 of 5, puncture 1 of 4: it is a glove for handling, carrying and wet work, and it is the best of that kind here. What it is not: a cut-resistant glove. Cut 1 is the lowest grade, so glass, sheet metal and blades want a D or F rated pair, which is a different glove and a different branch. What it costs against the alternative it replaced: the Karam Frontier FT406 at Rs 34 is a PU palm glove with no EN 388 code printed on its listing, so there was nothing to compare - a cheaper glove that proves nothing is not the best glove. Spares and sizes: sold per pair in sizes, and the liner is washable; the coating is what wears first, so buy two pairs if the work is daily.
- why: Keeps its grip when wet and shrugs off abrasion: EN 388 4131 is the proof.

### Tools and hardware / safety-gear / goggles
- **branch gate** — Sealed against a splash, with the lens marking that says which protection you have.

**Karam Frontier FT161 Chemical Splash Goggles**
- what: A chemical splash goggle from Karam certified to EN 166:2001, with an optical grade polycarbonate lens, an adjustable elastic headband and a lens scale of 3-1.2, at Rs 739 direct from the maker.
- does: EN 166 is the standard that governs protective eyewear, and the maker names it on its own page, which is what decides this branch rather than the marketplace's 3.7 from 784 on an unbranded goggle. The marking on the lens is 3-1.2, printed as the standard prints it: the 3 is the impact grade and the 1.2 is the optical class, so this is a lens meant to stop a splash and still let you see straight through it, not a tinted fashion lens. The frame is a sealed goggle rather than a spectacle, which is what you want for a chemical splash because it closes the gap at the side, and the elastic headband adjusts to fit over a head rather than pinching at the temples.
- beat: Where it loses: nobody has reviewed it, so there is no record of how it fogs or how the strap holds after a season, and on goggles fogging is the thing that decides whether you wear them. The maker's page does not claim an anti-fog coating, so assume it will fog in a hot room and keep a cloth in your pocket. It is also a goggle and not a face shield: a splash that comes from above or from the side of the neck is outside what it covers, and for handling a full carboy a face shield is the right kit. The lens is clear, so it is not for grinding or welding. Cost to own is a replacement when the lens scratches. It suits a lab, a workshop or a home chemistry set where the alternative is nothing at all.
- why: Sealed against a chemical splash, with an optical-grade lens that does not distort.

### Tools and hardware / safety-gear / dust-masks
- **branch gate** — The standard and the filter class printed, with the valve, the size and the spare part number.
- **branch emptyHead** — No product clears the bar
- **branch empty** — Reusable half-mask respirators are the only dust masks here with real owners behind them: 4.2 from 1,390 ratings for a general sanding and spraying mask, and 4.3 from 967 for one sold with A1P2 filters. Both are unbranded imports, and the cartridges are the part you keep buying, so the cost of owning one depends on a filter supply that may not exist in a year. Not good enough to recommend yet. What a card in this branch turns on is the standard rather than the count: a half mask that prints its certification and the filter class is a respirator, and one that prints neither is a dust cloth with straps, however many owners it has.

### Tools and hardware / safety-gear / surgical-masks
- **branch emptyHead** — No product clears the bar
- **branch empty** — Disposable 3-ply masks sell in enormous numbers, 4.2 from 29,840 ratings and 4.1 from 76,229, but these are commodity boxes where the listing changes hands and the mask inside is not the one that was reviewed. Nothing here has earned a place yet.

### Tools and hardware / adhesives / wood-adhesive
- **branch gate** — A glue whose coverage and press time are printed, so you know how far a pack goes.
- **branch desc** — For furniture, laminate and anything with two porous faces that can be clamped.

**Fevicol SH woodworking adhesive, 500 g**
- what: The white wood glue every carpenter in the country uses, in a 500 g jar: a synthetic resin emulsion that grabs while it is wet and holds once it has dried under pressure.
- does: This is the one adhesive in the aisle whose maker prints how far a jar goes: 45 to 50 square feet per kilo at 150 grams per square metre, which makes a 500 g jar worth roughly 22 to 25 square feet of glued joint - a chair, a shelf, a repaired drawer. It is also the one that tells you what to do with it: thin coat on both faces for hardwood, press for 24 hours, and you can take the clamps off after two or three.
- beat: It is a wood glue, not a general one: it needs porous faces and pressure, so it will not fix a broken mug, a metal bracket or anything that cannot be clamped overnight. The 24-hour press is the part people skip and then blame the glue for. A 500 g jar is Rs 180 and lasts a household years if the lid is kept on; the same maker's epoxy is the one to reach for when the joint has to hold without clamps.
- why: The maker prints how far a jar goes, and the joint holds longer than the wood around it.

### Tools and hardware / adhesives / epoxy
- **branch gate** — An epoxy whose maker prints a bond strength, in a pack small enough to use before it goes off.
- **branch desc** — For joints that cannot be clamped and materials a wood glue will not hold.

**Araldite Standard epoxy adhesive, 36 g twin tube**
- what: The two-tube epoxy: resin and hardener mixed one to one, for a joint that has to hold without clamps and on materials a wood glue cannot touch.
- does: This is the adhesive for the jobs the rest of the shelf cannot do - a metal bracket, a broken ceramic, glass, a stone chip - and it is the only one in the aisle whose maker prints a bond strength: 120 kg per square centimetre, with the metal and glass figures alongside it. Mixed one to one and left alone, it sets hard and can be sanded and drilled afterwards.
- beat: It is a 4.0 on Flipkart from 744 ratings, which is under the door this shelf sets, and the card does not pretend otherwise: the reason it is here is that the maker prints the number that decides an epoxy and no other epoxy in the aisle has a real sample behind it. The 36 g pack is small - a few repairs, not a project - and the mix has to be right or it stays tacky. For wood, the Fevicol above is cheaper and easier.
- why: For metal, ceramic, glass, a stone chip: mix two parts, clamp, and it holds.

### Traditional and wellness / dosa-batter / fresh-batter
- **branch gate** — A batter that names the dal and the grind and prints how many days it keeps in the fridge.
- **branch emptyHead** — Nothing cleared the bar
- **branch empty** — Surveyed on 30 Dec 2026 and left empty. The card that stood here was Rishta Fresh & Tasty at Rs 74.1 for 1 kg on BigBasket: stone ground, no preservatives, eleven days from packing, five clean ingredients - and 3.8 from 3,916 ratings with 279 reviews on the same page, which is under the floor this shelf now holds a card to. iD's 1 kg pouches read better on volume (4.5 from 17,000 on Zepto) but their ingredient list puts water at 55% and rice at 33%, then fills the rest with flattened rice and puffed rice, and their protein line is added protein rather than a better dosa. A fresh batter ground the same day at a neighbourhood shop beats every sealed pouch on the facts that matter - it has no keeping time to design around - and no shop publishes a price a reader can check. What would open this branch: a packaged batter clearing 4.0 on real volume that still prints stone-ground, no preservative and a keeping time in days, or a named local grinder with a printed price.

### Traditional and wellness / hing / compounded-hing
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Compounded hing is where the market hides: the pack usually says asafoetida and prints a percentage of resin nowhere, so a buyer cannot tell a 10 per cent compound from a 50 per cent one. What would card this is a maker who prints the resin percentage and the flour it is cut with, at a price that makes the two comparable - which in India means a branded spice house with a lab-backed label rather than a loose packet.

### Traditional and wellness / hing / pure-hing
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Pure hing is sold by grade and origin, and the listings print neither - the difference between a Kandhari and a Hing Lal is the whole price. What would card this is a pure resin sold here with its origin and grade printed on the pack, which in practice means an importer selling under its own label rather than a marketplace sachet.

### Traditional and wellness / jaggery / block-jaggery
- **branch emptyHead** — Not read yet
- **branch empty** — Not read yet. What would card this is a maker who prints the cane, the clarifier and the boiling, which is the difference between jaggery and a sweetened block.

### Traditional and wellness / millets-and-flours / millet-flour
- **branch emptyHead** — Not read yet
- **branch empty** — Not read yet. Most of this aisle is sourcing and packing; what would card it is a miller who prints the grain's origin, the milling date and the extraction.

### Traditional and wellness / millets-and-flours / atta
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Atta is sold on the word 'chakki' and nothing else: the wheat variety, the extraction rate and the milling date are the three facts that decide how it behaves in a dough, and no listing read so far prints them. What would card this is a miller who prints the variety, the extraction rate and the milling date on the pack - a stone-mill brand with a date code rather than a national flour pack.

### Traditional and wellness / copper-and-brass-ware / copper-bottle
- **branch gate** — A bottle whose inside is bare copper and whose metal figure arrives with a lab report, not a seller's claim.
- **branch desc** — Judged on two things a reader can compare without a metallurgy degree: whether the water touches bare copper or a lacquer coat, and whether the maker prints a metal figure with a test behind it rather than a reseller printing 99.7% in a product title. Weight per capacity is the third - grams per 100 ml - because for the same volume a lighter vessel is a thinner wall, and the spread in this market is wide. Most of what sells online is lacquered inside, which makes it a copper-coloured bottle rather than a copper one. A food-contact claim with an FSSAI number would be better evidence than any percentage; nobody in this set prints one.

**Copper Master Pure Copper Water Bottle, hammered cylindrical, 1 litre**
- what: A one-litre hand-hammered copper bottle, bare copper inside, with the metal figure backed by a NABL lab report the maker links on the page.
- does: It is the bottle for the copper-water habit done properly: fill it at night, drink it in the morning, keep it to plain room-temperature water, and rinse the inside with lemon and salt when it darkens. The lacquer keeps the outside from tarnishing in the hand while the inside stays bare, which is the whole point of buying copper.
- beat: Against Isha Life's hammered bottle, the other real one in this set: Rs 1,290 for 950 ml at 325 g, which is 34 g per 100 ml against this one's 27 - a thicker wall for less water - and Isha prints no purity figure and links no test. Against the rest of the market, which is unbranded handicraft on Amazon and Flipkart, the difference is the two facts that decide a copper bottle: the inside is bare rather than lacquer-coated, and the metal figure has a lab report with a ULR number behind it rather than a reseller's product title. The honest limit: no FSSAI licence number is printed anywhere on the page, and the NABL report is a composition and heavy-metal screen, not a food-contact migration test - the maker says so itself rather than letting a reader assume more.
- why: Bare copper inside, and a metal figure backed by a lab report with a number on it.

### Traditional and wellness / copper-and-brass-ware / brass-utensils
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Brass is an alloy, and the listings sell it as a colour: the zinc content is what decides whether a vessel is food-grade brass or a decorative mix, and nobody prints it. What would card this is a maker who prints the alloy, the weight and how the vessel was formed - spun, cast or hand-raised - which is what separates a usable kadai from a showpiece.

### Traditional and wellness / camphor / camphor-tablets
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Camphor tablets are mostly filler: the pack prints a weight and not the camphor content against it, so two packs at the same price can differ several times over in what actually burns. What would card this is a maker who prints the camphor content against the filler and a burn time, which in India means a pooja brand with a proper label.

### Traditional and wellness / cotton-clothing / handloom-cotton
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Handloom is sold as a story and not a specification: the cotton count, the weave and where it was woven are the three facts that decide whether a shirt survives a summer, and the listings print none of them. What would card this is a maker or a co-operative that prints the count, the weave and the weaving centre, which is how handloom sarees are already sold.

### Traditional and wellness / protein-powders / whey
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet, and this is the branch where the bar matters most. Protein powder is the category with the widest gap between the label and the tub: the number that matters is protein per scoop measured by a lab, plus a heavy-metal screen, and almost nothing sold here publishes either. What would card this is an accredited lab result on protein content per scoop and heavy-metal screening for a brand sold in India - a certificate of analysis, not a nutrition table.

### Traditional and wellness / makhana-and-roasted-snacks / makhana
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Makhana is graded by count per kilo - the smaller the count the bigger the pop - and the packs sell by weight without the grade, so a 100 g pack can be two very different products. What would card this is a packer who prints the grade and the roast at a price that makes the grade comparable, which in India means a Bihar-sourced brand rather than a mixed marketplace listing.

### Traditional and wellness / kombucha-and-fermented-drinks / kombucha
- **branch emptyHead** — Not read yet
- **branch empty** — Nothing has been read for this branch yet. Kombucha is a live drink and the listings treat it as a soft drink: the sugar at bottling and whether the bottle is unpasteurised and cold-chain are the two facts that decide whether it is kombucha or flavoured tea, and no pack read so far prints either. What would card this is a brewer that prints both, which means a small brewery selling through its own store with a batch date rather than a shelf-stable bottle in a supermarket.

### Travel and outdoor / luggage / hardshell
- **branch gate** — A shell that takes the belt without cracking, in the size that holds a week.

**American Tourister Circurity check-in hardshell suitcase, 68 cm, 4 wheels**
- what: A 68 cm hardshell check-in at Rs 5,390, for a week's clothes and the trip where the bag goes in the hold.
- does: Sixty-eight centimetres is the size that takes a week of clothes plus shoes, and it is the largest that most airlines still call medium, so it avoids the oversized-bag fee on a domestic flight. The polypropylene shell takes baggage-handler treatment better than the thin ABS that most Rs 2,000 check-in bags use, and the four wheels roll it loaded without the wobble that eight small wheels get on carpet.
- beat: Four wheels rather than eight means it will not spin in a tight aisle, and at 5,390 it costs twice the Kamiliant medium, which is rated 3.8 from 236 - so the money is buying the record as much as the shell. 989 ratings sits a hair under this shelf's thousand, stated rather than rounded up. Suits one or two hold trips a year where the bag has to survive the belt; anyone flying monthly should look at a soft bag with a lifetime warranty instead.
- why: A week of clothes in a size airlines still call a check-in, on wheels that roll straight.

### Travel and outdoor / luggage / soft
- **branch gate** — A soft bag that keeps its shape when full, with a zip and a handle that survive a baggage belt.
- **branch emptyHead** — No soft bag has both a buyer base and a printed denier
- **branch empty** — No soft bag here has both a buyer base and a printed denier. VIP's Tuscany II is the one on sale with a record, and VIP prints no denier, no zip specification and no wheel specification for it. That is the finding for this branch rather than a gap to keep searching: if none of the Indian soft-luggage brands print their fabric, the branch says so and stays empty.

### Travel and outdoor / luggage / cabin
- **branch gate** — Fits the IndiGo cabin allowance with the wheels counted in, at a weight a 7 kg limit can live with.
- **branch desc** — The cabin allowance is the fact this branch turns on, and it is tighter than most bags sold as cabin luggage. IndiGo takes one piece up to 55 by 35 by 25 cm, sum 115 cm, and the measurement includes handles and wheels, so a bag has to be measured as it stands, not as its shell. The first card fits with 1.5 cm to spare; the Mokobara Transit lands on exactly 115 cm, which is a fit with no margin at all. The trap to know about: Mokobara best-known bag, sold simply as The Cabin, measures 57.8 cm and 41 litres, which is 2.8 cm over IndiGo maximum and 2.6 cm over the sum. A bag sold as cabin luggage can still be a bag that gets checked, and the litre figure will not tell you. The litre figure matters less than it looks anyway: at 47 litres a cabin bag holds more than the 7 kg allowance lets you carry, so the weight, not the volume, is what stops you filling it.

**uppercase Cargo hardshell cabin trolley, 47 litres, teal**
- what: A hardshell cabin trolley at Rs 2,280 that measures 25 by 36.5 by 52 cm and holds 47 litres, which is the size that goes in an IndiGo cabin without an argument at the gate.
- does: It fits, and that is the whole job. IndiGo allows 55 by 35 by 25 cm with a 115 cm sum including handles and wheels; this bag is 52 cm at its longest and sums to 113.5 cm, so it clears both with 1.5 cm of slack on the sum. The 47 litres is more than a 7 kg allowance can fill with clothes, so the bag will feel empty before it feels small. The warranty is the other half: wheels, handles, telescopic handle and lock are shipped to you as parts, which is how a bag gets fixed without a trip to a service centre.
- beat: Where it loses: no buyer rating is published on the maker page, so nothing here rests on other buyers. At Rs 2,280 it is the cheapest way into a fitting cabin bag, and the shell feels it: this is a moulded hardshell with a printed recycling licence rather than a premium polycarbonate, and the 2000-day warranty covers parts and repairs rather than the bag being replaced outright. The 47 litres is generous to the point of being beside the point under a 7 kg cap. Suits the traveller who flies IndiGo often and wants a bag that never gets gate-checked.
- why: Fits the cabin rules with the handles and wheels counted in, so it never goes in the hold.

**American Tourister Hemis hardshell cabin suitcase, 55 cm, 8 wheels, combination lock**
- what: A 55 cm hardshell cabin bag on eight wheels at Rs 2,799, the size that goes in the overhead bin on an Indian domestic flight.
- does: Fifty-five centimetres is the number that matters: it clears the cabin limits of IndiGo, Air India and Vistara, so it never goes to the belt and never gets lost. Eight wheels let it roll upright beside you in a queue and spin in a tight aisle, which four wheels cannot do. The shell takes the knocks of a cabin bag without cracking, the lock is built in rather than a padlock to lose, and three years of international warranty covers the handles and wheels, which are what fail first.
- beat: Hardshell means no give: it will not squeeze into a full overhead bin the way a soft bag does, and it scratches visibly. At Rs 2,799 it costs Rs 1,100 more than the Kamiliant below for the same cabin size, and the difference is the shell thickness and the warranty rather than the space. Suits a frequent flyer who only travels cabin and wants one bag that survives a year of it.
- why: Clears the cabin limits of IndiGo, Air India and Vistara, so it flies with you.

**Mokobara The Transit Cabin hardshell trolley, 40 litres**
- what: A polycarbonate cabin trolley at Rs 6,999 that prints 54 by 37.5 by 23.5 cm, 40 litres and 3.23 kg, and lands exactly on the IndiGo cabin allowance rather than under it.
- does: The numbers are all printed, which is rare in this branch: 54 cm long against IndiGo 55 cm limit, and a sum of 115 cm against a 115 cm limit. It fits, and it fits with nothing to spare, so a soft tape at the gate and a packed front pocket are the difference between the cabin and the hold. The shell is Makrolon polycarbonate rather than the moulded plastic on the cheaper card, which is what the extra Rs 4,700 buys, and the warranty ships parts to you.
- beat: Where it loses: it sits exactly on the IndiGo limit, so it is the bag most likely to be measured and the one with no slack if it is. The warranty is 3 years on the Transit series, while Mokobara gives 6 years on its main luggage line, so this is the shorter cover of the same brand. At Rs 6,999 it costs three times the uppercase card, which fits with 1.5 cm to spare; the money buys the polycarbonate shell and the part-shipping warranty, not more room. No rating is published, so nothing here rests on other buyers.
- why: Every cabin limit printed and measured, so you know it boards before you buy.

### Travel and outdoor / travel-adapters / universal
- **branch gate** — What it is rated to carry on the mains, and whether it earths: half a socket will not run a hair dryer.
- **branch fieldNote** — Swept on 29 Dec 2026: Ugreen's and Zebronics' Indian stores, Ambrane's store, Tanotis for the Swiss Skross, the marketplaces and the specialist travel-gear listings. Three candidates print the full mains rating this branch turns on - Zebronics' 150 and 650 and UGREEN's 55001 all carry 10 A / 2,500 W with a 10 A fuse. What separates them is the earth: only the UGREEN's plug is grounded, so only it passes an earth through to a three-pin appliance. Skross, the premium name here, is rated 5 A, which is half a socket.
- **rejected: Zebronics Travmate 650, Rs 2,499** — prints the same 10 A / 2,500 W AC output and the same 65 W USB-C as the UGREEN, but its plug is not grounded, so a three-pin appliance loses its earth
- **rejected: Skross Combo World to India, Rs 3,083** — earths properly and takes plugs from eight countries, but it is rated 5 A / 250 V, which is half an Indian socket: a hair dryer will trip it or blow its fuse
- **rejected: Ceptics universal adapters** — print no mains amperage on their Indian listings, so the one number this branch turns on cannot be read
- **rejected: Marketplace universal adapters (Tukzer and the like)** — print neither an amperage nor an earth, and several are two-pole only

**UGREEN 55001 universal travel adapter, 65W GaN, with AC outlet**
- why: Carries the full load an Indian socket gives, so a hair dryer runs off it, earthed.

### Travel and outdoor / rain-gear / umbrellas
- **branch gate** — Something that keeps the sun off in May and does not turn inside out in July.

**Popy Cherry 3-fold umbrella with silver coating, auto open**
- what: A compact three-fold umbrella with a silver-coated canopy at Rs 593, for a Delhi summer that is 45 degrees at four in the afternoon and raining by seven.
- does: The silver coating is the part that earns it: it reflects the sun instead of soaking it, so the inside of the umbrella is measurably cooler to stand under than a plain black one, and it does not fade the canopy in one season. Three folds means it goes in a bag, the steel ribs hold shape in wind that turns cheap umbrellas inside out, and it opens with one hand.
- beat: It is not a storm umbrella - a three-fold canopy is small, so shoulders get wet in heavy rain, and the silver coating scuffs off the folds after a year or two of daily use. 481 ratings is a thin record next to a mass-market umbrella, because this category is still bought in shops. Suits a commute bag; anyone walking a distance in monsoon rain wants a large two-fold instead.
- why: The silver coating reflects the sun, so the inside stays cooler on a Delhi May afternoon.

### Travel and outdoor / rain-gear / raincoats
- **branch gate** — A jacket that keeps a commute dry and states the waterproofing it claims.

**Decathlon MH500 men's hiking waterproof jacket**
- what: A three-layer waterproof shell at Rs 7,999, and the only raincoat on this shelf that prints the hydrostatic head it claims.
- does: Twenty thousand millimetres is the number that matters in a Delhi monsoon: a jacket needs about 5,000 mm to keep a commute dry and anything under 1,500 mm wets through in ten minutes of real rain. The three-layer build bonds the membrane to both the outer fabric and a thin inner scrim, so there is no loose lining to soak up water and the jacket packs to the size of a paperback. The hood adjusts in height and has a semi-rigid peak that keeps rain off glasses, and the pockets close with zips rather than flaps.
- beat: It wins on being the only card here that answers the gate with a figure instead of the word waterproof, and 20,000 mm with 15,000 g breathability is a mountain shell's spec, not a commute coat's. Where it loses is price and cut: Rs 7,999 is three times the green Decathlon below it, and a fitted hiking cut with raglan sleeves sits under a backpack well but covers less of the thigh than a long commute coat. Cost to own is the jacket and nothing else - the membrane needs no re-proofing spray if it is washed in the right detergent. Suits someone who walks or cycles to work through the monsoon and wants a jacket that also does a hill trip.
- why: Twenty thousand millimetres of waterproofing: monsoon-proof, not shower-proof.

**Decathlon Raincoat, men's hiking lightweight waterproof jacket, green**
- what: A 5,000 mm coated rain shell at Rs 2,499, cut for a walk or a scooter ride rather than a mountain.
- does: Five thousand millimetres is the figure that keeps a commute dry - the rain that soaks a rider on a scooter in ten minutes does not get through it - and it is stated on the page rather than implied by the word waterproof. The coating is lighter and stiffer than a membrane, which is why the jacket costs a third of the one above, and the two pockets close with a rip tab over a zip so a phone stays dry.
- beat: It wins on price and on the sample: 4,182 reviews is the largest owner base of any raincoat here, and at Rs 2,499 it costs less than half the MH500. Where it loses is the build - a coating rather than a membrane, no breathability figure printed, so a fast walk in warm rain gets clammy, and 5,000 mm is a commute number, not a hill number. Cost to own: the jacket, and a re-proofing wash every season or two. Suits a daily two-wheeler or pedestrian commute in a city monsoon.
- why: Five thousand millimetres is enough for a scooter commute, and it folds under the seat.

### Travel and outdoor / rain-gear / shoe-covers
- **branch gate** — Covers that stay on through a puddle and grip on a wet floor, not plastic bags for one walk.
- **branch emptyHead** — Shoe covers are a disposable, and nothing here is more
- **branch empty** — Shoe covers are silicone or plastic overshoes that split at the seam within a few wears; the listings here have no counts and no brand. What would earn the place is a pair with a stated thickness and a real record, or the honest answer that a second pair of shoes at the office beats them.

### Travel and outdoor / car-care / cleaning
- **branch gate** — Something that lifts road film without dulling the clear coat, with the dilution stated.

**Wavex Wash and Wax car shampoo, 1 L**
- what: A pH-balanced wash shampoo with wax polymers in it, one litre, dosed at 20 ml a bucket.
- does: At 20 ml a bucket a litre is about fifty washes, so the cost per wash is nearer eleven rupees than the price on the bottle suggests, and the wax polymers leave a slick surface that water beads off until the next wash. Being pH balanced matters on a car because a harsh alkaline shampoo strips whatever wax or sealant is already on the paint, and then you are re-waxing every month instead of every third.
- beat: Against the wax it promises: the complaint that repeats across the seven written reviews on Flipkart is that it foams but leaves no wax finish - one owner writes that it generates foam but no wax-slick surface - and three of those seven reviews are one or two stars. Four of 81 ratings are one star and nine are at or below two. The dilution is the honest part of the card: 20 ml for a bucket, 100 ml for a foam wash, so a litre is roughly fifty bucket washes. What it is not: a wax. A reader who wants the beading wants the polish card next door.
- why: Twenty millilitres a bucket, so a litre does about fifty washes.

### Travel and outdoor / car-care / polish
- **branch gate** — A wax that beads water for weeks and does not leave the paint streaky.

**3M Cream Wax paste car polish, 220 g tin**
- what: A 220 g tin of 3M paste wax at Rs 580, for the afternoon you decide the car's paint has gone dull.
- does: Paste wax does what a spray does not: it fills the fine swirls, lays down a layer that beads water for weeks, and makes the next wash easier because dirt sits on the wax rather than the paint. One tin does six to eight full applications, so a year of waxing twice costs Rs 580 plus the cloths.
- beat: Against Formula 1 Carnauba, the obvious alternative at a fifth of the price: Rs 2.64 a gram against Rs 0.85. That is not the whole comparison - the cheaper one carries 1,399 ratings with 5.8 per cent one-stars against this one's 3.9 per cent on 565 - so a buyer is choosing between a lower complaint rate on a smaller sample and a lower price on a bigger one, not between good and bad. What is not established: no 3M maker page was read for this pass, so the card rests on the marketplace alone, and the negative review text was not reachable on the default sort, so this product's complaint theme is unestablished rather than absent.
- why: A cream wax that fills fine swirls and leaves a slick barrier against mud and tar.

### Travel and outdoor / car-care / accessories
- **branch gate** — An accessory that solves a problem the car actually has, not one the listing invented.

**Wavex Edgeless microfiber towel, 400 GSM, 40 x 40 cm**
- what: A 40 by 40 cm plush microfiber towel at 400 GSM with no sewn border, the weight and the edge that decide whether a towel dries a car or scratches it.
- does: It lifts water off paint in one pass and holds it, so you dry a panel with one stroke instead of rubbing the same spot, and the edgeless construction means there is no stitched hem to drag a line through the clear coat. At 400 GSM it is dense enough to buff polish off without pressure, which is where swirl marks come from.
- beat: It is the edgeless single towel, and that is the whole case: one 400 GSM towel that lifts water in a pass and cannot scratch because there is no hem. It is not the better-evidenced one in this branch - Greensify's five-pack at 4.0 from 155 ratings is the towel with a real sample, and a reader who wants the evidence should take that. The choice here is single versus pack, not good versus bad.
- why: Lifts water off paint in one pass, and the edgeless edge cannot scratch.

### Travel and outdoor / bags / everyday-tote
- **branch gate** — Leather grade named, measurements given, closure named, warranty where the maker gives one.

**Craft & Glory Alyssa tote, full-grain leather, 13-inch laptop**
- what: A full-grain leather tote that takes a 13-inch laptop and a working day, with the leather, the brass and the warranty all printed by the maker.
- does: It names the tannery's certification, the metal of its fittings and a two-year warranty that covers the stitching, which is where a cheap tote opens up first.
- beat: Outback Dublin states full-grain leather and solid metal but warrants for one year, and does not name the metal. Carmanyaa states vegetable-tanned full grain and solid brass but prints no warranty at all.
- why: Full-grain leather from a gold-rated tannery, solid brass, two-year warranty on stitching.

**Outback Dublin leather tote, zip top, 21 litres**
- what: A full-grain leather tote with a zip top, a measured 21 litres and a 780 g empty weight.
- does: It is the only bag found that prints litres, centimetres and weight together, so the size is a fact rather than a photograph.
- beat: Craft & Glory wins on the warranty: 24 months covering stitching and hardware against one year here, and it names its metal as solid brass where Outback says only solid metal.
- why: Full-grain Dublin leather with a zip across the top of 21 litres.

**Carmanyaa Mihira tote, vegetable-tanned full grain**
- what: A vegetable-tanned full-grain leather tote with solid brass, measured to the centimetre.
- does: It prints the leather grade, the brass and the full size, and leaves the hide unsealed so it darkens with use instead of peeling.
- beat: It has no warranty printed at all, which is the one thing both bags above it do state, so it cannot lead the branch however good the leather is.
- why: Vegetable-tanned full grain with solid brass, sized to the centimetre, no warranty printed.

### Travel and outdoor / bags / work-backpack
- **branch gate** — A pack that carries a laptop and a day, with the fabric, zips and warranty printed by the maker.
- **rejected: Mokobara Transit 20L, Rs 5,499** — prints 20 litres and a 15-inch laptop compartment but names its materials only as durable water-resistant, names no zipper maker and no warranty
- **rejected: Uppercase, backpack range** — the store's product feed returns luggage first and no technical backpack with a printed fabric weight or zipper maker could be read
- **rejected: Peak Design Everyday Backpack, 20 L and 30 L** — names its own UltraZips and MagLatch hardware but the page read prints no warranty term and no fabric weight, so two of the four facts are missing
- **rejected: Uppercase Ryder, Rs 1,599** — prints a 750-day warranty and GRS recycled content but no fabric weight, no zipper maker and no dimensions

**Eleven Theory Daily Dash 24L, 1680D Cordura, YKK zips**
- what: A 24-litre backpack in 1680D Cordura with YKK zips and a suspended laptop sleeve, carrying a lifetime warranty.
- does: It prints every fact that decides a technical bag: the fabric weight, the zipper maker, the litres measured rather than claimed, and a warranty that lasts.
- beat: Mokobara's Coupe prints its size and 28 litres but names its fabric only as premium nylon, names no zipper maker and prints no warranty term.
- why: 1680D Cordura, YKK zips, 24 litres measured, and a lifetime warranty.

**Bellroy Venture Ready Pack 26L, Baida nylon**
- what: A 26-litre commuter backpack in recycled Baida nylon with a measured capacity and a six-year warranty.
- does: It prints the capacity by the filling method, the full composition percentages, the external dimensions and the strap range, so both the fit and the fabric are facts.
- beat: It is behind the Cordura bag only because it does not name its zipper maker, and its warranty runs six years against a lifetime.
- why: 26 litres measured by filling, recycled Baida nylon, six-year warranty on the maker's spec.

**Quechua MH500 Light 22 L hiking backpack**
- what: A 22-litre hiking backpack with a ten-year warranty and a large buyer sample behind it.
- does: It is the only bag in this branch with a ten-year warranty, and the only one whose rating rests on a product-level sample of 921 reviews rather than a store average.
- beat: On the warranty it is the strongest of the four: ten years against Eleven Theory's lifetime registration and Bellroy's six, on a pack that costs a fifth of either. What it does not print is the fabric weight, the zip maker and the dimensions, which the other three do, so it cannot be compared on construction - only on the promise. Satisfaction, as a footnote rather than a reason: 4.8 from 921 ratings on the listing, a large sample for this category. The fabric and the zipper maker are not readable on the page, so it cannot lead a branch whose first question is what the bag is made of, however good its warranty is.
- why: A ten-year warranty on a 22 litre pack: a decade behind the seams, not a season.

### Travel and outdoor / bags / compact-carry
- **branch gate** — Leather grade named, measurements given, closure named, warranty where the maker gives one.
- **rejected: Coach Charter crossbody bag 19** — the lead of this branch until it sold out at the maker on 30 Dec 2026, Black its only colour; it was right on the facts and comes back on the sweep if stock returns
- **rejected: Mokobara sling range** — the store's product feed truncates before its slings and no printed size, weight or warranty could be read
- **rejected: Da Milano crossbody range** — the house prints measurements and a leather name but no hardware metal and no warranty, the same two gaps that put its shopper third on the handbag branch

**Coach Radio camera bag, natural grain leather**
- what: A camera-shaped crossbody in natural grain leather, with its size and weight printed.
- does: It carries the same printed measurements and weight as the bag above at a larger size, in natural grain rather than pebbled leather.
- beat: It loses on the two facts Coach does not print for any bag here: the hardware metal and a warranty. Hidesign's Marina below names solid brass and a lock-and-key closure but prints no size at all, which is the fact a buyer needs first.
- why: Natural grain leather that shows its own texture, in a shape that keeps phone and camera apart.

**Hidesign Marina crossbody, natural grain Soweto leather**
- what: A small crossbody in natural grain leather with solid brass and a lock-and-key closure.
- does: It names its metal as solid brass and lines the flap in leather, which is more than the two bags above say about their fittings.
- beat: It prints no size at all, so a reader cannot tell whether it fits what they carry, and it prints no warranty.
- why: Natural grain leather with solid brass and a lock: a small bag built like a case.

### Travel and outdoor / bags / handbag
- **branch gate** — Leather grade named, measurements given, closure named, warranty where the maker gives one.
- **rejected: Michael Kors Jet Set Travel Large Tote, Rs 14,000 on Tata CLiQ** — the maker's own page prints the composition as bonded leather blend, 55% bonded leather with 40% polyester, which is leather fibre glued to a backing and the bottom of the grade ladder
- **rejected: Charles & Keith Ivette Woven Shoulder Bag, Rs 10,999** — the product page prints no material, no measurement and no hardware anywhere in the text, so the bag cannot be judged on any of the four facts
- **rejected: Esbeda croco-stripe handbag** — prints a six-month warranty, the only mid-market house here that does, but no material and no measurements, so grade and fit cannot be judged
- **rejected: Kate Spade, India store** — katespade.in is unreachable from here, tunnel failure, so no maker record could be read at all

**Coach Brooklyn shoulder bag 39, natural grain leather**
- what: A large natural grain leather shoulder bag with a printed size and room for a 15-inch laptop.
- does: It prints its measurements, its handle drop and what fits inside, which is more than most handbag pages give.
- beat: Hidesign names its fittings as solid brass but prints no measurements and no warranty; Da Milano prints its size but not its metal. Coach answers three of the four facts and loses only on the metal.
- why: Takes a 15-inch laptop in natural grain leather, on a drop that sits under the arm.

**Hidesign Moon 04 leather tote, vegetable-tanned, 15-inch laptop**
- what: A vegetable-tanned leather tote with solid brass fittings and room for a 15-inch laptop.
- does: It names how the hide was tanned and what its fittings are made of, which is more than the rest of this branch prints.
- beat: It names the metal, which neither bag above it does, but it prints no measurements in centimetres and no warranty, so it answers two of the four facts.
- why: Vegetable-tanned leather, solid brass, room for a 15-inch laptop: ages rather than wears.

**Da Milano Saffiano leather shopper, 32.5 cm, zip top**
- what: A saffiano leather shopper with a zip top, two compartments and its measurements printed.
- does: It prints its full size and its pocket layout, which most handbags do not.
- beat: It prints its measurements but not its metal and not a warranty, so it answers two of the four facts, the same two as the Hidesign above it.
- why: Saffiano resists scuffs and rain, in a shopper wide enough for a laptop and zipped.

**Longchamp Le Pliage Xtra S handbag, cowhide leather**
- what: A small cowhide leather handbag with its measurements printed and a zip-and-snap closure.
- does: It prints its size in centimetres and what the lining is made of, and leaves the hide unnamed beyond cowhide.
- beat: It answers fewer of the four facts than any bag above it: no grade, no metal and no warranty, where Coach prints its size and fit and Hidesign prints its metal.
- why: Cowhide that softens with use, in a shape that folds flat but still zips shut.

### Travel and outdoor / packs / multi-day-trekking

**Deuter Futura Air Trek 50+10, spring-steel frame, 8-15 kg**
- what: A multi-day trekking pack that prints the load it carries and the back it fits.
- does: It answers the two questions a pack buyer cannot judge from a photograph - how much weight it is built for, and whether it will sit on your back - and then carries that load on a spring-steel frame with a harness that adjusts to your torso.
- beat: No pack was on this shelf before, and the litre count is what packs are sold on. This one is built for 8 to 15 kg, so anything heavier belongs in a different pack whatever the litres say, and the 42 to 62 cm back range says who it fits. It was out of stock at the brand's India store on 30 Dec 2026 at Rs 20,999, which is the stock position rather than a reason to leave the branch blank.
- why: Prints the load it carries, 8-15 kg, and the back it fits, 42-62 cm.

### Travel and outdoor / packs / daypack
- **branch gate** — A pack that prints its recommended load, its back-length range and its weight.

**Deuter AC Lite 24 daypack, 24 L**
- what: A 930-gram daypack that prints what it is built to carry and who it fits, rather than describing its pockets.
- does: It carries three to six kilos on a ventilated back for a day out, with the rain cover detachable and a sleeve for two litres of water. It is the pack for a long day rather than a laptop commute, and the printed back-length range is what makes the fit a measurement instead of a guess.
- beat: The comparison here is against the Wildcraft Daypack 30, the one a reader is most likely to see first: Wildcraft shows 4.2 from 70 buyers and prints no fabric, no denier and no weight at all. That is a crowd without a product. Deuter is the mirror image - a product without a crowd, because the Indian listing has no ratings yet - and of the two absences only this one can be carded, because the specification is the reason to buy a pack and it is all here. What it does not have: no warranty term is printed, and no buyer record exists in India, so a reader is buying on the maker's specification alone.
- why: Prints its load, 3-6 kg, and the back it fits, 44-54 cm, at 930 g.

### Travel and outdoor / packs / travel-pack
- **branch gate** — A travel pack that prints its volume, its loaded dimensions and its carry system, with a price in India.
- **branch emptyHead** — Read, but no Indian price
- **branch empty** — Read on 30 Dec 2026. Osprey's Farpoint 40 is the right object for this branch - 40 litres, 1.48 kg, a printed load range of 7-16 kg, bluepass-certified recycled 210D and 420D nylon - and it cannot be carded for one reason: no Indian retailer has it in stock at a buyable price. adventurepoint.in lists it at Rs 12,600 and addventureindia.com at Rs 17,900, both out of stock the same day, and Flipkart carries no Farpoint 40 at all. A price on an out-of-stock listing is not a price. What would open it is any Indian listing in stock, or Amazon.in readable for a score, which the browser refuses.


## Personal care, re-audit: the OC450 read at source (30 Dec 2026)

**The card that named a variant and printed another one's numbers.** It read "Oracura FamilyCare OC450 Pro, 450 ml, eight nozzle tips, Rs 4,499, 4.3 from 458 reviews" and linked Oracura's OC450 page, which prices both variants on one page and carries one review count across them. Every number was real and read off a rendered page; the model the numbers belonged to was not the model the card named.

**What the rendered pages say, read 30 Dec 2026:**

- Oracura's own page: Lite (2 tips) Rs 3,949, Pro (8 tips) Rs 4,499, one page, one shared count of 4.3 from 458 reviews. **Both colours are sold out** - the colour options read "Sold out" with a Notify Me button. A price on an out-of-stock page is not a price, so the maker's store cannot carry the card.
- Flipkart, Pro, black: 3.6 from 9 ratings, Rs 4,394, "1 left".
- Flipkart, Pro, white: 3.3 from 4 ratings, Rs 4,404.
- Flipkart, Lite, white: 4.1 from 32 ratings, Rs 3,660, MRP Rs 4,350, live. Box: "1N Water Flosser Main Unit, 2 Nozzle Tips". Specs printed: 450 ml capacity, 5 speed settings, 30 to 90 range.
- Amazon B01GBBUY2K could not be read: Amazon is unavailable in Instinct at the moment, so the Pro has no Amazon figure either way.
- Moglix lists the Pro (OC450PRO-W) but its page prices sat among sponsored tiles and no rating was printed.

**The call.** The Pro box is the better-equipped variant - the same machine with six more tips for Rs 550 - and it is the one a household would want. It cannot carry the card: sold out at the maker, and its only live listings are 9 ratings at 3.6 and 4 at 3.3, samples too small to weigh and below the 4.0 floor. The Lite is the same 450 ml unit, the same 2 modes, 5 pressures and 0.6 mm jet, and it has a live price and a real crowd. So the card is now the Lite, priced and rated on the one listing that carries both: Rs 3,660, 4.1 from 32, Flipkart, 30 Dec 2026. If the Pro comes back in stock with a crowd behind it, it is the variant to card and this note is the reason.

**The second card in the branch was pointing at a 404.** Oracura's OC200 page at /products/oracura-optimal-care-water-flosser-oc200 returns 404 - the maker moved it. The live page is /products/oracura-optimal-care-water-flosser-oc200w, which prints Lite (2 tips) Rs 2,299 and Pro (8 tips) Rs 2,999, with 4.2 from 1,538 reviews shared across the variants. The card is repointed and now names the two-tip box its price belongs to. No count is claimed: the page's count spans the variants, and Flipkart's 4.3 from 207 sits on the eight-tip Pro listing, not this one.

**Open, for the next pass.** 114 of the 308 cards carry no count on the face - 104 with no count at all and 10 with fewer than twenty - because the renderer suppresses a count under twenty and prints nothing when there is none. The no-crowd rule says the face states the absence and names the crowd-rated alternative. That is a face change across 114 cards and it needs its own decision before it is built.

## Personal care, re-audit: the two deodorant cards (30 Dec 2026)

**Nivea Men Fresh Active: the card was using the listing's words instead of the maker's.** It read "deodorant roll-on, alcohol-free" with a spec "Deodorant, not an antiperspirant" and "Alcohol 0%, printed on the bottle". The maker's own page for the same roll-on is titled "NIVEA MEN Fresh Active Anti-Perspirant", lists the full ingredients - Aqua, Aluminum Chlorohydrate, Isoceteth-20, Paraffinum Liquidum, Butylene Glycol, Glyceryl Isostearate, Perfume, Maris Limus Extract, Ostrea Shell Extract, Persea Gratissima Oil, Propylene Glycol, PEG-150 Distearate, Sodium Benzoate, Potassium Sorbate, Lactic Acid, Geraniol, Benzyl Alcohol - and says "Contains 0% ethyl alcohol" with 48 h anti-perspirant protection. So it is an anti-perspirant, not a deodorant only, and the alcohol it is free of is ethyl alcohol while benzyl alcohol sits in the list. The card now says both, and names the maker's 48 h against the listing's 72 h rather than picking one. Count re-read today: 4.3 from 68,136.

**Chemist at Play: the maker's tab exists, it is just not chemistatplay.com.** That domain is a parked placeholder - it answered "hello." after a browser check - which is why the composition had been read off a decoder. The brand's own store is innovist.com, which sells the same 5% AHA underarm roll-on and prints "No Aluminium & No Alcohol", 24 hour odour protection, 5% AHA, 4.7 from 11.9K reviews, at Rs 483 for 75 ml. The card's alcohol and aluminium claims now rest on the maker's own store, not a decoder, and the card prices the 40 ml Flipkart box it names. Count re-read today: 4.3 from 57,452.

**Standing note for the rest of this re-audit**: a brand's store may sit on a domain that is not the brand name. Chemist at Play's is innovist.com. Finding the maker's tab is part of the read, not a reason to fall back on a decoder.

## Personal care, open: the iO9 card contradicts itself (found 31 Dec 2026, not yet fixed)

Read while starting the dental pass. The card is "Oral-B iO9 electric toothbrush, Rs 10,898, Flipkart, 4.4 from 9 ratings". Four things are wrong with it and none of them is the price:

- **The replacement interval contradicts the proof.** The spec says "Every 3 months, the interval Oral-B states"; the proof says "Oral-B prints no replacement interval, so three months a head is dental advice rather than a maker figure". One of the two is false and I will not guess which until the maker's manual is read again.
- **The head count carries a number nobody can read.** "rated 9.6 from 197 ratings" appears in the proof; 9.6 is not on a five-star scale and no page is named for it.
- **The distinct spec is about the heads, not the brush.** It reads "iO Ultimate Clean, Rs 952 for a pack of two on Flipkart, about Rs 476 a head". The card face is supposed to carry one printed spec of the product itself.
- **The specs argue.** "About Rs 1,904 a year in heads - roughly two-fifths of the Sonicare's running cost" is a comparison, which belongs in this file, not on the card.

The card also sits on 9 ratings, which makes it the first no-crowd case in the dental pass: the branch must either name a crowd-rated alternative on the page or record here that none exists. This is the first item of the next run.

## Dental pass, first branch: the iO9 fixed, the 4300 left open (31 Dec 2026)

**iO9, fixed.** Four defects, all of them the card's own, none of them the price. The price stands: Rs 10,898 on the Flipkart listing against an MRP of Rs 16,499, 4.4 from 9 ratings, read 31 Dec 2026.

- **The replacement interval is now sourced.** Oral-B's own brush-head page prints the dentist recommendation to replace heads every three months, so the card's spec and its proof no longer contradict each other. The old proof said the maker printed no interval; that was wrong.
- **"Rated 9.6 from 197 ratings" is gone.** It named no page and 9.6 is not on a five-star scale. The heads price stays as a price (Rs 952 for two, about Rs 476 a head) and carries no rating.
- **The distinct spec is now the brush**: "7 modes with a pressure sensor", both printed on the listing. It used to be the replacement head.
- **The argument is off the card.** "Roughly two-fifths of the Sonicare's running cost" is a comparison, and it lives here instead.

The count is 9, so the renderer keeps it in the disclosure rather than the face. Oral-B's own store prints 4.3 from 834 reviews for the same brush; that is the maker's figure, it is named, and it does not govern.

**No crowd-rated alternative in this branch.** The other pick, the Sonicare ProtectiveClean 4300, has no count at all, and the only crowd-rated electric brush on the shelf is the Sonicare 2100 at 4.4 from 5,071 - on Amazon, which is unreadable to this account right now, so it could not be re-verified today. Recorded here as main asked: the branch names no crowd-rated alternative because there is none that can be read.

**4300, open.** Its distinct is also a replacement head ("C2 Optimal Plaque Defense HX9022/10, Rs 1,220 per head on 1mg"), which is the same defect the iO9 had, and its card carries no count while the 1mg page it links prints 4.1 from 25 ratings. Its price re-read today at Rs 5,144 against an MRP of Rs 5,249.11. The printed brush spec - strokes a minute, intensity modes, pressure sensor - is not in the 1mg page text and needs the Philips India page, which is the next read in this branch.

**4300, fixed the same way.** Its distinct is now the brush - "Built-in pressure sensor, 1 cleaning mode", both printed on Philips' own page for the HX6807/24 - and the "cost to own ... close to the price of the brush itself" line is off the card and into this file. The price re-read at Rs 5,144 against an MRP of Rs 5,249.11. Its card still carries no count and that is correct: the 1mg listing prints no rating for this model. The "4.1 (25)" on that page belongs to an Oral-B Vitality tile in the similar-products strip, not to the Sonicare - which is exactly the kind of borrowed figure this pass exists to catch.

**Still open in this branch**: the 4300's "every 3 months, the interval Philips states" has no printed page behind it yet, the same defect the iO9 had before today. Next read is Philips' brush-head page for the interval, or the spec comes off the card.

## Dental pass, the crowd question on the rest of the branch (31 Dec 2026)

Main's check: where a pick has no count, either the branch names a crowd-rated alternative on the page or this file records that none exists. Read on Flipkart today, 31 Dec 2026:

- **Curaprox CS 5460 toothbrush - fixed rather than noted.** The brush itself is on Flipkart at 4.3 from 150 ratings, Rs 563 against an MRP of Rs 625, so the card now carries a real marketplace aggregate instead of the maker's Indian store price with no count. The card was pricing Rs 625 from curaprox.in; it now prices and rates the one listing that carries both.
- **Mouthwash - alternative exists, not added.** The pick is Himalaya's Miswak at Rs 150 on the maker's store with no count. Flipkart's mouthwash aisle has Colgate Plax Peppermint 250 ml at 4.3 from 3,685 ratings for Rs 168, and Sensodyne Complete Protection+ at 4.1 from 449 for Rs 130. The Himalaya Miswak listing on Flipkart is the Saunf variant (4.1 from 150), not the Miswak, so it cannot be borrowed for this card. Adding the Plax as a second card is an addition and the shelf is frozen; when the freeze lifts, that is the card the branch should carry beside this one.
- **Interdental brushes - alternative exists, different product.** The pick is STIM's Angular ISO 2 at Rs 230 on the maker's store with no count. Flipkart carries STIM Interdental Flexible 2 at 4.2 from 134 for Rs 245 and Castus interdental brushes at 4.1 from 20. Flexible is a different line from Angular, so the figure is not this product's and the card keeps no count.
- **Curaprox Be You toothpaste and Oracura's fluoride-free paste** have no marketplace count I could read today; both are maker-store cards with a printed spec and neither claims a crowd.

## Hair pass: the two Minimalist shampoos now have a crowd (31 Dec 2026)

**Maleic Bond Repair, fixed.** It was priced at Rs 198 on the maker's store with no count and a distinct that read "5.0, printed on the maker's page" - a number with no noun. Flipkart carries the same shampoo at 4.3 from 4,519 ratings, Rs 209 against an MRP of Rs 220, read today, so the card now prices and rates that listing, and its distinct is "pH 5.0 to 6.0, printed on the maker's page" - which is what the maker's page actually prints, along with the actives (maleic acid, transglutaminase, amino acids) and the free-from list.

**Anti-Dandruff 3.5%, given its crowd.** The card prices 200 ml at Rs 374 on the maker's store and keeps that price, because per millilitre it beats Flipkart's 100 ml at Rs 251. The crowd comes from Flipkart, where this shampoo carries 4.1 from 4,471 ratings, and the card says the count is pooled across the sizes and belongs to Flipkart while the price belongs to the maker.

**4300 interval, closed by removal.** Philips' own product page for the HX6807/24 prints no head-replacement interval - the page text carries no "month" or "replace" statement at all - so the spec came off the card rather than staying as an unattributed three months. That closes the last open item in the dental branch.

**Still to fix in hair**, all the same defect class - a distinct that is not a printed spec of the product: Arata's two styling products ("Medium, up to 48 hours by the maker's claim" and "Strong, up to 72 hours"), Winston's dryer ("Yes, hinge folds the handle into the body"), Beardo's serum ("Parabens and sulphates, per the listing") and SoulTree's shampoo ("Parfum, listed after the herbal extracts"). Fragrance has one of the same: Bombay Perfumery's distinct is the perfumer's career, not a spec.

## Hair and fragrance: six distinct specs rewritten (31 Dec 2026)

Six cards carried a distinct that was not a printed spec of the product. Each is now the fact that actually separates the product from the other pick in its branch, taken from the spec list already on the card and its source:

- **SoulTree Licorice shampoo**: was "Parfum, listed after the herbal extracts", now "Glucoside and glutamate surfactants, no sulphate" - the surfactant system is the thing worth knowing in a Rs 1,400 shampoo, and it is the fact the card's own spec list already carried.
- **Beardo serum**: was "Parabens and sulphates, per the listing", which describes what is not in it and nothing about what is; now "Argan oil, paraben and sulphate free".
- **Arata styling cream**: was "Medium, up to 48 hours by the maker's claim", now "Luviquat Supreme polymers, niacinamide and panthenol".
- **Arata styling gel**: was "Strong, up to 72 hours by the maker's claim", now "Luviquat Supreme with flaxseed extract".
- **Winston dryer**: was "Yes, hinge folds the handle into the body", a sentence fragment; now "Folds at the hinge, 1400 W".
- **Bombay Perfumery Calicut**: was the perfumer's career (Chanel, Givaudan, Firmenich), which is a credential rather than a fact about the bottle; now "Eau de parfum, elemi and bergamot over vetiver and oakmoss".

The maker's hold-time claims stay in the specs where they belong, labelled as claims, and no longer stand in for the product's identity.

## Hair, the crowd question on the rest of the branch (31 Dec 2026)

- **Arata's two styling products - fixed rather than noted.** Both are on Flipkart with real counts: the Medium Hold cream at 4.1 from 1,332 ratings, Rs 449 against an MRP of Rs 499, and the Strong Hold gel at 4.2 from 831, Rs 404 against an MRP of Rs 449, both read today. The cards were pricing the maker's store at Rs 499 and Rs 449 with no count; both now price and rate the listing that carries both.
- **SoulTree's Licorice shampoo** has no marketplace count I could read today and no Flipkart listing surfaced for it; the card stays on the maker's store at Rs 1,400 with its printed surfactant system as the evidence.
- **Nizral 2% ketoconazole** is a pharmacy line: a Flipkart search returns no listing for it, and Apollo Pharmacy, which carries the price, prints no count. No crowd-rated alternative exists in this branch, and the card says nothing about one.
- **Fragrance**: the Amouage and Bombay Perfumery cards are maker-house bottles with no marketplace aggregate, and NEESH's discovery set carries 4.7 from 115 on the house's own store. No crowd-rated alternative exists for either branch, and the shelf is frozen against adding one.

## Skincare and body-and-bath: six more distinct specs rewritten (31 Dec 2026)

Same defect class as the hair cards - a distinct that was a size, a format, or a sentence fragment rather than a printed spec of the product. Each is now the fact that separates it from the other pick in its branch, taken from the spec list already on the card and its source:

- **Minimalist 2% Salicylic Acid serum**: was "Dropper serum", now "Salicylic acid 2%".
- **Plum 15% Vitamin C serum**: was "10 ml and 30 ml", now "15% vitamin C".
- **Minimalist 10% Niacinamide serum**: was "10 ml, 30 ml, 60 ml", now "10% niacinamide with zinc".
- **Minimalist Alpha Arbutin serum**: was "Dropper serum", now "Alpha arbutin 2%".
- **CeraVe PM moisturiser**: was "Fourth in the list", which named no list; now "Niacinamide fourth in the printed ingredient list".
- **i-feel intimate wash**: was "3.5, printed in the product's own name", a number with no noun; now "pH 3.5, printed on the pack".

The body-lotion branches were left alone, as the standing instruction says: they belong to the separate deep-research task until it reports.

## Face audit across the shelf: four more distincts that named nothing (31 Dec 2026)

A shelf-wide scan of every `distinct` for fragments, bare model numbers, sizes and format words turned up four that told a reader nothing, all fixed from the spec list already on the card and its source:

- **Dr Trust DT-025 thermometer**: was "DT-025 (604)", a model number the card's own name already carries; now "Flexible waterproof tip, digital".
- **Samsung MG23A3515AK grill microwave**: was "1100 W sheath", which is a grill element described in one word; now "800 W microwave with a 1100 W grill".
- **Volini Activ pain relief spray**: was "Topical spray", which is the format and nothing else; now "2 x 60 g, topical spray".
- **Chemist at Play 10% Vitamin C serum**: was "Stated 10% vitamin C in a 30 ml dropper bottle", the size repeated; now "10% vitamin C".

The rest of what the scan flagged is legitimate: dimensions, voltages, capacities and weights are printed specs, and a spec is allowed to be a number with units.

## The two flagged bedroom cards come down, with the reason read at source (31 Dec 2026)

Both were held on 30 Dec with a pull date of 1 Jan 2027: a card whose only marketplace count sits on a listing that does not print the card's model name cannot stay in limbo, and the two-day window was for confirming the SKU. Neither could be confirmed, so both are off the shelf.

**SleepyCat Natural Latex Mattress Topper (GOLS), Rs 10,624.** The check that failed is the SKU match. Flipkart's latex topper listing carries 2.8 from 6 ratings and does not name the GOLS certification the card rests on. SleepyCat's own page for the topper was read again today: its heading is "Natural Latex Mattress Topper", it does mention GOLS, and it sells the topper by size and thickness with **no model or variant name printed anywhere** - there is nothing on the maker's page to match against the Flipkart listing. Under the standing rule that is a pull, not a flag. The count that would have governed is also 2.8 from 6, below the 4.0 floor and too thin to weigh, so the card could not have carried it either way.

**The Sleep Company Smart Ortho Cervical Pillow, Rs 2,299.** Same check, same outcome. The maker's page prints "Smart Ortho Cervical Pillow" and uses SmartGrid as the name of its technology, so the two names are not the same thing; Flipkart's listing is titled by the technology and carries 3.7 from 64 ratings, and it does not print "Smart Ortho". A Flipkart search today for the maker's SmartGrid pillow did not surface the listing at all. The 3.7 from 64 is below the floor as well, so even a confirmed match would not have given the card a governing rating.

**What the branches look like now.** pillows/cervical-contour keeps Organic Sleep's natural latex contour pillow, sold direct from the maker with no count. mattress-toppers/mattress-toppers-latex is empty, which the shelf allows: the only other topper in that branch is SleepyCat's own latex topper, and nothing in the Indian market I have read prints a GOLS certification on a listing with a count behind it.

**For main:** these are removals under the 1 Jan deadline, not under the quality bar. The GOLS topper may well be a good product; nothing readable ties it to a crowd, and the rule does not allow a card to stand on an unmatched listing.

## Two branches are unfilled, and what they are waiting for (31 Dec 2026)

Main's instruction after the two pulls: an empty branch is a to-do, not a state the shelf allows to stand, and a placeholder in a branch is what the bar exists to prevent. Recording both branches as unfilled, with what is being looked for.

**mattress-toppers/mattress-toppers-latex - unfilled.** The requirement: a latex topper whose certification is printed, whose maker prints a model or variant name, and whose marketplace listing carries that name with a real count above the 4.0 floor. What was checked today and why each failed:

- **Coirfit Biolife 7-Zone Latex with Talalay Tech** - it is a 4-inch latex mattress, not a topper, and its Flipkart page prints 4.1 from 11 against the tile's 4.1 from 259, so the count is not readable as one figure. Out on both counts.
- **Aeronix 2-inch latex topper** - 3.1 from 34, below the floor.
- **DozeIQ and NITYAM latex toppers** - no count at all, and no certification printed.
- **Dreamzee** - the maker sells a GOTS-fabric latex topper direct, but on Flipkart the brand only has a baby crib mattress. Unmatchable at a marketplace count.
- **Organa** - sells a latex topper on its own store; no Flipkart presence surfaced.
- **SleepyCat** - see the maker fact below.

**pillows/cervical-contour - a placeholder, not a pick.** Organic Sleep's latex contour pillow is sold direct with no count and nothing to match. The branch needs a cervical pillow whose maker prints the model and whose listing carries it with a count above the floor. Seen on Flipkart today but not yet read for parts: MY ARMOR Cool Gel memory foam cervical pillow at 4.1 from 3,983, FOVERA cervical pillow at 4.0 from 1,086, HOMBOX Cervical Pillow Pro at 4.0 from 660. The Sleep Company's own SmartGrid listing sits at 3.7 from 64, below the floor.

**A fact about a maker, recorded as main asked:** SleepyCat prints no model or variant name anywhere on its product pages - its latex topper page is headed "Natural Latex Mattress Topper" and sells by size and thickness only. That makes every SleepyCat product unmatchable against a marketplace listing that is titled by anything other than the product family, which is why its topper could not be confirmed and why its Flipkart listings will keep failing the same test.

**Also fixed today:** the SleepyCat Original Ortho mattress card read 12,339 ratings; the listing reads 12,341 today, so the card now says 12,341. The Wakefit EcoLatex (4.3 from 8,175) and Elevate (4.4 from 5,709) cards were re-read and are correct.

## Candidate for the cervical-contour branch, for main's review (31 Dec 2026)

Main's framing correction taken: the branch is cervical contour pillows, not latex contour pillows, and it was narrowed to latex only because the last occupant happened to be latex. A memory-foam or gel pillow is not disqualified by not being latex; it is disqualified by not being the best option in the branch on what is inside it.

**The candidate: MY ARMOR Cool Gel Memory Foam Cervical Pillow, model MA222-CO, Rs 679 on Flipkart.** Read on the listing today, 31 Dec 2026:

- **Count: 4.1 from 3,983 ratings**, and the page and the tile agree on both figures, so there is no population question on this one.
- **Price: Rs 679 against an MRP of Rs 999.**
- **Parts it prints:** padding is memory foam with a cool-gel layer (the model name is "Cool Gel Memory Foam"), the cover is zippered and washable with the foam itself not washable, one pillow, universal size, neck and shoulder support. Model number MA222-CO, part number on the listing, so the listing is matchable to the maker.
- **What it does not print:** no foam density, no certification, no cover composition. "Premium Memory Foam" is the listing's word and is not a spec.

**The honest case for it**: it is the only cervical pillow in the aisle with a count of this size whose page and tile agree and whose parts are printed at all. The case against: a latex contour pillow is the better material - breathable, resilient, no off-gassing - and the branch's last occupant was latex. Nothing readable in the Indian market ties latex to a crowd, which is why the branch is empty.

**Also read and rejected today:** FOVERA's cervical pillow shows 4 from 1,086 on the tile while the page threw a 4.4 from 8 in the same read, which is exactly the count disagreement the new rule covers, so it carries neither until resolved. Kartona's memory foam pillow is 4.1 from 3,357 but its own spec table lists the type as "Foot Support", so the listing does not describe the product the branch is about.

## Cervical-contour: candidate rejected, branch stays empty (31 Dec 2026)

MY ARMOR was rejected by main and the reasoning is now a rule in shelf-rules.md: "memory foam with a cool-gel layer" is a category, not a spec, and a card resting on it rests on 3,983 people liking the shape and nothing at all about the foam. A pillow is foam, so the foam has to be printed.

**The branch requirement, restated for the search:** a cervical pillow with a printed material fact - foam type with a density, or a certification, or a named cover composition - and a crowd whose page and tile agree. Memory foam that prints its density qualifies. Latex that prints a certification qualifies. The material is not the requirement; the printed spec is.

**Two facts worth keeping from today's rejects:**
- FOVERA's page and tile disagreed on the count in the same read (4 from 1,086 against 4.4 from 8). That is the second such disagreement in one session, which says something about how far a Flipkart tile figure can be trusted on its own: always open the page.
- Kartona's spec table says "Foot Support" for a product titled as a cervical pillow. A listing that does not describe its own product cannot be carded whatever its count, and it joins the unmatchable-makers list as a different kind of failure.

## Food and pantry, first pass (31 Dec 2026)

**Re-read and corrected:** Happilo almonds 2,10,683 to 2,10,741, Wonderland pistachios 46,828 to 46,830, Farmley chia 77,234 to 77,252, Indus Valley coconut oil 17,401 to 17,402, Saffola Active 1,05,973 to 1,06,037. The chia price was also stale: the listing reads Rs 133 today against the Rs 139 the card carried.

**Two pack-size questions settled rather than assumed.** The Happilo card prices 1 kg and the Wonderland card prices 500 g, and both listings open on a smaller default pack, so the card price is a variant price on a listing whose count is pooled across packs. Both cards now say that on the rating line rather than leaving a reader to wonder why the page opens on a different figure.

**Distincts that named a use or a category, now naming the product:** the coconut oil's "Cooking, skin, hair" is now "Extra virgin coconut oil"; Saffola's "Blended refined oil" is now "Rice bran and soyabean blend"; the chia's "Soaked, in curd or water" is now "Raw, whole chia seeds"; the almonds' "Resealable pouch" is now "Californian almonds, 1 kg"; the pistachios' "Roasted and salted" is now "Jumbo size, roasted and salted".

**Crowd question for this group, recorded:** the coffee branch's whole-bean picks are maker-store cards - Blue Tokai at 4.5 from 67, Devan's and Subko with no count at all - and the extra-virgin olive oil card is Jaypore's own store with no count. No crowd-rated alternative could be read for either: the coffee brands that do carry marketplace counts sell on Amazon, which is unreadable to this account. That branch stays as it is until Amazon is readable or a Flipkart listing for the same beans surfaces.

## Standing constraint: branches whose only crowd is Amazon (31 Dec 2026)

Amazon is unreadable to this account, so any branch whose crowd-rated option lives only there cannot be carded. Kept as a list so it can be acted on rather than rediscovered: either another marketplace carries the same products with counts, or the branch stays thin and Harsh is told which source is closed to us.

- **Coffee, whole bean and ground** - Blue Tokai at 4.5 from 67 on its own store, Devan's and Subko with no count at all, Third Wave with none, Araku at 4.0 from 231. The brands with marketplace counts sell on Amazon.
- **Extra-virgin olive oil** - Jaypore sells direct with no count; the olive oils with counts are Amazon listings.
- **Decaf coffee** - Sleepy Owl's decaf card already prices an Amazon listing; it cannot be re-verified and counts as skipped.

Rule that follows from it, same as the cervical pillow: **a maker's own page is not a crowd.** A branch whose only alternative is a maker-store product with no count stays unfilled and goes on this list.

## The price and count sweep needs a schedule (31 Dec 2026)

Two stale prices and six count drifts in one pass is too many to be an occasional tidy. Proposed interval: **every three days for the full set of marketplace-carded cards**, which is about eight cards a day at the current count of roughly twenty-five. Prices move faster than counts, and a stale price is the single thing that makes a reader distrust the page, so three days is the outside limit for a best-buy guide; anything longer and the shelf is quoting history.

## What a big count move means (31 Dec 2026)

Main's point on the ARTMENT mirror, recorded because it changes how the sweep is read: a count that has grown sevenfold is not a number correction. 70 ratings to 508 means the card was written when the product was young, and the rating it quotes came from the first seventy buyers rather than the five hundred who have now rated it. Those are different signals.

- **A count that moves by more than a few percent is a prompt to re-read the card's substance, not just the number**: the rating may have shifted, the pack size may have changed, and the distinct may describe a product that has since been revised.
- **The number is corrected in the same pass**, but it does not stand in for the re-read.

## Baby and kids, crowd check (31 Dec 2026)

Read on Flipkart today, 31 Dec 2026:

- **Strollers.** The pick is Joie's Pact Pro at Rs 26,999 from Mothercare with no count, and it rests on the EN 1888-2:2018 +A1:2022 certification printed in Joie's instructions. Flipkart does not carry the Pact Pro; the strollers it does carry with counts are 1st Step's Yoyo at 4.4 from 4,038 for Rs 3,493 and Little Rides' Explorer at 4.0 from 2,159 for Rs 3,528. Those are cheaper, lighter-spec strollers and not the same product class, so they are not a crowd-rated alternative to this card - they are a different branch of the market. The card keeps its certification and no count, and the branch stays as it is.
- **Car seats.** The Jack N JIll Grand Pro and Little Jack Pro cards are maker-store cards resting on the UN R129 approval printed by the maker. Flipkart's R for Rabbit listings are carriers, not car seats, so there is no marketplace count for either model. No crowd-rated alternative exists in this branch.
- **Diapers and bottles** already carry real counts (Pampers 13,218, 1,15,215 and 26,767; LuvLap 5,794; Philips Avent 1,772) and need no note.

**Flipkart is throwing E002 tonight.** Three product pages - Pampers Complete Skin Comfort, LuvLap's glass bottle and Bosch's GLM 400 - returned "Something went wrong! Please try again later. E002" on load, twice in a row across two runs. They are recorded as unread rather than assumed, and the three-day sweep will pick them up. A page that errors is not a block and not a verdict on the product; it is a page that has to be opened again later.

## Electronics, first pass: four faces fixed, and one evidence question for main (31 Dec 2026)

**Four distincts that named the wrong thing.** The Pixel 9 appears three times on the shelf - software support, camera, battery - and two of those cards carried the software-support spec on their face, so the camera card's one distinguishing fact was "seven years of OS and security updates". Samsung's camera card carried "Not printed in the source read", which is a placeholder and not a fact. WD's Elements drive said "Portable external hard drive", which is the category.

Now: Pixel 9 camera "1/1.31-inch 50 MP main sensor", Galaxy S25 camera "1/1.56-inch 50 MP main sensor", Pixel 9 battery "4,700 mAh, 27 W wired", WD Elements "3 TB, USB 3.0". The software-support card keeps the seven-year figure, which is the right fact in the right place.

**The question for main: the phone cards' source is GSMArena, not the maker.** Every phone spec on the shelf - sensor size, megapixels, battery capacity, charging wattage - is credited to GSMArena, which is a spec aggregator and not one of the three evidence classes the shelf allows: an accredited lab with a date, a third-party label read with a reader and date, or the maker's printed spec. The figures are probably right; that is not the point. Either the phone cards are re-read against Apple's, Google's and Samsung's own pages, or the shelf accepts an aggregator as a named fourth class and says so. I have not changed the source line on any card, because choosing between those two is main's call and it sets the standard for every phone card on the shelf.

## The phone cards go back to their makers (31 Dec 2026)

Main's call: no aggregator class. The three evidence classes exist because each is something a reader can check at the place the claim comes from, and a secondary source that is right most of the time is exactly the standard this shelf does not run on. So every phone spec is re-read against Apple's, Google's or Samsung's own page, and where the maker does not print a figure the card loses it rather than keeping it on an aggregator's word.

**iPhone 16, re-read against Apple's own specifications page.** Apple prints a 48 MP Fusion main camera at 26 mm and f/1.6 with sensor-shift stabilisation, a 12 MP 2x telephoto at 52 mm, up to 22 hours of video playback, up to 80 hours of audio, and fast charge to 50 per cent in 30 minutes with a 20 W adapter. Apple prints **no sensor size in inches and no battery capacity in mAh**, so both are off the cards. The camera card now reads "48 MP Fusion main, 26 mm f/1.6" and the battery card "up to 22 hours video playback, 20 W fast charge".

**Galaxy S25, re-read against Samsung's own specifications page.** Samsung prints 50.0 MP + 10.0 MP + 12.0 MP at F1.8, F2.4 and F2.2 with OIS and 3x optical zoom, and a 4,000 mAh typical battery with up to 29 hours of video playback. It prints **no sensor size in inches and no wired charging wattage**, so the "1/1.56 inch" and "25 W wired" figures are off the cards. The camera card now reads "50 MP + 10 MP + 12 MP rear, OIS, 3x optical zoom" and the battery card "4,000 mAh, printed by Samsung".

**Pixel 9, open.** Google's store now serves the Pixel 11 family at the Pixel 9 URLs, and the Pixel 9 specification page could not be reached today on either of the routes tried. Its cards still carry the aggregator's sensor size and mAh, and its card names still say "1/1.31-inch sensor" and "4,700 mAh". They need Google's own page before they can stand; that is the first item of the next electronics pass, and if Google has retired the page the cards have to lose the figures.

## Pixel 9: purchasable, but two of its three cards come down (31 Dec 2026)

**Is it still sold?** Yes. Flipkart's listing is live today at Rs 79,999 with a buy price of Rs 75,999, 4.6 from 18,564 ratings, and no sold-out, out-of-stock or notify-me state on the page. Google's own store now serves the Pixel 11 family at the Pixel 9 URLs, and the Pixel 9 specification page did not resolve on either route tried, so the maker's page could not be read - but the product can still be bought.

**What that means for the three cards.** The software-support card keeps its place: its one fact, seven years of OS and security updates, is Google's own claim and it is what that branch is about. The camera and battery cards come down. Their distinguishing facts - a 1/1.31-inch sensor and 4,700 mAh - both came from GSMArena, Google prints neither on any page I could reach today, and without them the cards have no printed spec at all. A card whose face has nothing to say is not a card; it is a slot. Both branches stay filled by products whose makers print their specs: the camera branch by the iPhone 16 and the Galaxy S25, the battery branch by the Galaxy S25.

**To restore them** someone needs Google's own Pixel 9 specifications page, or Google's confirmation of the figures elsewhere in writing. If Google has retired the page, the two cards stay down and the software-support card loses nothing, because its fact is the one Google still prints.

**The rest of the electronics shelf is purchasable.** Every other electronics card read today returned a live price with a buy action and no sold-out or notify-me state: iPhone 16, Galaxy S25, iPad 10th generation, MacBook Air (page errored on this read and is unverified), Sony WF-1000XM5 and WH-1000XM5, JBL Flip 6, Marshall Emberton II, Sony HT-S2000, WD Elements. Superseded is not retired: several of these have newer models, and every one of them can still be bought, which is the test that matters here.

## Electronics: the action camera gets its crowd, the TV has none (31 Dec 2026)

- **DJI Osmo Action 5 Pro, fixed.** The card priced DJI's own India store at Rs 35,990 with no count. Flipkart carries the same standard combo at 4.5 from 573 ratings for the same Rs 35,990 against an MRP of Rs 40,990, read today, so the card now carries both from the one listing that has both.
- **The LG 43-inch TV has no crowd to take.** Flipkart's 43-inch LG 4K listings all read "Not deliverable" for this location and print no counts, and the specific model on the card, 43UA73506LA, does not appear in the results at all. The card stays on Reliance Digital with no count and its printed panel spec. No crowd-rated alternative exists for that model; the branch stays as it is.
- **Sony's Alpha 7R VI and the watches** (Rolex, Grand Seiko, Apple Watch Ultra, Galaxy Watch8) are maker-store or house cards with no marketplace aggregate for the exact model. Recorded, not changed.

## Travel and health, first pass (31 Dec 2026)

**Five faces that carried a placeholder or an identical sentence.**

- **Quechua MH500 Light 22 L**: the distinct read "Not printed in the page text read", which is a note to myself rather than a fact. Now "22 litres, 10-year warranty", both printed by Decathlon, and the specs no longer list three "not printed" rows as if they were specifications - the card says instead that Decathlon's page printed no fabric, zip or size detail this read could reach.
- **Moov pain relief cream**: the distinct read "present, % not printed", which names nothing. Now "Turpentine oil 11% w/w, printed on the label" - the one ingredient whose percentage the label does print.
- **The three Omron blood pressure monitors** all carried the same distinct, "Upper arm, automatic", so the shelf was showing three cards with one fact between them. Now: "HEM-7124 (IN), upper arm", "HEM-7120, upper arm" and "Bluetooth to the Omron app". That is honest but thin, and it exposes a bigger question: **three near-identical monitors in one branch is a redundancy the branch has not been audited for.** One of them should be the pick and the others should justify their place on a real difference - memory, cuff size, irregular-heartbeat detection - or come off. That needs each model read on Omron's own pages, which is the first item of the next health pass.

**Blocked, not skipped:** the browser lease pool was full at the time of this pass - five open leases across all configs, one of them an unrelated task's - so no source read was possible and the Omron question could not be closed. Nothing was guessed; every change above comes from facts already recorded on the cards.

## One more face that named only an absence (31 Dec 2026)

SleepyCat's Hybrid Latex Mattress carried "Not printed for the latex or the foam layers" as its distinguishing fact - true, and useless, because it tells a reader what is missing rather than what is there. It now reads "Pinhole latex over AirGen memory foam, 5-zone base", which is the construction the card's own spec list records. The absence stays in the spec row where it belongs, labelled as an absence.

The same card had a duplicate "Trial" key in its specs, two rows with different text, and only the first was ever rendering. The duplicate is gone; the surviving row is the one that states the trial is 100 nights buying direct and that SleepyCat's fine print excludes Flipkart orders.

**Open on that card:** its name says the queen is 72 x 60 inches and its size row says 75 x 60. One of them is wrong and neither can be settled without reading SleepyCat's size selector again. Recorded rather than guessed.

## The three Omron monitors, resolved (31 Dec 2026)

Read on Omron's own Indian site, not a retailer's, 31 Dec 2026.

**HEM-7124 (IN), Rs 1,670 on Flipkart, RRP Rs 2,166 - removed.** Omron's own feature table: cuff HEM-CR24 22-32 cm, IntelliSense, hypertension indicator, last-reading memory, one user, no Bluetooth, and **no cuff wrapping guide, no body movement detection, no irregular heartbeat detection**. It is strictly dominated by the HEM-7120 sitting beside it, which has all three of those and costs Rs 1,898 against the 7124's Rs 1,670. A card whose only argument would be Rs 228 cheaper is the card this shelf is not allowed to carry.

**HEM-7120, Rs 1,898 - kept, and its face now says why.** Omron prints: cuff wrapping guide, body movement detection, irregular heartbeat detection, hypertension indicator, last-reading memory for one user, no Bluetooth. Its distinct is now "Irregular heartbeat and body movement detection", which is the difference a person choosing between it and the Bluetooth model actually faces.

**HEM-7140T1, Rs 1,869 - kept.** Its difference is Bluetooth to the Omron app, which is the one thing neither sibling has.

So the branch now reads as a choice: the 7120 if you want the detections, the 7140T1 if you want the app link. Three cards that all said "upper arm, automatic" now say what each model does that the others do not.

**The rule this came from, recorded:** three near-identical cards in one branch means the branch is not doing its job. One is the pick; the others earn their place on a real difference printed by the maker, or they come off.

## The "not printed" leak, swept across every card (31 Dec 2026)

Main's rule: a spec row that reads "not printed" is worse than a missing row, because it looks like information. Swept every card in every group for that phrase and its relatives - "not named", "not claimed", "maker not", "not stated", "unprinted" - across specs, proofs, evidence notes and rating notes.

**Result: 48 spec rows on 30 cards carried a not-printed phrase as though it were a specification.** All 48 rows are gone. Where the absence is worth knowing, it is now stated once in the card's evidence note in the maker's own terms - "the maker prints no foam density", "the maker prints no blade material or width" - so a reader sees an absence described as an absence rather than a blank wearing a label.

The cards affected are concentrated where makers are cagey: mattresses and toppers (foam density, layer thicknesses, coil counts), one cleaning product, one pen, one honey, and the Moov rub's undeclared percentages. None of them lost a fact they actually had; each lost a row that pretended to.

The same phrase still appears in proofs and evidence notes where it belongs, because there it is the sentence doing the work: it tells a reader the maker prints nothing and that the card therefore claims nothing.

## SleepyCat's size contradiction, settled by dropping the numbers from the name (31 Dec 2026)

The card's name said the queen was 72 x 60 inches and its size row said 75 x 60. SleepyCat's own selector lists queen options at both 72 and 75 inch lengths, so the page does not settle which one this card prices, and a buyer reading two different numbers on one card would rightly stop trusting both.

The card now reads "Hybrid Latex Mattress, queen, 6 inch". The printed size row stays as it was read - 6 inch, queen 75 x 60 inch - and the evidence note says why the name no longer carries dimensions. A card that cannot say one number says none rather than two.

## Two branches where two cards could not be told apart (31 Dec 2026)

Applying main's branch rule across the whole shelf - if two cards cannot be told apart by a fact a buyer would act on, one is not earning its place - turned up exactly two pairs with an identical distinguishing fact:

- **Instant coffee.** Toffee Coffee Roasters and Rage Coffee both read "freeze-dried instant, 100% arabica". Now: Toffee's reads "Colombia and Brazil, one 100 g jar of each" and Rage's "Flavoured: orange, freeze-dried instant". A buyer is choosing between origins and a flavour, which is a real choice.
- **Wonderchef's two PFAS-free pans.** Both read "ceramic, printed free from PFAS, PFOA, PTFE, lead and cadmium" - the same sentence for a 20 cm and a 24 cm pan. Now: "20 cm ceramic, PFAS-free coating" and "24 cm ceramic, PFAS-free coating". Both share the coating because the branch is about the coating; the size is what separates them.

Everything else on the shelf has at least one distinct fact per card, which is the first time that has been true.

## The three photo-less cards, with a deadline (31 Dec 2026)

Main's call: keep them for one more pass, then pull what is still blank. **Deadline: the next three-day sweep.** If a card is still without an image after it, it comes off.

- **Plum 15% Vitamin C Face Serum, 20 ml** - text-burnt gallery. Every frame on the Flipkart listing carries headline text, and Plum's own 20 ml tile prints "glow boosting serum" across the product. Needs a maker press image.
- **Pilgrim Spanish Rosemary and Biotin hair oil, 100 ml** - same class, and no photo was ever recorded for it. Needs a maker image.
- **Ansell HyFlex 11-840 work glove** - a different problem, and the one worth separating: the block is SKU identity, not image availability. The card prices a distributor, Sarvam Safety, and I have not confirmed that Ansell's own photography is of the 15-gauge foam-nitrile 11-840 rather than a sibling in the same range. Confirm the SKU on Ansell's site first; if it matches, their image goes on the card; if it does not, the card is pricing a distributor's product under a maker's name, which is a different kind of wrong and needs saying.

"Text-burnt gallery" is now a named rejection class in shelf-rules.md so it shows up as a reason rather than as a card that quietly never got a photo.

## The HyFlex glove: SKU confirmed, and a claim comes off (31 Dec 2026)

Main asked for the SKU to be confirmed on Ansell's own site before any photograph was used, and it is confirmed. Ansell's own page for the HyFlex 11-840, read 31 Dec 2026, prints: foam nitrile palm coating over a 15-gauge nylon and spandex liner, knitwrist, EN 388:2016 +A1:2018 code **4131A**, latex free, silicone free, Oeko-Tex certified, antistatic, Ansell Grip Technology, 200 to 275 mm across sizes 5 to 12.

Two things that were on the card were not on Ansell's page:

- **"EN 407 for heat"** - printed by the distributor, Sarvam Safety, and not by Ansell. It is off the card. A heat rating on a work glove is the kind of fact a buyer might act on, which is exactly why it cannot rest on a reseller's copy.
- **"4131"** - Ansell prints **4131A**, with the A denoting the TDM cut test. The card now carries the code as the maker prints it.

The price still comes from Sarvam Safety, which is the listing that names the SKU and carries Rs 480 against an MRP of Rs 799, and the card says so.

**The photograph is still missing and now has a named cause:** Ansell's image host sits behind bot protection and refuses a direct download, so the image needs the browser route - open the image, capture it, then crop. That is the next pass, inside the deadline.

## The HyFlex photo: the browser got it, and it still cannot be used (31 Dec 2026)

Main's call was to use the browser rather than treat a blocked image host as a reason for a blank card, and the browser got through - Ansell's own product photograph loaded at full size, the glove with "11-840 HyFlex" branding and the IMPROVED FORTIX TECHNOLOGY badge.

**The photograph is 1080 x 781 pixels.** The shelf's floor is 800 px on the short edge, and upscaling is banned because an upscaled photograph is a lie about the resolution of the evidence. So the maker's own primary asset cannot carry this card, and neither can Ansell's secondary images, which are 480 x 320.

That changes the deadline question rather than answering it: the HyFlex card has no compliant photo route from the maker at all. It comes off at the next sweep unless a larger Ansell asset turns up, and if it comes off the branch is left with nothing, because it is the only card in it.

**Recorded so the next pass does not repeat the work:** the browser route works on ansell.com and the image is real; the block is pixel count, not access. The four sizes tried - 1080 wide with the resize parameters, and the same asset with the parameters stripped - all resolve to 1080 x 781.

## Main's ruling on the HyFlex photo: keep the card, amend the rule (31 Dec 2026)

The card stays, with no image. Main's reasoning, recorded because it is the rule now: a card whose maker photographs the product at 1080 x 781 has no compliant photo route and never will, and upscaling it would misrepresent the evidence. But dropping the card leaves the shelf with no work gloves at all, and the recommendation is worth more than the picture - Rs 480 against an Rs 799 MRP, 4131A, latex free, silicone free, Oeko-Tex, the SKU confirmed on Ansell's own page.

So the floor has one named exception, written into shelf-rules.md: a card may ship without an image when the maker's own asset is below the floor and no compliant alternative exists, and the card says so in its evidence note in the same terms as a fact the maker does not print. Plum and Pilgrim keep their deadline, because a text-burnt gallery is a sourcing problem with a route out, and the two cases should not share a rule.

The HyFlex card's evidence note now ends: "The maker's own product photography is 1080 x 781, below the shelf's floor; the card carries no image rather than an upscaled one."

## The two photo deadlines: every gallery is text-burnt, at the maker as well as the marketplace (31 Dec 2026)

Inside the deadline, I went after the route the rule names - a maker's own product image. It does not exist for either card. Read both makers' full image sets from their own Shopify product JSON, and the retail pack shots as well.

- **Plum 15% Vitamin C Face Serum, 20 ml.** plumgoodness.com/products/vitamin-c-face-serum publishes 22 images, and the 20 ml variant's frames are all creative: "REASONS TO LOVE", "CLINICALLY PROVEN DELIVERY", "GOODNESS INSIDE", "KNOW YOUR SERUM". No clean pack shot in the set. The retail pack shot on Nykaa (SKU PLUMX00000068, 800 x 800) is a clean white-background bottle but carries a burnt orange banner down the right side reading "FOR GLOWING SKIN" and the size **30 ml**, which is not the size the card prices. Text-burnt, and the wrong variant.
- **Pilgrim Spanish Rosemary and Biotin hair oil, 100 ml.** discoverpilgrim.com publishes 9 images, every one a creative: the "NEW & IMPROVED - THIS OR THAT" packaging card, "Powerful Ingredients", a before/after pair, a lifestyle shot with a model and headline copy. The Nykaa pack shot (1000 x 1000) is a white-background bottle carrying "NEW & IMPROVED", "Rosemary Anti-Hairfall Oil" and "Enriched with Biotin" across the right half. The bottle occupies about 40% of the frame, so cropping to the bottle alone leaves well under the 800 px floor, and cropping cannot remove copy laid over the white space.

Four cropped candidates were looked at for Plum and five for Pilgrim before this was written. The finding is that the text-burnt class is not a marketplace habit that a maker page escapes; for these two products the creative set is the product photography.

**Deadline unchanged.** Both cards come off at the next three-day sweep unless a clean pack shot turns up first. The route out named in the rule - a maker's press or product image, usually clean - does not exist here, and pretending otherwise would leave two blank cards on the shelf indefinitely.

## Main's ruling, 31 Dec: both cards stay, and the exception gets a bound

Main kept the Plum and Pilgrim cards under the same exception as the HyFlex glove. The reasoning: I had proved these are not sourcing problems but the absence of any compliant asset, since the maker's whole image set is creative, and a rule that pulls them while keeping the glove would be a rule about how we found out rather than about what is true.

The exception now reads: a card may ship without an image when no compliant image exists from the maker, whether because the asset is below the floor or because the maker publishes only creative, and the card says which in the evidence note. Bound on it: if photo-less cards in a branch reach five per cent, the branch stops taking the exception and the cards come off.

Applied to both cards, and to the two "Photo" spec rows they were carrying: the reason is now in the evidence note and the spec row is gone. A "Photo" row in a spec table is an internal note in the field a reader reads for facts about the product, the same leak as a "not printed" row, and the page already prints its own line where a photograph would be.

## Every card's check date is one format now (31 Dec 2026)

Twenty-one cards across five groups carried their check date as "29 Dec 2026" instead of 2026-12-29. The page compares those strings to find the oldest and newest check in a branch, a category and the whole shelf, so a non-ISO date does not sort with the rest: "29 Dec 2026" compares greater than any ISO date, which quietly makes a branch look more recently checked than it is, and the shelf footer's "oldest check" can name the wrong day.

All 301 cards now carry an ISO date. Nothing else in those cards changed. Worth watching when a card is added by hand: the date field is the one place a typed value can go wrong without any check failing.

## The MacBook Air has a crowd now, and the Pixel 9's spec page is gone (31 Dec 2026)

Two open items from the electronics pass, both closed.

- **MacBook Air 13in M5.** The card carried no rating because the Flipkart page had none when it was first read on 30 Dec. Read again on 31 Dec, the same listing carries **4.7 from 3,134 ratings**, so the card carries it now. Price unchanged at Rs 1,36,990 against a list price of Rs 1,49,900. The "no buyer aggregate yet" note is off the card because it is no longer true.
- **Pixel 9, 256 GB.** Still buyable at Rs 79,999 with 4.6 from 18,564 ratings, read 31 Dec, so the card stands. The empty specification list has a cause worth recording: **Google's own spec page for this phone no longer resolves.** store.google.com/in/product/pixel_9/specs returns an empty page and the product URL redirects to the phones category, read 31 Dec. That is why the camera and battery claims were pulled and why they are not coming back: there is no maker page left to print them. The card says so in its evidence note and keeps the one thing Google still prints, the seven years of OS, Pixel Drops and security updates, which also appears on its current India phones page.

## The three pages that threw E002 opened, and one price was wrong (31 Dec 2026)

The Pampers Complete, LuvLap bottle and Bosch GLM 400 listings had each errored twice in the earlier pass and were carrying prices read on 28 and 29 Dec. All three opened on 31 Dec. Read off the rendered buy box, with the card's own variant pinned:

- **Pampers Complete Skin Comfort pant diapers, New Born, 86 pieces.** Rs 779, struck through from Rs 1,159, 33 per cent off, Rs 9 a piece, 4.4 from 1,15,230. Price unchanged, count moved by 15.
- **LuvLap Natural Flow wide-neck glass bottle, 150 ml.** Rs 265, 4.4 from 5,796, with the 150 ml capacity selected; the listing also offers a 250 ml. Price unchanged, count moved by 16.
- **Bosch GLM 400 laser distance meter.** The card carried **Rs 5,600**, which was neither of the two numbers the page shows. It now carries **Rs 5,889**, 36 per cent off a struck-through Rs 9,200, 4.3 from 1,337. The page also shows a Wow Deal banner reading "Buy at Rs 5,594".

**The judgment call, recorded so the next pass is consistent:** where a page shows a listed price and a Wow Deal price beside it, the card carries the listed price and the proof names the deal. A deal price is what a buyer pays only if the offer applies to them, and the card should not quote the best case as the price. If the convention should be the other way, it needs to be one rule across the shelf rather than a call per card.

## The sunscreen branch and the Re'equil card: no photograph exists for any of them (31 Dec 2026)

Batch 3 was the last live refill batch: four sunscreens for a new branch, sunscreen-dry-skin. Read against the sources, none of the four can carry a card, and the reason is the same one that stopped Plum and Pilgrim: **the galleries are creative, at the retailer and at the maker.**

- **Bioderma Photoderm Crème 40 ml.** Nykaa frames 1 and 2 both carry copy burnt across the frame ("IN VIVO TESTED", "SPF50+ INVISIBLE SUNSCREEN", "DRY TO NORMAL SKIN"; then a filter graphic with "SUN ACTIVE DEFENCE PATENT").
- **Minimalist SPF 50, 50 g.** Nykaa frame 1 carries "In-Vivo Tested / Lightweight Sunscreen"; frame 2 is a graphic. The maker's own image set (beminimalist.co products.json) is creative too, and its current sunscreen is a different product, **Light Fluid SPF 50, 50 ml**, not the Multi-Vitamin SPF 50 the card names. SKU identity is unresolved, which on its own stops the card.
- **Cetaphil Sun SPF 50+ Light Gel 50 ml.** Nykaa frame 1 carries "In-Vivo Tested / LIGHT GEL / For Sensitive Skin" plus the "#1 dermatologist recommended" badge; frame 2 is a new-look-old-look comparison card.
- **La Roche-Posay Anthelios UVMune 400 50 ml.** Nykaa frame 1 carries "SPF50+ PA++++ / FOR COMBINATION TO OILY SKIN / LIGHTWEIGHT | NO WHITE CAST" and the IN-VIVO TESTED roundel. Two separate problems here: the burnt copy, and the copy itself says the fluid is for combination to oily skin, while this branch is written for dry.
- **Re'equil Murumuru Damage Repair Conditioner, 150 ml.** The maker's own set (reequil.com products.json) is creative: "For long-lasting, defined curls" with a three-line benefit list burnt in. The maker's current name for the product is **Damage Repair Hair Conditioner For Curly Hair**, and one of its own images is an old-versus-new comparison, so the name on the card is the old one.

**The bound decides this one, not the photo exception.** The five per cent bound means a branch cannot be built out of photo-less cards: four photo-less cards in a new branch is 100 per cent. So sunscreen-dry-skin cannot go up at all until at least one of these products has a clean frame, and the Re'equil card cannot join a two-card branch at 50 per cent. That is the rule working as written; it is recorded here so the next pass does not re-hunt the same five galleries.

**One evidence problem that is not about photographs:** the La Roche-Posay card's filter list comes from INCIDecoder, an aggregator, which is not one of the three evidence classes. Whatever happens about its photo, that card cannot stand as written: the filters need the maker's own printed list or a third-party label read, or the card drops the filter detail.

## The sunscreen branch is up: one more pass over the pharmacy retailers found all four (31 Dec 2026)

The entry above said no clean frame existed for any of the four sunscreens. That was wrong, and the way it was wrong is worth keeping: two galleries (Nykaa, then the maker's own set) are not a survey of a market where the retailer galleries are creative by default. A third pass over Apollo, Tata 1mg and the maker's India site found a usable frame for every card in the branch.

- **Cetaphil Sun SPF 50+ Light Gel 50 ml.** Apollo Pharmacy's own pack shot, 1200 x 1200, white background, no burnt copy. Its second frame is the same creative as Nykaa's, so the plain one is the main image on that listing.
- **Minimalist SPF 50, 50 g.** Apollo pack shot, 1200 x 1200, carton and tube, no burnt copy. SKU identity checked again on the same pass: both Apollo (Rs 359) and Tata 1mg (Rs 399, 4.1 from 240) list this 50 g SPF 50 tube today, so the card's name and size match what is being sold. The Light Fluid SPF 50 is a separate SKU in the same line, not a replacement for this one; the card is the 50 g tube and says so.
- **Bioderma Photoderm Crème 40 ml.** The maker's own pack shot from bioderma-india.in, 800 x 800, white background, the plain tube. This is the best of the four because it is the maker's own asset rather than a retailer's, and 800 x 800 is exactly the floor, so no upscaling.
- **La Roche-Posay Anthelios UVMune 400 50 ml.** The carton shot on the Tata 1mg listing, 900 x 900, white background, no burnt copy. Apollo's two frames are both creative; its second frame is a different product altogether (Brinton UV Doux), which is the failure mode to watch on that listing.

**All four frames were cropped with crop-photos.py and looked at before they were used.** Source frames are 1200 x 1200, 1200 x 1200, 800 x 800 and 900 x 900; cropped files are 533 x 1199, 798 x 1162, 296 x 800 and 336 x 745, which is the same shape as the narrow tube frames already on the shelf (gel-voltaren-30g-1.jpg is 249 x 820).

**The La Roche-Posay filter detail is gone, and the fragrance claim with it.** The card's eight-filter list came from an aggregator's transcription, which is not an evidence class here. The printed ingredient panel photographed on the 1mg listing was read on 31 Dec and does back two things: alcohol denatured as the second ingredient, and no parfum in the list. So the card keeps the alcohol, drops the filter list and the fragrance row, and says in its evidence note why. The Mexoryl 400 name stays only as what the carton prints, not as a filter count.

**What the five per cent bound does to this branch now:** four cards, four photographs, zero photo-less, so the branch clears the bound without needing the exception at all.

## The Bioderma card's "no fragrance, no alcohol" line came off, and why (31 Dec 2026)

The branch went up with the Bioderma card carrying six filters, no fragrance and no alcohol, read from the ingredient list on Bioderma's own product page on 30 Dec. Asked to show the basis on 31 Dec, the list could not be reopened: bioderma-india.in serves it behind a "See the list of ingredients" control that did not render its content in two attempts, and the ingredient panels photographed on the retailer listings are 440 to 450 pixels wide, too small to read. The maker's page HTML carries no ingredient text at all.

So the three claims are off the card, on the same rule that took the La Roche-Posay filter list off: a claim needs a maker's printed list or a label read, and neither is in hand for this SKU today. What the card keeps is the maker's own naming, the 40 ml pack size, the price and the buyer record. Photoderm Crème does list alcohol denat in some formulations, which is exactly why the line cannot stand on a 30 Dec read nobody can reproduce.

Minimalist was checked the other way and passed: the 50 g SPF 50 tube the card names is sold today at Rs 359 on Apollo and Rs 399 on Tata 1mg (4.1 from 240), so the SKU exists and the card records both prices.

## Car air fresheners: the branch is empty because the pick is not sold here (31 Dec 2026)

First of the four branches Harsh asked for by name. Read across Flipkart and the makers' own pages on 31 Dec.

**What the category actually names.** Among people who care about car scent, the answer is Air Spencer CS-X3 Squash (Eikosha) first, California Scents second. Both are imports here. Air Spencer's Indian route is Amazon.in, which Instinct cannot use at all (see the standing note below), plus import resellers (cart2india, ubuy) that carry no buyer record; California Scents is the same shape. Neither has an Indian marketplace listing with a rating crowd I can read, so neither can be carded.

**What is sold here, and why it is not the card.** Godrej Aer Twist Petal Crush Pink, Rs 371 against a Rs 399 MRP on Flipkart, 4.1 from 19,814 ratings and 1,767 reviews, is the only car air freshener in this market with a real crowd. Godrej prints the useful facts on its own product page: a dashboard gel bar, spill-proof, a twist control for on and off and intensity, gel that it says keeps the car fragrant for up to 60 days, six fragrances in the line. That is enough to card it. It is not carded because it is the petrol-pump default rather than the pick: carding it would put a mass-market bar on the shelf as the best car air freshener, which is the one thing the shelf does not do. Areon, the enthusiast-adjacent Bulgarian brand, is on Flipkart with 88 to 172 ratings a listing, under any floor worth having. My Shaldan's Squash can is here at 16 to 52 ratings.

**What would open it:** an Indian listing for Air Spencer CS-X3 Squash or a California Scents can that carries a rating count at or above the floor, a price, and a pack shot at 800 px on the short edge; or Amazon.in becoming reachable, since that is where both actually sell here. Until then the branch stays empty rather than carry the default.

## Standing note: Amazon is not a route this lane can use (31 Dec 2026)

Amazon is unavailable through Instinct as a standing condition, not a site outage, and there is no date for it coming back. That changes how a branch note is written rather than what the shelf carries: an import whose only Indian listing is on Amazon is **not reachable through Instinct**, which is a fact about the route, not about the product. So a note says "not reachable through Instinct today" and never implies the listing does not exist, and the branch opens on any other Indian listing that carries a count at or above the floor, a price and an 800 px pack shot. Any lane that finds itself re-checking whether Amazon works is wasting a pass: it does not, and that is settled here once rather than branch by branch.

## Car toolkit: the branch is read and empty, and the crowd is on the wrong product (31 Dec 2026)

Second of the four. Read on Flipkart on 31 Dec, sorted by popularity so the count, not the price, decides what gets looked at.

**What a car toolkit is.** A cased set built around a socket wrench: 1/2-inch drive for wheel and suspension work, 1/4-inch for trim and interior. The names a person who knows tools would give are Taparia (cold-forged, the Indian professional default) and Stanley, with Bahco, Wera and Gedore above them. What is sold under "car tool kit" on Flipkart is mostly a 46-piece generic set in a blow-moulded case from a seller name nobody recognises.

**What the counts say.** The only car-toolkit-shaped listings with a crowd above the floor are those generic 46-piece sets, and they sit below the rating floor: JINKI 3.4 from 1,113, ATOOLS 3.7 from 1,977, romj 3.7 from 3,202, XBEY 3.3 from 41. The branded sets have the rating and not the crowd: Taparia S31 HXL 1/2-inch socket set 4.2 from 561 at Rs 865, Stanley STMT82672-0-12 1/4-inch set 4.3 from 448 at Rs 2,330, Taparia 1/2-inch hex socket set 4.5 from 103 at Rs 328. The one branded listing with a real crowd is the wrong product: Stanley 70-964 double-ended spanner set, 4.3 from 24,240 at Rs 723, which is spanners, not a toolkit.

**So nothing is carded.** A generic 46-piece set at 3.4 is not the pick; a Taparia or Stanley set at 500 ratings is the pick but has no crowd to stand on; and the spanner set with 24,240 ratings is a different product, which is the trap this category sets. **What would open it:** a Taparia or Stanley socket or toolkit listing that carries 1,000 ratings at 4.0 or above with a price and an 800 px pack shot, or the maker's own store page with the printed set contents standing beside a marketplace crowd.

## Car toolkit, second pass: the expert pick goes in on a count below the floor, by ruling (31 Dec 2026)

The first pass left this branch empty because the branded socket sets sit under the thousand-rating floor while the generic 46-piece kits clear it at 3.2 to 3.9. That applied the count as the bar rather than as a proxy for it, and the correction is worth keeping: **where the expert pick clears the rating floor and only the count is thin, card it and write the count into the evidence note** - a 1/2-inch socket set is a low-volume professional item and a thin count there is not a signal. The count floor keeps its force in a mass-market category, where a thousand-rating listing exists and the expert pick is something else.

**Carded:** Taparia S-31MXL 1/2-inch square drive socket set, Rs 865 on Flipkart against a Rs 1,210 MRP, 4.2 from 561 ratings, checked 31 Dec. Contents from Taparia's own socket set page: 11, 14, 17, 19, 22 and 24 mm sockets. The Flipkart pack is sold as seven pieces and the pack shot shows six sockets and an L-handle, while the maker's catalogue row lists four accessories, so the card carries no piece count and says why. The page's Rs 821 offer is named in the proof as conditional; the card carries the listed Rs 865.

**Next:** the Stanley STMT82672 1/4-inch drive set, 4.3 from 448 at Rs 2,330, clears the same test and is the second card for this branch.

## Travel pack: every route is out of stock, so the branch stays empty (31 Dec 2026)

Third of the four. The pick is not in question - the Osprey Farpoint 40 is what the category names, and it is what Osprey itself still sells as the carry-on travel pack - but nothing in the chain has one to sell today, read 31 Dec:

- **Osprey Farpoint 40 at the specialists.** addventureindia.com lists it at Rs 17,900, out of stock; adventurepoint.in lists it at Rs 12,600, out of stock. Both print the full specification set (40 litres, LightWire frame, zip-away harness, 16-inch laptop sleeve, 210D nylon ripstop), which is why this is a stock failure and not a sourcing one.
- **Deuter's own Indian store.** The Aviant travel line is the right shape and all of it reads sold out on deuter.in's own product pages: Aviant Access Pro 65 SL Rs 18,999, Aviant Duffel 50 Rs 7,999, Aviant Voyager 65+10 Rs 19,999, Aviant Access Pro 60 Rs 17,999.
- **Nykaa Fashion**, the importer's channel: Deuter Aviant Access Pro 65 SL at Rs 18,999, and the rendered page says out of stock with no add-to-bag control.

**What would open it:** any of those four listings coming back into stock, or an Indian listing for the Farpoint 40 at another specialist. A price on a sold-out page is not a price, so none of these can be carded today. The branch carries that line rather than a card, which is the difference between a shelf and a wishlist.

## Travel pack, second pass: Decathlon had it in stock, so the branch has a card (31 Dec 2026)

The empty-branch note above was written when every route was sold out. Decathlon was the route not tried, and it answered: **Forclaz Travel Backpack 500 Organizer 40L, Rs 5,999 against an MRP of Rs 11,999 on decathlon.in, 4.8 from 3,154 reviews, in stock with delivery on 2 Jan and free store pickup**, read 31 Dec. Sold and fulfilled by Decathlon Sports India, which is the maker's own Indian store, the route that matters in this category.

What the card carries and what it does not: volume 40 litres and the ten-year warranty are what Decathlon prints; its technical table does not appear in the page text, so there is no weight or dimension figure rather than a retailer's paraphrase. The crowd here is Decathlon's own review count, which is a buyer record even though it is not a marketplace.

**The empty-branch note stays as history rather than as the branch's state.** For the record, at the same moment: Osprey Farpoint 40 was out of stock at both Indian specialists (Rs 17,900 and Rs 12,600), and Deuter's whole Aviant travel line was sold out on deuter.in, including the Rs 18,999 Aviant Access Pro 65 SL that also reads out of stock on Nykaa Fashion. Those names are still the ones an expert gives; they are simply not buyable today, and a price on a sold-out page is not a price.

## Soft luggage: the Samsonite 73H goes in from the maker's store, with the photograph from a specialist (31 Dec 2026)

Fourth and last of the four. The soft cabin case is Samsonite's 73H Spinner 55/20: **Rs 16,100 on samsonite.in, listed In Stock with delivery within five days**, read 31 Dec. Casing and material from the maker's own page: soft, 100 per cent nylon. Ten-year global warranty, TSA combination lock with an anti-theft zipper, double wheels, front pocket, smart sleeve, recessed bottom for packing volume.

**Why this and not the expert names.** Travelpro and Briggs & Riley are what a luggage expert names first and neither has an Indian route except Amazon, which Instinct cannot use; Delsey was considered and left out - 40 ratings on a marketplace and no expert standing, which is the difference between a brand that is sold here and the brand to buy. The maker's own Indian store is the route that worked, the same as Decathlon for the travel pack.

**The card has no photograph, and that is the honest state.** Samsonite's image server returns an HTML page to any request that is not a browser, with or without a referer and with a full Chrome header set. The asset does render in the browser at 1200 x 1800, but it cannot be captured at that resolution with the tools here, and the first version of this card used the black colourway from Roshan Bags, another shop. That was wrong and has been taken off: a borrowed image is the one part of a card the shelf cannot stand behind. A missing photo is honest, so the card sits in the photo-less count with the reason written into its evidence note.

**No rating, and the card says why.** There is no Indian marketplace crowd for this product outside Amazon, so the card carries no number rather than borrowing one from another colourway or another model.

**That closes the four he asked for:** car air fresheners read and empty with the reason, car toolkit two cards (Taparia 1/2-inch, Stanley 1/4-inch), travel pack one card (Forclaz Travel 500 40L), soft luggage one card (Samsonite 73H).

## Bar change from him: fill the branches, and the note carries the caveat (31 Dec 2026)

He was looking at the shelf and asked for shelves filled rather than empty branches with notes. So from here the rule is: **every branch carries the best thing actually buyable in India, and where that is not the pick an expert would name, the evidence note says so.** Empty only when nothing buyable exists at all. The rating floor is unchanged - a 3.4-rated generic stays out; what changed is availability, not quality.

**Car air fresheners, carded under the new rule:** Godrej Aer Twist Petal Crush Pink, 45 g, Rs 379 on Flipkart against a Rs 425 MRP, 4.1 from 19,816 ratings, four units left on the listing, with a Rs 360 offer named as conditional. Format, twist control, the 60-day figure and the six-fragrance line are Godrej's own printed page. The evidence note says in terms that Air Spencer CS-X3 Squash and California Scents are the ones an enthusiast names and that neither is reachable through Instinct, so nobody reads this as the expert pick.

The empty-branch note above stays as the record of why the branch was empty this morning; the branch itself now carries a card, which is what he asked for.

## Fill-the-shelves pass begins with garden and plants (31 Dec 2026)

Garden and plants had 21 of 23 branches empty, the thinnest group on the shelf. First card under the new rule: **Ugaoo Pot-O-Mix enriched soil-less potting mix, 5 kg, Rs 399 on Flipkart against a Rs 699 MRP, 4.4 from 1,325 ratings**, with Flipkart's verified-buyer sub-scores (nutrient composition 4.2, value 4.2, effectiveness 4.2, texture 4.1) recorded in the proof. Ugaoo is the brand Indian home gardeners name for potting mix. The card does not carry a composition breakdown: the pack prints "enriched soil-less mix" and the organic mark, and Ugaoo's own percentages were not read on this pass, so it says the type and not the recipe.

Photograph rule from here, per his instruction: the pack shot comes from the maker's own store or from the listing the price is taken from, never from a third-party retailer. That is why the Samsonite card lost its photograph this morning rather than keep another shop's image.

## The bar, restated by him on a live card: best first, availability filters it (31 Dec 2026)

He opened the study lamps branch, saw the Wipro Aries 6W at Rs 860, and asked whether there is no better lamp. His answer to his own question: it is the lane's decision to choose the best.

**So the fill rule is not "the most popular buyable thing". It is the best buyable thing, judged on quality, with price irrelevant.** Availability filters the field; it does not lead it. A ratings count is evidence that a thing is bought, not that it is good, and where the two diverge the card follows quality. Where the good option is expensive, it is carded and the price shows; reaching down to a cheap option to look affordable is the failure this rule exists to stop.

**What that means for study lamps specifically:** BenQ (WiT, and the ScreenBar line for monitor light bars) and Xiaomi's Mi LED desk lamp are the names, with Philips and Wipro only where they genuinely compete on light quality and flicker. First check on 31 Dec: BenQ desk lamps are not on Flipkart at all (the brand's Flipkart presence is monitors), and BenQ's own Indian store is a JavaScript storefront whose products and prices need a browser session. The Mi Smart Desk Lamp 1S is on Flipkart. So the redo starts with those two routes.

**And it is a review pass backwards over all 317 cards, not just new ones.** The groups where the popular thing and the good thing diverge most are lighting, electronics, kitchen and large appliances; those come first. A card that is the crowd favourite rather than the best gets replaced, and the replacement's note says what was wrong with the popular one rather than quietly swapping it.

## Study lamps: the Wipro comes off and the Xiaomi goes on (31 Dec 2026)

The Wipro Aries 6W was carded at Rs 860 on 4.3 from 5,684 ratings, and it was carded for the wrong reason: a ratings count is evidence that a thing is bought, not that it is good, and he caught it by asking whether there is no better lamp.

**Replaced with the Xiaomi Mi Smart Desk Lamp 1S, Rs 2,999 on Flipkart (4.5 from 345), carded although it costs three times as much, because price is not the criterion.** BenQ's WiT is the name a lighting person gives first; BenQ's Indian store lists the ScreenBar line but would not give a rupee price or shipping terms in this pass, so it is not yet a route. What the card does not claim: colour temperature, CRI or flicker, because those come from Xiaomi's own page and were not read today - and a light-quality claim is exactly what this branch must not assert without the maker's print. Next pass reads them off and adds them.

The Wipro card is off the shelf rather than beside the Xiaomi, because two cards a buyer cannot tell apart by a fact is the thing the shelf rules forbid, and the Wipro's only claim was its count.

**Follow-up the same morning:** the study lamp card now carries the three facts that make it worth three times the Wipro, read from Xiaomi's own specs page for the Mi LED Desk Lamp 1S (model MJTD01SYL): colour range 2600 K to 5000 K, CRI Ra 90, 520 lumens at 9 W rated input, 25,000-hour service life, brightness 1 to 100 per cent. Flicker is the one of the three Xiaomi does not publish, and the card says so in those words rather than leaving it out silently. The general rule this sets for the review pass: **a card is only better than the popular one if the card says why**, and replacing a crowd pick with an expensive pick and no reason is the same failure with a bigger number on it.

## Review pass, first pass: two crowd picks come off (31 Dec 2026)

Working the review in his order (lighting, electronics, kitchen, large appliances), the test being: does this card say why it is the best, or does it only say that people bought it?

**Nothing Ear (a), Rs 5,999, 4.1 from 5,397 - off the earbuds branch.** It is the budget pick in a branch that already carries the Sony WF-1000XM5 and the Galaxy Buds3 Pro. A person who wants the best earbuds does not land on the Ear (a); it was there because it is popular and cheap, which is the reason the rule forbids. The branch keeps two cards and both are top-tier for their ecosystem.

**Prestige Atlas Touch induction cooktop, Rs 2,599, 4.2 from 11,503 - off the induction hobs branch.** Two induction cooktops sat in one branch and a buyer could not tell them apart by a fact: both 2,000 to 2,100 W touch-control glass cooktops, the difference being price and count. The Philips HD4938 stays, and the branch is one card again rather than two that say the same thing.

Neither removal was about quality failing; both were about the card not earning its place on the new bar. What the pass has not yet done: kitchen's kettle and OTG cards, speakers, and the hard-drive card, where the popular thing may or may not be the good thing and each needs its own evidence before it is touched.

## Garden pass closed: eleven of twenty-three branches carded, twelve empty with reasons (31 Dec 2026)

The garden group was worked branch by branch on the new bar, and the honest result is that most of it has no maker behind it in India. Carded: potting mix, cocopeat, vermicompost, complex NPK, trowels, plastic pots, sticky traps, watering cans, pruners, plus the organic manure and grow bags already on the shelf. Empty, with what was found:

- Seeds, vegetables: Ugaoo's own tomato seeds are 3.87 from 638 ratings and cucumber 3.95 from 598, both under the 4.0 floor; the only thing above it is a mixed vegetable seed pack at 4.1 from 20 ratings.
- Ceramic pots: decor sellers only, the best 4.6 from 5 ratings, the rest 3.8.
- Self-watering pots: unbranded multi-packs from marketplace sellers, no rating count at all.
- Sprayers: the best pump sprayers are 4.1 from 26 and 4.1 from 58; the rest unbranded 3.8.
- Perlite: 4.2 from 9 to 112 ratings, from sellers trading as sports shops, nothing a maker stands behind.
- Straight fertilisers: best 4.2 from 27, no maker.
- Micronutrients: best 3.9 from 65 and 3.8 from 86; the one 4.4 at 21 ratings is a crop booster powder, not a micronutrient.
- Growth promoters: best 4.1 from 243 (a 100 ml seaweed extract) and 4.0 from 1,351 (an unbranded plant boost); no maker's label, no printed dilution.
- Insecticide: the 4.6 from 543 listing is an unbranded seller mix at Rs 97 with no printed actives; the named ones (Katyayani 3.95, Bloomwise mealy bug 3.78) are under the floor.
- Neem-based: Ugaoo Neemguard 3.99 from 94 ratings, under the floor; Loveleaf ready-to-use 4.1 from 63.

Carding a 3.87 seed pack or an unbranded 4.1 seaweed bottle as the best vegetable seed or the best growth promoter would be worse than the empty branch, which is main's call on 31 Dec. Garden is closed for now and reopens if a maker route turns up.

**Garden tools, the two that were carded.** Watering cans: Root to Life 5 litre, Rs 198, 4.3 from 186 ratings - Haws has no Indian listing with a buyer record, and this is the best-rated buyable plastic can at a size that suits pots and balconies. Pruners: Falcon Economy-M2 bypass secateur, Rs 583, 4.4 from 205 ratings - Felco and Fiskars have no Indian listing with a buyer record, the thousand-plus listings here are unbranded 4.1 shears, and Falcon is the Indian horticultural brand. Both carry their thin counts on the card, and both photographs come from the listing the price comes from.

## Furniture opened: the maker's store beats the sheesham crowd (31 Dec 2026)

**Steel almirah: Interio by Godrej Errol 2-door, Rs 25,190, 4.7 from 39 ratings.** Godrej is the steel almirah in India and Interio is the group's own store, so the card carries the maker's fit-out (5 shelves, 1 locker, 1 drawer, 1-year warranty) and the maker's photograph. The marketplace alternative is unbranded steel and sheesham sellers at 4.0 from 82 ratings. The page we read prints neither external dimensions nor steel gauge, and the card claims neither.

**Storage beds: Urban Ladder Stockholm solid wood king bed with drawer storage, Rs 39,999.** Sheesham primary, plywood secondary, 2.18 x 1.90 x 1.00 m, 175.7 kg, 36-month warranty, made in Jodhpur, free installation named on the page. Urban Ladder prints its build and a three-year warranty; the Flipkart sheesham beds in the same category are unbranded at 4.0 from 82 ratings with a DIY assembly condition. No buyer rating is printed on the maker's page, so the card carries none rather than borrowing one.

**Leather sofas: Durian Johanna, Rs 69,660, 4.8 from 91 reviews.** Genuine semi-aniline leather over an engineered wood frame with anti-sag construction, solid wood tapered legs, 10 mm floor buffers. Stanley, the other leather house in India, prices every sofa as "on request" once the leather and configuration are chosen, which is not a price a buyer can act on; the card records that rather than carding a quote.

## Furniture closed: thirty-two of thirty-three branches carded (31 Dec 2026)

Worked best-first from the maker stores that print a rupee price and their own build - Interio by Godrej, Urban Ladder, Durian - because that is where furniture's popular and good diverge. Carded this pass: steel almirah, storage bed, plain solid-wood bed, leather sofa, sliding wardrobe, executive chair, gaming chair, shoe rack, dining chairs, pull-out sofa bed, metal bed, engineered-wood bed, hinged wardrobe, glass-top table, upholstered bed, extendable table, marble coffee table, metal coffee table, nest of tables, bar stool, modular sofa.

**Walk-in wardrobes stay empty, and it is not a gap to keep chasing.** A walk-in wardrobe is built-in joinery cut to a room, not a product anyone ships: the stores sell the sliding, hinged and steel units already carded, and the nearest thing to a walk-in that is buyable is the Arcadia (Rs 56,999, engineered wood, 1.5 m by 2.25 m), which is a large free-standing wardrobe and already represented by better cards in the hinged and sliding branches. Filling the branch with it would put two cards on the shelf that say the same thing.

Two maker routes were checked and rejected for the whole group: Stanley prices every leather sofa "on request" once leather and configuration are chosen, and Featherlite prints full chair specifications but no price on the pages read. Neither is a price a buyer can act on.

## Review pass, kitchen: the kettle card stays, and why (31 Dec 2026)

**Havells Aqua Plus 1.2 L electric kettle, Rs 1,734, 4.5 from 20,164 - stays.** Judged against the whole first page of the live Flipkart results, read 31 Dec 2026: Milton Go Electro 4.3 from 1,25,418, Pigeon Favourite 4.0 from 1,23,599, Bajaj KTX 4.0 from 30,336, Greenchef 4.1 from 4,632, Sansui Inferno 4.2 from 2,531, Hilton 3.9 from 1,291. The card is the highest-rated of the lot and it is not thin - 20,164 ratings - so this is not a case of a crowd favourite standing in for the good one, which is the failure the pass exists to catch. It is a steel-bodied 1,250 W kettle from a maker with a service network, priced between the Rs 749 unbranded crowd and the imports. No premium kettle buyable in India prints a fact that would make it the better buy for boiling water, so the card stays rather than being churned for the sake of churn.

Lighting, checked the same pass and left as it was: Philips Hue's Indian product pages print the full specification (806 lumens, 9 W, 16 million colours, Bluetooth plus Bridge) but no rupee price, and Hue reaches India mainly through Amazon, which is not a route. So the smart-bulb branch stays empty rather than being filled with a marketplace bulb that is only popular. Xiaomi's monitor light bar has the same problem as the BenQ ScreenBar: global spec page, no Indian price outside Amazon.

## Lighting and decor: rugs, curtains, lamps, mirror and clock carded (31 Dec 2026)

Worked the group's empties on the same maker-first test. Carded: hand-knotted rug (Jaipur Rugs, Rs 59,849), dhurrie (Jaipur Rugs, Rs 24,389), machine-made rug (IKEA STOENSE, 4.6 from 6,478), blackout curtains (IKEA ROSENMANDEL, 4.0 from 732), cotton sheers (IKEA SILVERLÖNN, 4.1 from 1,890), roller blind (IKEA LÅNGDANS, cordless, 4.0 from 237), floor lamp (IKEA ÅRSTID, 4.7 from 1,545), table lamp (IKEA STORSEGEL, 4.8 from 611), wall mirror (Urban Ladder Venus, solid wood, 36-month warranty) and wooden wall clock (Urban Ladder Creed, solid wood, 40.64 cm).

**Wall art stays empty.** Art is chosen by eye, not by specification, and what is buyable at a printed rupee price in India is digital print sets on MDF - the best of them Rs 2,199 for five prints, zero warranty, no maker of the work named. That is decor, not art, and carding it as "the best wall art" would be a claim the shelf cannot support. If a gallery or print-house route turns up with named artists and edition sizes, the branch reopens.

**Smart bulbs stay empty** for a route reason already recorded: Philips Hue prints its Indian specifications but no rupee price and reaches India mainly through Amazon; the marketplace bulbs that do have prices are popular rather than good.

**Roman blinds carded; bathroom mirrors left empty.** RINGBLOMMA at Rs 1,890 with 4.5 from 1,768 reviews, magnet raise, 100 per cent recycled polyester and machine washable at 30 C - the washability is what separates it from the dry-clean-only roman blinds. Bathroom mirrors stay empty: the only buyable listing with a printed price is a frame-seller's LED mirror at Rs 10,295 with a zero-month warranty and no maker of the glass or the LED named, which is not a claim the shelf can stand behind. Storage mirrors are the same shape of problem - the marketplace sells plastic cabinets with a mirror on the door and no maker behind them.

**Ceiling panels, track lights and LED strips left empty; the rating gate is what empties them.** Checked the makers' own Indian stores today (31 Dec 2026) because that is where a printed spec and a printed rupee price both exist.

Ceiling panels - Havells Trim Surface Panel 20 W Round 3-in-1, Rs 875 incl. taxes, in stock on havells.com, and the page prints a full sheet: 2,100 lm, 105 lm/W at 4,000 K, CRI 80 or better, switchable 3000/4000/6500 K, 3 kV in-built surge protection, 400 V high-voltage protection, BIS, 25,000 hours, 2-year warranty. It has no rating: the page reads "Be the first to review this product", and Flipkart's Havells panel results carry no listing for this model. The panels that do carry a marketplace rating are pack-of-two dealer brands with counts in the hundreds - Orient 24 W pack of 2 at 4.2 from 415, MVL 15 W pack of 2 at 4.0 from 216, Jaquar 6 W pack of 2 at 4.3 from 25. A printed spec with no rating, or a rating under a thousand from a brand with no spec sheet, is not a card.

Track lights - Havells Streek 20 W 3000 K, Rs 2,426 in stock, spec printed (focused beam, electronic driver). No reviews on the maker's page and no rated marketplace listing. It is also one head: the buyer needs a track, a driver and two or three heads, and no Indian maker sells a complete track kit at a printed price with a rating. Left empty.

LED strips - Philips' own Indian store is the only route with both a price and a stock line, and its WiZ strips split: the 5 m RGB strip is Rs 6,299 but out of stock, so that is not a price a buyer can act on; the 5 m tunable-white strip is Rs 4,889 and in stock but the store prints no rating for it. IKEA's only multicolour strip in India, VATTENSTEN 3 m at Rs 1,790, is rated 3.0 from 6 reviews - under the floor. Everything else in the branch is an unbranded reel. Left empty.

Home fragrance and smart panels stay open, not closed. Niana and EKAM both sell from their own stores with printed prices (EKAM shot-glass candles from Rs 188, 3-wick soy candles at 35 hours) but neither store prints a rating, and their rated listings sit on Amazon, which is not a route here. That needs a maker with a rated listing somewhere other than Amazon before it can be carded.

**Ruling from the parent, 31 Dec 2026: a maker's own store with a printed spec and a printed price can carry a branch, and a marketplace rating is not required.** Reopened the three branches above under that test and carded the best buyable model in each, with the missing rating stated on the card rather than implied.

- Ceiling panels - Havells Trim Surface Panel 20 W Round 3-in-1, Rs 875, in stock, carded on the maker's technical table: 2,100 lm, 105 lm/W at 4,000 K, CRI 80 or better, switchable 3000/4000/6500 K, 3 kV surge, 400 V cut-out, IP20, 25,000 hours, 2-year warranty, BIS, made by Havells India Ltd.
- Track lights - Philips Wi-Fi Tunable White LED Track Light 15 W, Rs 4,590 against a printed MRP of Rs 6,499, in stock, carded on the maker's table: 1,350 lm, tunable 2,700-6,500 K, Wi-Fi through WiZ with no hub, aluminium standard track fit, 1+1 year printed on the pack. It is one head and the store showed one unit left; both facts are on the card.
- Strips - Philips Smart Wi-Fi Tunable White LED Strip 5 m, Rs 4,889, in stock, carded on the pack and page: 25 W, 2,000 lm, cuttable, tunable white, adhesive backing, no hub, 1+1 year. The 5 m RGB strip stays off for want of a buyable price: Rs 6,299 but out of stock.

Smart panels stay empty for want of a buyable price, not want of a rating: Philips Hue prints no rupee price in India, so there is nothing to buy at a stated price. Home fragrance is next under the same test, checking whether Niana and EKAM document wax, weight, wick and burn time on their own stores.

**Audio reviewed against the research lane's dossiers, 31 Dec 2026: Sennheiser MOMENTUM 4 Wireless carded in headphones.** The lane's files were read as given. Headphones now carries two picks for different reasons: the Sony WH-1000XM5 at Rs 23,499 (4.5 from 991, the branch's buyer record) and the Sennheiser at Rs 27,990 (4.4 from 548, 60 hours with noise cancelling on against Sony's 30, a 42 mm driver against 30 mm, aptX Adaptive). The Sennheiser's maker page prints the Bluetooth version twice, 5.2 in the data table and 5.4 in a feature block, and prints the codec list two ways; the card states the contradiction instead of picking a side. Its independent-review gap is recorded too: no review of this exact model was read, only a comparator mention, so the card leans on maker figures and the Flipkart sample.

Earbuds stay as they are: Sony WF-1000XM5 and Samsung Galaxy Buds3 Pro, both written from the same dossiers earlier. Nothing Ear (a) passes but is not carded - the dossier's own reason is that it is the lower-priced option whose recurring owner report is battery failure, so it does not displace either.

**Audio corrections from the lane's second file, 31 Dec 2026.** Two prices on the shelf were wrong and are fixed: the Sony WH-1000XM5 headphones were carried at Rs 23,499 and are Rs 25,989 on the listing read today, and the Sennheiser MOMENTUM 4 was written at Rs 27,990 and is Rs 26,590 at the buy price (listed 27,990, MRP 34,990). The earbud price that looked like a headphone price in the first pass, Rs 14,240, was the WF-1000XM5 earbuds and belongs only to that card. With the two headphone prices corrected, the Sennheiser and the XM5 are Rs 601 apart rather than the wide gap the first file implied, so the comparison on the card now reads like for like: the Sennheiser wins driver size (42 mm against 30 mm) and battery (60 h against 30 h with noise cancelling on), the Sony wins sample (991 against 548), weight (250 g against Sennheiser's unprinted figure) and LDAC.

**WH-1000XM6 carded in headphones with its thin sample stated.** Rs 36,990 against an MRP of Rs 49,990, 4.5 from 73 ratings, in stock. On Sony's own sheet it has the same 30 mm driver, the same 30 hours with noise cancelling on and the same codec set as the XM5 for Rs 11,001 more; what the money adds is response to 40 kHz, Bluetooth 5.3 with LC3 and the adaptive NC optimiser. The card says the XM5 is the better-sampled product and the one to buy unless the newer processing matters.

**JBL Bar 500 carded in soundbars.** Rs 37,999 against an MRP of Rs 54,999, 4.4 from 1,205 ratings, the only large sample in the branch. 5.1 channels, four racetrack drivers and three tweeters in the bar, a 10 in subwoofer, 35 Hz-20 kHz. The power figure is carried exactly as JBL prints it: 590 W maximum at 1 per cent distortion, split 290 W and 300 W, not RMS. Charge 5 stays off the shelf until it is buyable with a price; the moment an in-stock listing exists it is the next speaker card.

**LG S65TR carded as the soundbar branch's first pick, 31 Dec 2026.** Rs 21,490 against an MRP of Rs 34,990, in stock, 4.4 from 536 ratings. 5.1 with six speakers and two physical wireless rear speakers plus a wireless subwoofer, HDMI ARC, optical, Bluetooth and USB, Dolby Digital and DTS Virtual:X. It takes the top of the branch from the JBL Bar 500 because it does real rear channels rather than processing them out of one bar, and it is Rs 16,509 cheaper. It loses on sample only, 536 against 1,205, and the card says so.

The power figures are kept apart, as instructed: LG prints 600 W reference at 30 per cent distortion and 440 W rated at 10 per cent; JBL prints 590 W maximum at 1 per cent distortion. Neither card puts the two headlines side by side as if they measured the same thing.

Open in this branch: the Sony HT-S2000 is already on the shelf from the 30 Dec file at Rs 51,990, and the parent has asked that it not be written until the evidence lane settles whether Rs 49,390 is a marketplace seller's price rather than the model's. It is left on the shelf untouched pending that answer, and will be pulled or repriced when the lane reports. Speakers: Sony ULT Field 1 and JBL Charge 5 both wait for a buyable listing with a price.

**From the depth files, 31 Dec 2026: five branches filled and one card pulled.**

Pulled: Sony HT-S2000 from soundbars, on the parent's ruling. The price on it, Rs 51,990, is a marketplace seller's number rather than the model's, and the alternative listing at Rs 49,390 is the same problem lower. The branch keeps the two soundbars with real prices, LG S65TR and JBL Bar 500, and the HT-S2000 goes back when the lane reports a settled price.

Carded:
- Bose SoundLink Flex 2nd Gen, Rs 13,490, 4.5 from 1,062, in stock - the only speaker in the set clearing a thousand ratings at a buyable price. Bose prints no driver size and no power figure; the card says so and does not borrow one from a listing.
- Domyos foam block, Rs 299, 4.8 from 925 reviews on Decathlon's own store, labelled as the maker's counter. The only block in the set that prints a density, 35 kg/m3, and the card states plainly that this is soft foam for seated poses and that Decathlon itself sends standing poses to cork or wood.
- BullrocK Red Turtle bar, Rs 20,990, in stock, no buyer record. 210,000 PSI, 816 kg, 28 mm shaft, 8 needle bearings and 2 bronze bushings, 3 years workmanship and a lifetime against bending. Cockatoo's ARES prints lower figures at a lower price but is out of stock with no marketplace listing.
- BullrocK OX2 FID bench, Rs 15,990, in stock, no buyer record. 50 x 70 mm CR tube with a 2 mm wall, 1,300 kg static test with a 400 kg recommended dynamic maximum, 5-year structural warranty. Beside the Cult bench this is four times the price for a steel frame and five years instead of plywood and six months, and for a load figure that separates what a bench survives from what it carries.
- FITKIT by Cult FKAB01, Rs 3,999, 4.3 from 374. The pad construction is printed - high-density Litlon on a 12 mm plywood base - which is what keeps it on the shelf next to the steel bench. Its 350 kg is one figure that includes the lifter. FKAB02 at Rs 4,869 is not carded: its own maker sheet is unread, so FKAB01 remains the branch's documented Cult bench.

Held back, not carded: Servewell Cosmos 23-piece melamine. The price is live at Rs 3,961 (the lane recorded Rs 4,553 earlier the same day) and the set prints food grade melamine, dishwasher safe, refrigerator safe and break resistant with per-piece weights, and no heat limit and no microwave statement. It is held on the photograph: the only images on the listing are AI-assisted renderings carrying that watermark, and putting a synthetic picture of a dinner set on the shelf would misrepresent the product. The branch stays empty until a real photograph of the set exists.

**Car care reviewed against the dossiers, 31 Dec 2026: three cards carry their comparators now.** The cleaning card already had the marketplace figure governing (4.2 from 81 on Flipkart, with the maker store's 4.69 from 45 shown as secondary), and it now names the complaint the written reviews repeat - it foams but leaves no wax slick - and the comparator: 3M's Care Shampoo at 4.5 from 932, eleven times the sample at a higher score. The polish card now names Formula 1 at Rs 195 for 230 g, 4.2 from 1,399, and says plainly that the 3M's case is a smaller one-star share (3.9 per cent against 5.8) rather than price, since it costs Rs 2.64 a gram against Rs 0.85. The accessories card now names Greensify's same-spec 400 GSM five-pack at 4.0 from 155 against the Wavex towel's six reviews.

No card was added or removed in car care: every product the dossiers covered already had a card and none of them failed.

**Fragrance reviewed, 31 Dec 2026: the Amouage card stops converting dollars.** The card carried Rs 36,989, which was $395 at the RBI reference rate and not a price anyone in India could pay. It now carries Rs 34,000 at Lavendore, an Indian stockist, in stock and read today, with the house's own $395 named as the house price for comparison and no rupee figure calculated anywhere on the card. One caution is recorded on it: The Collective lists the same bottle at Rs 24,700, a third below the house price, and nothing on that page establishes where the stock comes from, so the card does not treat it as the price to act on.

**NEESH discovery set: the community's complaint is now on the card in their words** - that the extrait label is marketing rather than performance, that most of the scents do not hold up against clone houses at a fraction of the price, and that one commenter calls the extrait claim frustrating because houses use the word without raising the oil. The counter-report of a bottle lasting six hours and the question about later batches are there too, as is the Rs 799 trial kit as the cheaper way in. The vial count stays at 13, confirmed by the house's own record title.

Bombay Perfumery Calicut needed no change: the house prints the pyramid, names the manufacturer and names Jacques Chabert, and its one gap - the strength is named as eau de parfum and never quantified - is already stated on the card.

**Rain gear and shoe covers carded, 31 Dec 2026: Gokyo waterproof reusable shoe covers, Rs 399.** The branch was the last empty one in travel and outdoor. It now carries the Gokyo covers on the maker's own page: four sizes to EU 46, all in stock in blue, a zip down the front and an adjustable drawstring at the ankle, washable and reusable, at Rs 399.

The card states the branch's real weakness rather than dressing it up: no maker in this aisle prints a waterproof rating, a hydrostatic head or a material weight, so there is no measured product here to rank. What makes this the buyable one is that Gokyo is an Indian outdoor brand selling direct, publishes a size table, and closes the cover with a zip and an ankle drawstring - the ankle being where water gets in. The alternatives checked and left out: unbranded silicone and PVC covers from marketplace sellers with no size table and no spec, and Decathlon's Indian range, which sells rain overtrousers with an attached shoe cover rather than a standalone overshoe; its standalone overshoes are Ireland and UK stock only.

**Home fragrance checked and left empty, 31 Dec 2026: every documented candle is out of stock at its own maker.** The datasheets exist and are good; the stock is not. Checked on the makers' own stores, read today:
- EKAM Forest Pine 3-wick, Rs 999 against an MRP of Rs 1,313, prints net 256 g, gross 655 g, 8 x 10.5 cm, a 35-hour burn, soy wax, a glass jar, three wicks, the manufacturer (Primacy Industries, Mangalore) and a 36-month best-before. Out of stock. EKAM's Ocean Dream and Vanilla 3-wick candles, same sheet, are also out of stock.
- Niana Gratitude, Rs 1,050, prints net 165 g, gross 502 g, 2.9 x 3.4 inches, handcrafted non-toxic soy wax. Out of stock. Niana's Vanilla at Rs 925 and Mandarin Lime at Rs 925, same sheet, are out of stock too.
- Pure Home + Living Peony and Blush Suede jar, Rs 659, prints glass and wax, 7.5 x 7.5 x 8 cm. Out of stock.
- Doft Modern Matte U-Glass, Rs 799, Rs 1,399 and Rs 1,799 by size, prints wax weight 180 g and a 40-hour burn. All three out of stock.

A price on an out-of-stock page is not a price, so the branch stays empty rather than carrying a number nobody can act on. The datasheet question the branch was opened with is answered: EKAM and Doft do print wax, weight and burn time on their own stores, Niana prints wax, weight and dimensions but no burn time, and none of them prints a wick count for its single-wick sets. The branch opens as soon as one of these candles is buyable again.

**Writing desks carded, 31 Dec 2026: Urban Ladder Angelou solid wood study table, Rs 13,999.** This was the last branch in furniture that had never been judged. The card rests on the maker's sheet: solid wood (species not printed, and not guessed), 1.15 m long by 70 cm wide by 77 cm high, 33.35 kg, pre-assembled, 36-month warranty, walnut finish. The page labels Rs 13,999 its Today's Deal Price against an MRP of Rs 25,599, so the card carries that figure as the price on the day and names the deal rather than implying it is permanent. No rating is printed for this product, which the card states.

Why this one over the others checked on the same store: the Austen at Rs 10,999 and the Malabar at Rs 11,599 are both smaller desks, the Arno writing table at Rs 13,166 prints no dimensions in its highlight block, and the Aninya with a drawer at Rs 14,999 is only 86.3 cm wide - a compact desk rather than a writing desk. Furniture is now 32 of 33 branches, with walk-in wardrobes the only empty one and its reason already recorded.

**Perfume depth started, 31 Dec 2026: Davidoff Cool Water carded in bottles.** Rs 5,040 on Nykaa against an MRP of Rs 5,600, 4.4 from 1,880 ratings and 155 reviews, number 7 on Nykaa's own perfume bestseller list, sold by Nykaa E retail with the page stating the stock is 100 per cent authentic and bought directly from Davidoff. The note pyramid is as printed on the brand's Indian retail pages: sea water, mint, lavender and coriander over sandalwood, jasmine, neroli and geranium, on musk, oakmoss, cedar and tobacco. The card says what it is - the aquatic everyone recognises, the biggest buyer record in the aisle - and does not pretend it is the connoisseur's pick; the Amouage beside it is the craft answer.

Checked and not carded this pass, with the reason: Naso Profumi's whole EDP range (Mumbai High, Khus Noir, Tabac, Sarawak Mazzo, Saffron in Musk and Amber, Mud in Oud, Rs 2,500 to Rs 6,500) reads as out of stock on its own store; ISAK's It's Complicated 50 ml at Rs 1,490 reads out of stock; Ajmal India's Yearn 100 ml at Rs 599 reads out of stock. Those stores print pyramids and rupee prices but not a buyable state today, so they wait rather than being carded on a price nobody can pay.

Still to come in this category: a second designer bottle, more Indian houses once one is buyable, and the mainstream-versus-best comparison written onto the branch.

**Nautica Voyage carded in bottles, 31 Dec 2026, with no photograph and the reason named.** Rs 3,600 on Nykaa against an MRP of Rs 4,500, 4.4 from 141,046 ratings and 744 reviews - the largest buyer record anywhere on this shelf - sold by Nykaa E retail, whose authenticity certificate on the listing names Beauty Impex as Nautica Fragrances' authorised distributor. Rs 36 a millilitre. The page prints no note pyramid, so the card carries none rather than borrowing one from a seller.

Photo-less under the named floor exception: the listing's own product images are 594 x 792 and 357 x 401, both below the shelf's 800 px floor, and Nautica's brand site exposes no image that can be fetched. The card says exactly that in its evidence note rather than upscaling. Photo-less count on the shelf is now five of 361, inside the five per cent branch bound.

**Calvin Klein CK One carded in bottles, 31 Dec 2026.** Rs 5,521 on Nykaa against an MRP of Rs 6,495, 4.4 from 2,526 ratings and 123 reviews, sold by Nykaa E retail with the page stating the stock is bought directly from Calvin Klein. 200 ml, about Rs 28 a millilitre - the cheapest per millilitre of the three designer bottles now on the branch - with the pyramid as printed on the brand's Indian retail pages: bergamot, cardamom, tangerine, freesia and lavender over green tea, violet, hedione, rose, orange flower and olibanum, on musks, oakmoss, amber and woods. It is an eau de toilette and the card says so.

The branch now reads as three answers rather than three bottles: the Amouage at Rs 34,000 for printed craft, Cool Water at Rs 5,040 for the aquatic everyone knows, CK One at Rs 5,521 for a shared unisex bottle, and Nautica Voyage at Rs 3,600 for the crowd's daily. Indian houses stay at one card, Bombay Perfumery Calicut, because every other Indian house checked today - Naso, ISAK, Ajmal - showed no buyable stock.

**Audio depth started, 31 Dec 2026: Nothing Ear (a) carded in earbuds.** Rs 5,999 on Flipkart, in stock, 4.1 with 5,396 ratings pooled across the model's listings (the main listing read today showed 522 written reviews). Nothing's own page prints the battery figures - 9.5 hours in the buds and 42.5 with the case with noise cancelling off, 5.5 and 24.5 with it on - plus 10 minutes of charge for 10 hours, adaptive ANC and LDAC. The card carries the owner-report caveat from the evidence file: the recurring complaint is battery failure within a year, so it is the value pick and the card says the Sony and Samsung above it are the ones to buy if longevity matters.

The driver figure did not render on the specification page, so the card names that gap rather than filling it from a listing.

**JBL Tune 770NC carded in headphones, 31 Dec 2026.** Rs 5,499 on JBL's own Indian store, in stock, the same price on Flipkart where the model carries 4.2 from 7,808 ratings. Adaptive ANC with Smart Ambient, Bluetooth 5.3 with LE Audio, up to 70 hours with speed charge, flat-folding, two-device connection and JBL's Pure Bass tuning are the maker's own printed features. The driver size is not printed on the page read and the card names that rather than borrowing one from a listing.

This gives the branch a budget answer beside the two Sony models and the Sennheiser: 70 hours and adaptive ANC at Rs 5,499, with the card stating plainly that it has neither the measured noise cancelling nor the build of the three above it.

**AirPods Pro (3rd generation) carded in earbuds, 31 Dec 2026.** Rs 27,900 on Apple's own Indian store, with the specifications from Apple's technical page read the same day: H2 chip, second-generation Ultra Wideband in the case, Active Noise Cancellation with Adaptive Audio and Conversation Awareness, up to 8 hours of listening with noise cancelling on, IP57 on both the buds and the case, 5.55 g an earbud. Apple prints no rating on its store, so the card carries none and names the previous generation's Indian record - 4.6 from 37,047 ratings on Flipkart - as that model's, not this one's.

The branch now reads as three different answers plus the value one: Sony WF-1000XM5 for measured noise cancelling, Samsung Galaxy Buds3 Pro for IP57 and 24-bit on Android, Nothing Ear (a) at Rs 5,999 as the budget pick with its battery caveat, and this one for an iPhone.

Perfume depth was attempted again this pass and blocked the same way: Ajmal India's entire EDP collection reads out of stock on its own store, Bombay Perfumery's Sulawesi is in stock at Rs 4,100 but prints no bottle size, and Nykaa does not carry Bombay Perfumery or ISAK. Indian houses stays at one card until a house prints a size and sells it.

**Indian houses widened to retailers, 31 Dec 2026: ISAK Above & Beyond carded at Rs 3,200.** The parent's steer was right and my earlier search was too narrow. A house's own store being out of stock does not make the bottle unbuyable, and Indian fragrance houses sell mostly through retailers.

ISAK Above & Beyond, 50 ml, Rs 3,200 at Vanity Wagon, in stock with an add-to-cart, notes printed on the listing: bergamot and lavender over rosemary and patchouli, on muguet, amber and sandalwood. The house's own store lists the same 50 ml at the same price with a 100 ml at Rs 4,450 and a 9 ml at Rs 800, which pins the size and the price independently. No rating anywhere, which the card states.

Photo-less with the reason named: every frame in ISAK's own gallery for this scent is a creative with headline text burnt into it, and Vanity Wagon's product images could not be fetched, so there is no picture of the bottle to use.

Retailer pass recorded, so it is not repeated: Flipkart carries Ajmal but not ISAK, Naso or Bombay Perfumery; Purplle returns nothing for ISAK or Naso; Nykaa carries neither; Vanity Wagon carries ISAK (this card) and Maison De Fouzdar; Olfacy lists Naso Mumbai High at Rs 5,500 with Rs 110 a millilitre but the page shows no buy action, consistent with the store reading it out of stock; Tata CliQ and Nykaa Fashion are JS-only and returned no readable listing.

**Maison De Fouzdar Santal Safran carded, 31 Dec 2026: Indian houses now has three.** Rs 9,800 for 50 ml on Vanity Wagon, in stock with an add-to-cart, and the same price on the house's own store with a 100 ml at Rs 13,999. The house is in Panchsheel Enclave, New Delhi, and it prints more than most: an oil concentration of 35 to 48 per cent, a four-year shelf life, the manufacturer's address and the note list - red sandalwood, Iranian saffron and musk. Its 24-hour longevity and 4-foot projection are the brand's claims and the card labels them as claims. No rating anywhere, which the card states. Photograph is the house's own bottle shot, cropped and checked.

**OTG and hard-drive review, 31 Dec 2026: two card errors found and fixed.** Flipkart answers fetches again, so both listings were read live rather than left on their 28 and 29 December notes.

The AGARO card was calling the 30 L 33393 a Marvel. The listing's own model field says Grand OTG-30 L, made by Universal Corporation in Kolkata, and AGARO's own blog discusses it as the Grand - so the card now reads Grand 30 L OTG 33393. It also said six heating modes. The listing's spec sheet names five (top, bottom, top and bottom, top convection, top and bottom convection) while AGARO's blog says six, so the card gives the five that are named and says the maker counts six, rather than picking a side. Price is unchanged at Rs 4,999 against a printed MRP of Rs 6,499, with a Rs 4,749 card offer, sold by OmniTechRetail and delivering 3 January. The 1-year warranty is now on the card; it was missing.

The WD Elements card was carrying a Seagate model number (an STKM prefix) for a Western Digital drive, which is the kind of error that makes a card useless for checking a SKU. The listing's model field reads WDBHW0030BBK / WDBHDW0030BBK-EESN and the page title reads 3 TB, which also settles a URL slug that still says 1.5 TB. Rs 8,667, with a Rs 8,233 member price and a Rs 8,035 card price, sold by HydtelRETAILSsales, 2-year limited worldwide carry-in warranty, 4.4 from 838.

Neither branch was deepened: the ovens branch still has one card and the hard-drive branch one, with portable SSD and NAS still empty. That is the next job in those categories, not a reason to keep two cards standing in for a category.

**Portable SSD branch filled, 31 Dec 2026: Samsung T9 1 TB at Rs 28,999.** The branch had been empty while the spinning-drive card stood in for all of storage. Rs 28,999 on Flipkart, in stock, against a printed MRP of Rs 40,899, 4.6 from 34 ratings - a thin sample, and the card says so rather than dressing it up. The specs are Samsung's own for MU-PG1T0B/WW: USB 3.2 Gen 2x2 at 20 Gbps, up to 2,000 MB/s read and 1,950 MB/s write, 3-metre drop resistance, AES 256-bit hardware encryption, 122 g, five-year limited warranty. Samsung footnotes that the full speed needs a Gen 2x2 host with UASP on, which the card repeats because most laptops do not have one.

The reason it is the pick is the interface and the warranty, not the price. What it does not do is water or dust - Samsung prints a drop rating only - and the card says that too. Two routes were closed rather than fudged: Samsung's own Indian store lists the model but its price block is script-driven and rendered a sterling figure instead of rupees, and SanDisk's Indian store prints no readable rupee price at all, so the rugged IP65 alternative is not carded. Photograph is Samsung's own front shot at 2000 px, flattened off its transparency, cropped on ingest and viewed.

**Speakers deepened, 31 Dec 2026: Sonos Era 100 carded at Rs 22,999.** The branch was three portables - JBL Flip 6, Marshall Emberton II, Bose SoundLink Flex 2 - so it answered "a speaker to carry" three times and never answered "a speaker for a room". The Era 100 is that answer: WiFi 6 on 2.4 and 5 GHz, Bluetooth 5.3, AirPlay 2, USB-C line-in through an adapter Sonos sells separately, two angled tweeters and a mid-woofer on three class-D amplifiers, and Trueplay tuning off the built-in microphone array.

Rs 22,999 on Sonos's own Indian store, read 31 Dec 2026, black and white both in stock at that price, 4.7 from 8,129 reviews on the same page - the largest buyer record of any card on the audio branches, and still not a test, which the card says. The Era 300 is Rs 44,999 in stock at 4.7 from 4,871 and is named in the evidence note rather than carded: the gap was a room speaker, not two of them. Photograph is Sonos's own product shot at 2000 px, flattened, cropped and viewed.

**Home fragrance filled, 31 Dec 2026: EKAM Mahogany 3-wick soy candle at Rs 919.** The branch had been standing empty since the candle pass on 31 Dec found every candle it checked out of stock. The gate on the category is a printed composition with a burn time, and EKAM prints both on the page it sells from: soy wax, 256 g, three wicks, 35 hours, scented with cedarwood and sandalwood. Rs 919 against a regular price of Rs 1,313, in stock with an add-to-cart, sold direct by the house. The page was opened in a browser before the card claimed no rating, because most Shopify stores render the review widget by script: the rendered page carries no rating and no review widget, which is what the card says.

The card carries no rating because the maker's page has none, and no independent test of the 35-hour figure exists that I could find, which the card says. The route decided the pick: Diptyque and Aesop have no official Indian store, and every Indian listing for them is a reseller whose stock and authenticity cannot be checked, so the honest buyable candle is one an Indian house sells itself. Two other Indian houses were checked first - Nicobar's Rhode diffuser is out of stock at Rs 2,650, and Hotel Collection sells in rupees but ships from the US with duties, so neither could carry the branch.

Photograph is EKAM's own, 1000 px square, clean enough that the crop script left it alone.

**NAS branch filled, 31 Dec 2026: Synology DS225+ at Rs 38,750.** The last empty branch in storage. The model number was the work: every Indian listing and most searches still lead with the DS224+, and Synology's own product page for the DS224+ now lands on its download centre rather than a product page, so the card names the current DS225+ instead of the outgoing box. Rs 38,750 on PrimeABGB, read 31 Dec 2026, in stock, with the CPU, memory ceiling, ports, RAID types, power figures and three-year warranty from Synology's own specification page. No rating on the listing, so the card claims none.

Photo-less with the reason named: Synology's own render is 1200 by 628 and the retailer's is 500 by 500, both under the 800 px floor, so no picture is better than an upscaled one. Disks are not in the price and the card says so.

**Convection microwaves: LG card cleaned and Panasonic added, 31 Dec 2026.** The LG MC2886BRUM card had leaned on a third-party appliance index for an 84/100 score and a placing. That is an aggregator, not one of the three evidence classes, so both came off and what stands is the rating (4.4 from 4,258, read 29 Dec) and LG's own specification, with the price re-read live today at Rs 13,990.

Beside it goes the Panasonic NN-CT645BFDG, 27 L, Rs 13,490 on Panasonic's own Indian store against a regular Rs 17,500, in stock, 4.4 from 6 reviews. It earns the place on two printed facts rather than on price: the Magic Grill works from the top and the back rather than the top alone, and the magnetron carries five years where one is usual. Six reviews is a handful, so the rating stays in the disclosure. Photograph is Panasonic's own 1600 px gallery shot - the plain one, not the marketing board with badges burnt into it, which the rules bar.

**Aggregator sweep, 31 Dec 2026: six cards stripped of index scores.** Main asked for the sweep after the LG microwave turned out to be leaning on a bestappliance score. Six more cards did the same thing: Bosch's TrueMixx Pro mixer grinder, Philips' NA120/00 air fryer, Panasonic's NN-ST26JMFDG solo microwave, Faber's Coral BLDC chimney, Elica's 703 CT VETRO gas hob and Philips' HD4938/01 induction cooktop. Every one of them had the score and placing only in the evidence note, never on the card face, so no visible reason line changed.

Each now states what it actually knows: the rating from the retailer that carries the price, named, and the specification from the maker, named. Nothing was left empty by the removal, so no card failed main's test of having nothing left. Two review-sourced figures stay, labelled as a named reviewer's measurement rather than a lab result: kitchenchimney.in's 58 to 65 dB range on the Faber Sydney, and the Bosch card's decibel reading was dropped because the card never named the reviewer it came from.

The Philips induction warranty came off entirely. Philips' own India store prints the 2,100 W panel, the ten presets and the timers at Rs 4,999, and prints no warranty term, so a one-year figure that came from an index was a claim about Philips that Philips has not made. That card's proof now also records the maker price, which the earlier note said was unavailable.

**Ovens deepened, 31 Dec 2026: AGARO Marvel 48 L carded at Rs 7,999.** The branch held one 30-litre OTG, so it answered one size of job. The 48-litre is the other: a full tray of cakes or a whole bird on the rotisserie. Rs 7,999 on Flipkart against a printed MRP of Rs 9,999, in stock, 4.2 from 506 reviews. AGARO's own store lists the same model at Rs 8,999 but takes pre-orders for delivery two weeks out, so the buyable price is the retailer's.

The mode count is a disagreement rather than a gap: the listing counts six cooking modes, AGARO's own page calls the same model three heating modes, and the card gives both instead of choosing.

Photo-less, and the reason is specific: every frame AGARO publishes for this oven - on its own store and on the listing - has badges and headline text burnt into the picture. The shelf does not run text-burnt creatives, so there is no picture rather than a cropped badge.

**Evidence audit note, 31 Dec 2026.** 104 cards carry no evidenceNote. Sampled ten of them: every one names its source in the proof line, which the disclosure renders under "How this was checked", so the sourcing is visible to a reader. The missing field is a copy gap from before the disclosure convention, not an unattributed fact, and no card was changed for it.

**Kettles deepened, 31 Dec 2026: InstaCuppa gooseneck carded at Rs 6,398.** The branch held one kettle, a Havells that boils water for tea and instant coffee. The InstaCuppa is a different job rather than a dearer version of the same one: 40 to 100 C in 1 C steps with a HOLD that keeps the temperature, a gooseneck spout that pours slowly, a brew timer and a steel tea infuser in the box, which is what pour-over coffee and green tea need.

Rs 6,398 on Flipkart, in stock, 4.8 from 4 reviews - a handful, so the rating stays in the disclosure. InstaCuppa's own store lists the same kettle at Rs 6,499, also in stock, and prints the full specification including country of origin and the one-year warranty. Photograph is InstaCuppa's own 1600 px shot, cropped and viewed.

**Rate sweep note, 31 Dec 2026.** The seven rate figures the sweep lists each run are already classified and need no change: Surf Excel's two washes-per-pack figures rest on its printed 60 g cap dose, Vim's Rs 0.73 a wash rests on the printed one-teaspoon dose, its Rs 14 per 100 ml is the listing's printed unit price, the Oral-B Rs 476 a head is a printed pack of two, and the Philips filter figure was removed on 30 Dec because it rested on an assumed yearly change. The rules' worked examples carry the same classification.

**3-day sweep, 1 Jan 2027: first pass over the maker-store cards.** Twenty maker-store cards checked on 28 and 29 Dec were re-read through their own stores. Nineteen matched the card exactly. One had moved: SleepyCat's SoftTouch memory foam pillow, regular 22 x 14 x 4 in, is Rs 999 on SleepyCat's own store, up Rs 100 from the Rs 899 the card carried on 29 Dec. The card now reads Rs 999 with the old figure named in the proof.

Two could not be re-read and are named rather than skipped: the haus & kinder Comfy Flip comforter page answered CRAWL_NOT_FOUND to a fetch, and SleepyCat's Original Mattress answered with a JSON payload truncated at the fetch limit, so while the page showed Rs 5,999 the figure could not be tied to the 4-inch variant the card prices. Both stay as they were until a full read, and Flipkart was still rate-limiting in bursts so the marketplace cards wait for the next pass.

**Sweep second pass, 1 Jan 2027: 39 more maker-store cards.** Thirty-nine re-read through their own shops. All matched their cards except two.

Milton's Legend Deluxe tiffin is the change: the two-container 400 ml set the card carried at Rs 637 on 29 Dec is no longer among the store's variants. The 400 ml size now sells as a three-piece set at Rs 954, with 600 ml and 800 ml three-piece sets at Rs 680. The card now reads the three-piece 400 ml set at Rs 954, and its proof says the two-container set is gone rather than quietly swapping the price. This is a configuration change, not just a price move, so it is flagged to main.

Five cards could not be re-read and are named rather than skipped: Duroflex Back Magic Pro Plus (JSON truncated at the fetch limit), Spaces Opulent bath towel (null payload), Architech Labs SwitchBot Curtain 3 (null payload), uppercase Cargo cabin trolley (null payload), and from the first pass haus & kinder Comfy Flip comforter (CRAWL_NOT_FOUND) and SleepyCat Original Mattress (truncated, price not tieable to the 4-inch variant). They stay as they were until a full read.

Araku's Signature was checked specifically because its first variants read Rs 2,680: the 250 g pouch is Rs 670, so the card is right and the earlier figures were the 1 kg pouches.

**Milton tiffin settled on main's rule, 1 Jan 2027: the 600 ml three-piece at Rs 680.** The card's own blurb promised nothing about a compact two-tier lunch - it named size and material only - so the exception did not apply and the rule did: more capacity for less money inside the same line. The card now reads 3 x 600 ml at Rs 680, against Rs 954 for the 400 ml three-piece. Its proof still names the discontinued two-container 400 ml set at Rs 637 and says the line has re-cut its sizes. The distinct line had been left at "2 x 400 ml" by the earlier edit and is now correct.

**Sweep third pass, 1 Jan 2027: the maker stores that are not on Shopify.** The rest of the 28 and 29 Dec cards that live on a maker's own store or a single retailer were re-read through the store's own product record, seventy-four of them. Every price matched its card. Nothing was changed, so nothing needed a new proof line; the card dates stay as they were and this note is the record that the read happened.

Where the product record would not answer, the rendered page was read instead, and those confirmed too: Wakefit's sleeping pillow at Rs 846 in stock with 4.5 from 98,456 reviews, all three Decathlon cards (MH500 jacket Rs 7,999, NH500 raincoat Rs 2,499, MH500 Light 22 L pack Rs 4,999), Havells' Magnus switch module at Rs 53, SMK's Typhoon at Rs 5,200, Bellroy's Venture Ready Pack at Rs 23,995 on Tata Cliq, Curaprox's Be You paste at Rs 1,200, uppercase's Cargo cabin trolley at Rs 2,280, iHerb's Manuka Health at Rs 2,689.50, mothercare's Joie Pact Pro at Rs 26,999, Nizral at Rs 286.70, and the Philips Full Glow 18 W round at Rs 1,055 in stock in warm white and natural white.

One thing to know for future reads: on R for Rabbit's store the product record carries 7,522 for the Jack N Jill Grand Pro while the page a buyer sees prints 7,598, and the card's 7,598 is the page. The gap is exactly one per cent on both R for Rabbit cards, so the record's figure is the pre-discount one and the storefront is the price. The booster's storefront did not print a figure in this read, so it stands on the record's 1,582 against the card's 1,598 with that one case unconfirmed.

Eight could not be re-read and are named rather than skipped: Spaces Opulent bath towel (empty payload), haus & kinder Comfy Flip comforter (empty payload, and it answered CRAWL_NOT_FOUND on the first pass), SleepyCat Original Mattress and Duroflex Back Magic Pro Plus (product records truncated at the fetch limit), Architech Labs SwitchBot Curtain 3 (CRAWL_NOT_FOUND), Longchamp Le Pliage Xtra S (the page refuses a fetch), Karam's Frontier FT161 and Voltaren's gel on 1mg (both pages print no price in the fetched text). They stay as they were until a full read.

Still waiting: the 123 Flipkart and Amazon cards, which are not being pushed at while Flipkart rate-limits.

**Flipkart answered, 1 Jan 2027: first marketplace read, no card changed yet.** The marketplace cards had been waiting out a burst of rate limiting. Today Flipkart served every page asked for, so the eighty-two Flipkart and Amazon cards in the smaller groups were read through the rendered page rather than a fetch, taking the price, stock and rating from Flipkart's own product schema on the page. Forty matched their cards exactly, price for price.

Thirty came back with a different price and are flagged rather than changed on a single read, because two of them show why one read is not enough: Polycab's wire reads exactly double the card and RESONATE's RouterUPS reads a third of it, which is the shape of a variant or seller mismatch rather than a price move. The rest are ordinary drift, mostly upward, consistent with a sale ending: Surf Excel front load 250 to 255 and top load 710 to 735, Vim 435 to 440, Duracell 248 to 251, Portronics K9 Lite 772 to 799, V-Guard VG 50 1878 to 1916, Strauss bands 404 to 391, AGARO massager 2109 to 1840, Anveshan ghee 1336 to 1189, Farmley trail mix 698 to 599, Tata Tea Gold 719 to 675, Toffee Coffee 820 to 799, Rage Coffee 591 to 555, CRETO 216 to 192, Dr Morepen 779 to 799, Philips air fryer 4451 to 4430, Royal Canin 3282 to 3357, Freemans 100 to 93, Fevicol 180 to 178, Araldite 200 to 176, Bosch washer 29390 to 29990, Samsung semi-automatic 13590 to 16410, Faber Sydney 11780 to 11430, Philips induction 5748 to 5040, Mi Purifier 4 Lite 10999 to 12999, Philips AC3221 17999 to 17799, NATIVE M1 15999 to 15499, KENT Ace Plus 15599 to 14999, Havells Spikestar 523 to 469, Finish tablets 674 to 615. Tata Sampann's coriander reads Rs 1 and out of stock, which is a placeholder rather than a price. Each of these needs a second read before its card moves.

Nine could not be read and are named: Medela's Swing pump, Dyson's V8, AGARO's Supreme stick vacuum, Tineco's Floor ONE i5 and Boldfit's yoga strap carry no product schema on the rendered page, and three reads came back carrying the previous page's product - Kore's dumbbells, Sleepy Owl's cold brew and its decaf - which is a fault of the read, not a fact about the cards.

Still to read: the Flipkart and Amazon cards in the five groups whose data file is larger than a single fetch returns.

**Flipkart second read, 1 Jan 2027: 32 cards repriced, three held back.** Every flagged card was read again on its own listing. Thirty-five agreed with the first read. Two of those are not price moves and were held: Polycab's wire is still exactly double the card, and its card carries a broken buy link - the URL's product path is truncated to "/p/itm" with no item id, which is a card defect to fix on its own, so the price stays until the page can be read as the variant the card prices. Sleepy Owl's decaf reads the Rage Coffee page's rating count on both reads, which is a read fault rather than a fact, so it stays.

The other thirty-two are changed, each with its proof naming the old figure and the date it was read: Surf Excel front load 250 to 255 and top load 710 to 735, Vim 435 to 440, Finish tablets 674 to 615, Portronics K9 Lite 772 to 799, Havells Spikestar 523 to 469, V-Guard VG 50 1878 to 1916, RESONATE RouterUPS 4491 to 1899, Duracell AA 248 to 251, Envie charger 807 to 1313, Strauss bands 404 to 391, AGARO Galaxy 2109 to 1840, Anveshan ghee 1336 to 1189, Farmley trail mix 698 to 599, Tata Tea Gold 719 to 675, Toffee Coffee 820 to 799, Rage Coffee 591 to 555, CRETO 216 to 192, Dr Morepen 779 to 799, Philips air fryer 4451 to 4430, Royal Canin 3282 to 3357, Freemans 100 to 93, Fevicol 180 to 178, Araldite 200 to 176, Bosch washer 29390 to 29990, Samsung semi-automatic 13590 to 16410, Faber Sydney 11780 to 11430, Philips induction 5748 to 5040, Mi Purifier 4 Lite 10999 to 12999, Philips AC3221 17999 to 17799, NATIVE M1 15999 to 15499, KENT Ace Plus 15599 to 14999.

RESONATE's figure is the one to keep an eye on: the card had Rs 4,491 and both reads plus the visible buy box say Rs 1,899, which is the range these router backups actually sell in, so the old figure looks wrong rather than the new one. The variant name matches on both reads; the seller line does not render on that page in either read.

Tata Sampann's coriander keeps Rs 80, the last real price, and its proof now says the listing shows the 200 g pack out of stock at a placeholder Rs 1. The shelf has no stock field, so that is where it lives until main wants one on the card face.

Ratings were not touched this pass: the price is what moved, and a ratings count that has drifted is a separate change.

**Buy links repaired, 1 Jan 2027: two cards, Exide and Polycab.** A structural sweep of all 375 buy URLs found exactly two with the item id missing from a Flipkart product path - the Exide Star 12V 900VA inverter and the Polycab Optima Plus 1.5 sq mm wire - both stored as "/p/itm?pid=..." with no item id. Both now point at the real product path with the same pid. Exide's listing reads Rs 6,149, which is the card's figure, so nothing but the link changed. Polycab is the interesting one: with the repaired link the page reads Rs 7,498 for a product named 1.5 sq/mm Green 90 m Wire, the same variant the card prices at Rs 3,717, on two reads. Main's ruling was not to reprice Polycab, so the card keeps its figure and its proof records the Rs 7,498 reading and that the price is under review.

The RESONATE RouterUPS proof now also records the one unchecked thing about its Rs 1,899: the seller line does not render on that listing in either read.

No other buy URL on the shelf is malformed. The wider 404 sweep of all 375 links, as main asked, runs in the next pass rather than this one.

**Polycab repriced to Rs 7,498, 1 Jan 2027, on main's rule.** The rule now stands for the shelf: a card's price is what the buy link charges for the named variant, and an unverified low figure is worse than a verified high one, because the reader clicks and sees double. Rs 3,717 was defensible only while the page could not be read as that variant; with the repaired link it reads Rs 7,498 twice for the same 1.5 sq mm green 90 m wire. The card carries that figure with both reads in the proof and the old number named. At about Rs 83 a metre it no longer stands as a value pick, so a candidate for the branch is being read against the rest of the category and goes to main before the card changes again.

**Wire branch given two cards by grade, 1 Jan 2027: Havells HRFR as the value pick, Polycab FR-LF kept beside it.** Main's ruling: the branch's bar is standard house wire - HRFR or FR, 1.5 sq mm, 90 m, name brand - because that is what a home rewire buys. Havells LifeLine Plus S3 HRFR 1.5 sq mm 90 m red is carded as the pick at Rs 3,432 on Flipkart, about Rs 38 a metre, 4.3 from 6,825 ratings, read twice at the same figure. The Polycab Optima Plus FR-LF stays as a second card, labelled for the low-fume grade it is, at Rs 7,498 or about Rs 83 a metre, with the Havells named in its proof as the standard-grade value pick: the upgrade is a real choice, and showing that it costs 2.2 times as much is more useful than hiding it. Havells LifeShield at Rs 124 a metre is out entirely, dearer than the Polycab and no value by any reading.

Two traps are now written into both proofs rather than left in a message: the 90 m listings in the Polycab Primma and Optima Plus lines default to a 4 sq mm variant at Rs 8,200 to Rs 9,214, so the pid has to pin 1.5 sq mm or the price belongs to a different product; and the Rs 522 wire sold beside these is copper-clad aluminium, not copper, so it never enters the branch however cheap it reads. The branch object itself carries no text field, so the proofs are where a reader meets them.

Photograph is Havells' own box-and-coil shot from the listing the price comes from, 1173 by 980 after ingest, cropped by crop-photos.py and looked at.

**Sweep pass 6, 1 Jan 2027: the five larger groups, 19 repriced and 8 held.** The marketplace cards in bedroom-and-bedding, electronics, personal-care, travel-and-outdoor and furniture - 69 Flipkart cards and 5 Amazon ones - were read on the rendered page through Flipkart's product schema, then every card whose price differed was read a second time. Twenty-seven differed and all twenty-seven agreed across the two reads. Nineteen are changed, each with its proof naming the old figure: MacBook Air M5 136,990 to 139,990, Nothing Ear (a) 5,999 to 5,499, Sony WH-1000XM5 25,989 to 23,499, Sennheiser Momentum 4 26,590 to 27,990, Curaprox CS 5460 563 to 559, Colgate Kids 251 to 240, Nurpi tongue cleaner 238 to 228, Minimalist salicylic 249 to 236, Plum vitamin C 449 to 406, Chemist at Play vitamin C 569 to 519, Re'equil sunscreen 567 to 568, Fixderma sunscreen 404 to 395, Minimalist alpha arbutin 249 to 236, Livon serum 390 to 413, Beardo serum 230 to 261, Garnier colour 239 to 229, Philips MG3724 1,699 to 1,649, Nivea roll-on 161 to 174, Chemist at Play roll-on 359 to 309.

Eight are held, and the reason each one is held is the interesting part. Two pages are out of stock, where a printed figure is not a price: the Samsung Galaxy S25 reads Rs 91,499 against the card's Rs 63,999, and Oracura's OC450 Lite reads Rs 3,853 against Rs 3,660. Both stay as they are until the listing is buyable.

Six are pack-size mismatches rather than price moves, and repricing any of them would have written a different product's price onto the card: Sensodyne Repair & Protect is carded as a pack of 2 x 100 g and the page reads Rs 382 for a single tube against the card's Rs 599; Colgate Total Advance Health is a pack of 4 x 120 g and the page reads Rs 190; Colgate Strong Teeth is a pack of 2 x 200 g and the page reads Rs 650; Minimalist's 10% Niacinamide is carded at 20 ml and the page reads Rs 236, the 10 ml price, against the card's Rs 426; Gillette's Fusion razor page bundles a shaving foam the card does not price; and Colgate Visible White Purple reads Rs 250 against the card's Rs 172 on a page that prints no size at all. Each needs its variant pinned by pid or its card rewritten to the size the page actually sells, and that is a job for the next pass rather than a price edit tonight.

The five Amazon cards could not be read this way: Amazon prints no product schema, so they wait for a pass that reads the rendered page's own price block.

**Pack sizes pinned, 1 Jan 2027: three cards corrected and one replaced.** Main's rule: a card prices one sellable pack, the pack is named on the card, and the price is what the buy link charges for that pack.

Minimalist's 10% Niacinamide card was right and its link was wrong. The listing carries 10, 20, 30 and 60 ml as separate pids, the card's stored pid was the 10 ml one - which is where the Rs 236 reading came from - and the 20 ml pid reads Rs 426, the card's own figure. The link now pins the 20 ml pid and the price stands. This is the trap in its purest form: a correct card and a correct-looking page reading that disagreed because the pid pointed at a smaller pack.

Colgate Total Advance Health, carded as 4 x 120 g, reads Rs 723 on that pack's pid, up from Rs 383. The same listing sells 150 g and 300 g at about Rs 127 per 100 g, so the four-pack is the dearest per gram of the three and the card says so. Colgate Visible White Purple, 120 g, reads Rs 250, up from Rs 172, on a listing that also sells a 3 x 120 g pack at about Rs 142 per 100 g; the card names the single tube it prices.

Gillette's Fusion card is replaced rather than repriced. Its listing bundles a shaving foam with the razor, and a foam is not a variant of a razor, so the card now points at the bare Fusion 5 razor at Rs 536, 4.6 from 65 ratings, and claims no cartridge count because the bare listing prints none.

Two still held: Sensodyne Repair & Protect, carded as 2 x 100 g, has no pack variant on its listing and prints no size at all, so there is no honest card line to write until the pack is found; and Colgate Strong Teeth, carded as 2 x 200 g, reads Rs 650 on a listing with no pack variants, which is too dear for 200 g, so the size it sells is still unknown.

**Two held pack cards resolved, 1 Jan 2027, and the per-unit rule written into the Dental category.** Neither Sensodyne's 2 x 100 g nor Colgate's 2 x 200 g exists as a listing. One search pass each: the Sensodyne multipacks on the site are all Rapid Relief, and the only Strong Teeth multipacks are combos with toothbrushes. What both cards' own pages do print is "Pack of 2" in their product highlights, with no per-tube weight anywhere. So both cards are rewritten to the pack the page actually sells: Sensodyne Repair & Protect pack of 2 at Rs 382, down from Rs 599; Colgate Strong Teeth Calcium Boost pack of 2 at Rs 650, up from Rs 507. Each proof says what the page prints and what it does not, and neither card claims a weight the page withholds. A multipack claim with no listing behind it is neither buyable nor true, which is why they were not left held.

The Dental category blurb now carries the rule main set: where one listing sells several pack sizes, the card prices the best value per unit and names the pack it prices, and a card that knowingly prices the dearer pack per gram says so in its proof. The Colgate Total four-pack and the Visible White single tube already do that in their proofs, both naming the cheaper per-gram size on the same listing.

**404 sweep, 1 Jan 2027: all 376 buy links visited, one dead.** Every buy URL on the shelf was fetched, and the ones that did not answer were opened in the browser to tell a dead link from a fetch that was merely refused. 369 answered first time. Seven did not, and six of those are alive: Boldfit's strap, Toffee Coffee's instant, the Indus Valley kadai, Bosch's TrueMixx, AGARO's 30 L OTG and Colgate's Gentle Enamel brush all answered a rate limit or a timeout to the fetch and rendered their product page in the browser.

One is dead. The haus & kinder Comfy Flip comforter URL renders the shop's home page rather than the product, on top of answering CRAWL_NOT_FOUND to a fetch on every attempt since 31 Dec. That listing is gone rather than blocked, so the card needs either the comforter's current listing on the same shop or a replacement product - and that is a decision for main, not a link edit. The card stays as it is until he rules.

**Dead comforter link replaced, 1 Jan 2027.** The 404 sweep found one dead buy link in 376, the haus & kinder Comfy Flip comforter, whose address now lands on the shop's home page. Main's order was the same shop first, then a replacement, then drop the card - and never leave the dead URL in place. The same shop does still sell the Comfy Flip, at a new address, but not the product the card described: the 220 GSM comforter is gone and every comforter on the shop today is 95 or 150 GSM. So the card now prices what is actually for sale - the Comfy Flip Solid reversible comforter in double at Rs 1,399, single at Rs 1,099, both in stock, 95 GSM micro polyester over 120 GSM wadding, one comforter in the set - and its proof says plainly that the winter weight it used to price is no longer stocked. The proof's stray line about a king flat bedsheet at Rs 3,199, which belonged to a different card, is removed. Photograph is the maker's own 1000 px shot, cropped and looked at.

The branch still holds one card, and it is now a light comforter rather than a winter one. Whether it should gain a heavier alternative is a depth question for main, not something to settle by re-cardting a discontinued product.

**Winter comforter carded, 1 Jan 2027: Wakefit 220 GSM double at Rs 1,850.** Main asked for a heavier card in quilts-and-comforters - a branch holding only a 95 GSM quilt does not answer a Delhi January - with the same bar as the rest of the branch and no return to haus & kinder, who no longer stock a winter weight.

Wakefit's own store prints every figure the bar asks for: 220 GSM siliconised microfiber filling, micro peach finished shell, double 100 x 90 in, reversible and all-season, Rs 1,850 against a printed MRP of Rs 2,401, in stock, 4.4 from 20,397 ratings on the page that carries the price. That rating is a buyer record rather than a test and the card says so. Photograph is Wakefit's own overhead shot at 2000 px, cropped and looked at.

It goes first in the branch as the winter answer, with the haus & kinder 95 GSM card kept beside it and labelled as the light one for an air-conditioned room: Rs 451 more buys 125 GSM more fill. Main said one card is enough and that this is a pick rather than a catalogue, so nothing else was added.
