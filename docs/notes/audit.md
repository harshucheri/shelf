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
