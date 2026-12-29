# New categories, in the order main set

The rule for all ten: if the first branch cannot be carded from a maker who prints the deciding figure in one pass, park the category and move to the next. Do not fill a new category with the best of a bad set.

| # | category | group | first branch | deciding figure | status |
| --- | --- | --- | --- | --- | --- |
| 1 | Bulbs | lighting and decor | 9 W LED, B22 and E27 | lumens and colour temperature | researched, awaiting a page read |
| 2 | Kitchen wrap and foil | kitchen | aluminium foil | micron and oven rating | researched, awaiting a page read |
| 3 | Bath linen | bedroom and bedding | bath towels | GSM | not started |
| 4 | Writing and paper | desk and stationery | gel pens | tip size and ink | not started |
| 5 | Kitchen textiles | kitchen | oven mitts | heat rating | not started |
| 6 | Adhesives, tapes and sealants | tools and hardware | cyanoacrylate | gap fill and cure time | not started |
| 7 | Clothes care | cleaning and laundry | drying racks | load and footprint | not started |
| 8 | Home pest control | new group or home air and water | mosquito repellent | active ingredient and percentage | not started |
| 9 | Locks and door hardware | tools and hardware | mortice locks | cylinder grade | not started |
| 10 | Pet health | pets | flea and tick spot-on | active ingredient and weight band | not started |

## What is verified so far

**Bulbs.** Three maker stores checked without a browser and none prints lumens in its product record: Philips' record is empty and its spec table is script-rendered (needs a page read), Crompton's 9 W E27 Dynaray record is marketing prose with no lumen figure, Bajaj's records carry a title and a price only. The Flipkart aisle does print the sample: EVEREADY 9 W B22 pack of 10 at 4.2 from 78,468 ratings, Syska 9 W at 4.2, both at Rs 420 for ten. The deciding figure still needs one rendered page.

**Foil.** HOMEFOIL's own store sells ALU ALU 18 m at Rs 301 with the record printing 11 micron, 18 metres, aluminium, microwaveable: no. That is the deciding figure, printed at the maker. Its rating count is unverified - the page needs a read. Flipkart's foil aisle is house labels (AAYAR, WrapAll, Kitchenmate) with micron in the title and counts in the hundreds at best, so the maker route is the one to use.

**Frame check.** Both candidates have a usable frame: the EVEREADY pack shot is ten bulbs and boxes on white at 1500 px, and ALU ALU's is the pack with a drawn sheet on white. Both seen, both usable.

## 4. Writing and paper — CARDED (one pick), 29 Dec 2026

Branch `fine-point-pens` under `writing-and-paper` in `desk-and-stationery.json`.
Gate: a pen with its tip size printed by the maker, in a stated pack size, with a real sample.

- **Carded: Pilot Hi-Tecpoint 05, 0.5 mm, pack of 6, Rs 358, 4.4 from 160 ratings on Flipkart.**
  Tip size is printed on the barrel in the maker's own photograph and in the listing title, which
  also names it a roller ball rather than a gel pen.
- **Held out: Reynolds Jiffy (Blue), pack of 50, Rs 369, 4.2 from 6,473 ratings** on
  `flipkart.com/reynolds-jiffy-gel-pen-blue/p/itmbcf5dd9489160`. Neither the listing nor its own
  jar photograph prints a tip size, so it fails the gate as written. Re-check if a Reynolds page
  or an expanded retailer spec table states 0.5 mm.
- **Held out: Classmate Octane Gel Pen, pack of 25, Rs 187, 4.3 from 21,302 ratings.** No tip size
  printed on the page at all. 21,302 is also large enough to suspect a shared counter.
- Maker routes tried: pentel.co.in products.json works but records are title and price only;
  lincpen.com, unibox/uniball.co.in, camlin, domsindia.com and luxorpen.com expose no products.json.
- Next route for a second pick: a maker whose page states the tip size (Pentel's Energel 8-piece set
  at Rs 320 is a candidate once a page prints 0.5 mm), or an expanded retailer spec table.
- **Gate rewritten, 29 Dec 2026 (parent's instruction):** the tip-size requirement selected the one
  brand that prints a number on its barrel rather than selecting better pens, since no Indian pen
  maker prints a tip size in anything a person can read. The branch gate is now ink type, pack size,
  refill or not, and tip size where the maker gives it, with a real sample behind it.
  Reynolds Jiffy (Blue) pack of 50, Rs 369, 4.2 from 6,473 ratings, carded under the new gate with
  the tip size stated as not printed.

### Ball-point branch added, 29 Dec 2026

`ball-points` under `writing-and-paper`. A gel pen and a ball pen are different jobs, and the pen
aisle is sold on composite listings, which is why the same makers have no honest gel-pen photograph.

- **DOMS Proxima Ball Pen (Blue), jar of 50, Rs 267, 4.2 from 4,335 ratings** on
  `flipkart.com/doms-proxima-ball-pen-blue/p/itm5878dbf135b59`. Frame is the maker's own jar
  photograph on white: label prints 50 N, blue ticked as the ink colour, MRP Rs 250 at Rs 5 a pen.
  No tip size printed. A second DOMS listing of the same jar reads 4.2 from 94 ratings at Rs 261 -
  the two listings disagree, so the card uses the 4,335 one and claims nothing about the other.

### Classmate Octane: counts that disagree, 29 Dec 2026

Two live listings for the same 25-pack of blue Classmate Octane pens read **21,302 ratings** and
**7,310 ratings**. A reader comparing them would conclude one is three times more popular. Neither
is this pen's own count. If a Classmate is ever carded, the card says the two listings disagree and
neither count is claimed. Held for now on the photograph: every frame on both listings is a
composed advert, and two of the three show pens the listing does not sell (blue and black in one,
the neon jar in another).

## 5. Kitchen textiles — PARKED, 29 Dec 2026

The first branch is oven mitts, and the deciding figure is a heat rating. No maker in India prints
one in anything a person can read:

- Wonderchef's Chestnut oven mitt record on `wonderchef.com` prints no heat figure and is marked
  unavailable. Its `products.json` route does not answer.
- The Better Home sells Kuber Industries mitts (`thebetterhome.com`, Shopify, records readable) with
  no heat figure, and they are cleaning mitts rather than oven mitts.
- Spaces has no mitts, aprons or kitchen towels at all (its suggest route returns only bath and hand
  linen).
- Bombay Dyeing, Welspun and Trident expose no product records.
- The Flipkart aisle for oven mitts is unbranded marketplace stock (COINFINITIVE, Devi, Newsparsh,
  Bakers Cutlery) with no maker and no printed figure. The kitchen linen aisle is the same, sold as
  "Cotton Kitchen Linen Set" by OASIS, CRAZYWEAVES and similar.

Parked on a market fact, not a listing fact, so it stays parked until the market changes. Retry route
if it does: a retailer spec table that has been expanded, or a photograph of the pack printing the
heat figure in degrees - the same route that is open for bulbs.

## 6. Adhesives — CARDED (one pick), 29 Dec 2026

Category `adhesives` under tools-and-hardware, branch `wood-adhesive`.

- **Carded: Fevicol SH woodworking adhesive, 500 g, Rs 180, 4.4 from 6,131 ratings on Flipkart.**
  Pidilite's own technical data sheet for Fevicol SH prints coverage of 45 to 50 sq ft per kg at
  150 g per sq m, pH 4 to 6, viscosity 200 to 300 poise and a 24-hour press time with clamps
  releasable after 2 to 3 hours. The label in the maker's photograph prints Net Quantity 500 g.
- **Held out: Araldite Standard and Klear 5 epoxy.** Pidilite's Araldite brochure prints a bond
  strength of 120 kg/sq cm for Standard and 112 kg/cm2 on metals, which is the figure this branch
  wants, but the Flipkart listings read 4.0 from 744 ratings, 3.9 from 92 and 4.0 from 28 - all
  under the door. Re-check when a listing carries a real sample.
- Araldite's own site lists product pages in its sitemap that return 404 to a fetch, so the
  brochure PDF was the route to its printed figures.

## Oral care — TOOTHPASTE CARDED, 29 Dec 2026

New category `oral-care` under personal care, branch `toothpaste`.

- **Carded: Curaprox Be You, 60 ml, Rs 1,200 on curaprox.in.** The maker's Swiss page prints
  fluoride value 950 and RDA 50.0, SLS-free, with sodium monofluorophosphate and a silica-led
  abrasive system including nano hydroxyapatite and calcium carbonate. The Indian store's
  ingredient list matches the Swiss one line for line, so the figures transfer with that check
  and the card says where they came from.
- **Refused transfer: Colgate Total.** The UK page prints "Contains: Stannous Fluoride and Sodium
  Fluoride. Total Fluoride content: 1450 ppm", but the Indian product is Dual Zinc plus Arginine
  with sodium fluoride and zinc citrate - a different formulation, so the 1450 figure belongs to a
  different tube and was not moved onto an Indian card.
- **Measured on the Indian shelf:** Colgate Strong Teeth prints "1000 ppm max. of available
  fluoride when packed"; Sensodyne Repair & Protect India is listed as sodium fluoride 927 ppm.
- **Literature:** Sebastian et al., J Clin Diagn Res 2015;9(10):ZC09-ZC12, measured total and free
  fluoride across Indian brands and found calcium-abrasive pastes carrying 15 to 50 per cent less
  free available fluoride, with silica-abrasive sodium fluoride pastes keeping almost all of it.
- The branch line says what the practical answer is: what is on sale here prints 950 to 1000, the
  band caries prevention turns on is 1350 to 1500, and the only pastes above it are the 5000 ppm
  ones a dentist directs.

### Oral care: the fluoride band, corrected 29 Dec 2026

- The band is not 1350 to 1500 as a universal bar. Delivering Better Oral Health, chapter 9 (updated
  September 2025): 1,000 ppm or above prevents caries on moderate-to-high-certainty evidence, and
  1,350 to 1,500 is advocated for higher-risk patients and from age 7. UK over-the-counter ceiling is
  1,500; higher strengths are prescription.
- India caps it by law: Cosmetics Rules 2020, rule 38(i), G.S.R. 763(E), 15 December 2020 - fluoride
  in toothpaste shall not be more than 1000 ppm. So the higher tier is not absent by accident.
- Safety, once: EFSA's 2025 tolerable daily intake is 3.3 mg for adults and children over 8 (2 mg for
  4-8, 1.6 mg for 1-3, 1 mg under 1), carried by the NHS Specialist Pharmacy Service. A gram of
  1450 ppm paste carries 1.45 mg, most of it spat out.
- **Shuunnya Care, held out and disqualified.** Its page advertises four NABL reports; the only report
  link downloads a one-page file reading "mock 3rd-party quality report (for testing)". The 995.4 ppm
  and RDA 68 claims have nothing behind them. See the third-party-test rule in shelf-rules.md.
- **Carded: STIM Spark Everyday Whitening, 100 g, Rs 199 on stim.in.** Carton prints "Contains maximum
  1000ppm of available Fluoride when packed", sodium fluoride with hydrated silica and tetrasodium
  pyrophosphate, no RDA printed. Brand is Global Dent Aids Pvt Ltd, Delhi, in oral care since 1965.
  Buyer base is thin and the card says so.
- **Carded as the gentle option: Curaprox Be You, 60 ml, Rs 1,200 on curaprox.in.** 950 ppm, RDA 50.0,
  SLS-free, silica-led base; figures from the maker's Swiss page with the Indian ingredient list
  matched to it.

### Oral care: electric toothbrushes, 29 Dec 2026

Branch `electric` under oral-care. Gate: a printed oscillation or pulsation frequency, priced with its
heads so the cost per year is on the card.

- **Philips Sonicare ProtectiveClean 4300 (HX6807), Rs 5,144 on 1mg.** Frequency printed in Philips'
  own specification sheet for the HX6807: 31,000 brush-head vibrations per minute. Heads are the C2
  HX9022/10 at Rs 1,220 each on 1mg, and Philips states a 3-month interval - about Rs 4,880 a year,
  close to the price of the handle.
- **Oral-B iO9, Rs 10,898 on Flipkart (4.4 from 9 ratings; Oral-B India's own site shows 4.3 from
  834 reviews).** Prints no frequency anywhere - the product page and the user manual both describe
  oscillating-rotating movement with micro-vibrations and give no number. Heads are the iO Ultimate
  Clean at Rs 952 for two (rated 3.6 from 137 ratings), about Rs 1,904 a year.
- Evidence layer: Cochrane review, powered versus manual toothbrushing, CD002281, 2014, 56 trials -
  oscillating-rotating brushes remove more plaque and reduce gingivitis more than manual in the short
  term, with the effect smaller in longer studies.
- The branch line carries the head-cost argument, because that is the number nobody prints.

### Mattresses, 29 Dec 2026

Gate: the layer stack with thicknesses, the foam density in kg/m3 for every layer, coil count and gauge where
printed, the trial and return terms, and the warranty quoted from the policy rather than the badge.

What the market actually prints:
- **Density is mostly unpublished.** Across SleepyCat, Wakefit, Duroflex and The Sleep Company, the only
  per-product density figure found is Wakefit's own durability guide naming 72 kg/m3 for the high-density base
  foam of its orthopaedic memory foam mattress. SleepyCat prints every layer thickness and no density. Duroflex
  prints "high density bonded foam" with no number. The Sleep Company prints all five layer thicknesses and no
  density. Every card now carries a density row that says which figure is printed and which is missing.
- **Layer thicknesses are printed by two makers**: SleepyCat (1 in memory foam, 1 in transition, 2 to 8 in base)
  and The Sleep Company (1 in SmartGRID, 2 in ortho grid, 0.25 in felt, 4 in pocket spring, 0.5 in HR foam,
  which adds to 7.75 in against a stated 8).
- **No spring maker prints a coil count or a wire gauge.** The Sleep Company names the steel and the coil depth;
  Wakefit names the spring type. Neither count nor gauge appears anywhere.

Two card errors this pass found and fixed:
- **Wakefit's ten-year warranty covers the mattress foam.** Its policy names foam as the covered component and
  excludes the cover, zipper and runner. The pocket-spring card had been carrying "10 years on the spring unit",
  which the policy does not support. The policy also limits replacement to the first year and pays a pro-rated
  refund after it, so "ten years" is one year of replacement and nine of partial refund.
- **SleepyCat's 100-night trial does not apply to marketplace orders.** Its refunds page lists Flipkart, Amazon
  and quick-commerce orders as outside the trial. The two SleepyCat cards on Flipkart had been repeating the
  trial headline. They now say there is no trial and, for the latex card, point to the maker's own site if the
  trial matters more than the price.
- **Duroflex's own documents disagree**: the product page states a 15-year warranty, the warranty policy runs
  1 to 10 years by product, limits failure to sagging of the core, and excludes dips under 1 in on mattresses up
  to 5 in thick. The card carries the policy and says the two disagree.

Warranty shapes across the four makers, all read 29 Dec 2026:
- SleepyCat: 10 years, sagging over 2.54 cm covered, year one free repair or replacement, pro-rated credit after.
- Wakefit: 10 years on the foam, sagging over 1 in covered, replacement only in year one, pro-rated refund after.
- The Sleep Company: 10-year limited, sagging over 1 in covered, credit schedule capped at 90 per cent.
- Duroflex: 1 to 10 years by product, core sagging only, dips under 1 in excluded, pro-rated after year one.

The Sleep Company's page carries a "Recommended by Doctors at AIHA" badge and calls the mattress AIHA certified.
No report behind it is published on the page, so the card does not repeat it.

### Mattress toppers, 29 Dec 2026

Same gate as mattresses, applied to the three topper cards:
- **SleepyCat latex topper prints 1.5 in (3.81 cm), a 1-year warranty and a 7-day trial.** Not the 100 nights
  the maker advertises on mattresses. Its mattress returns page states in terms that the policy "is not
  applicable on products other than SleepyCat mattresses (such as pillows, bedding...)". The trial trap again,
  inside one maker's own catalogue.
- **SleepyCat microfiber topper prints a 2 in height, virgin microfiber, baffle box stitching and elastic straps
  to a 10 in mattress, and prints no warranty and no trial at all.** The card says that, because the contrast
  with the latex topper's year and seven days is the maker's own statement of how long it expects the filling to last.
- **Duroflex memory foam topper prints 2 in and no density**, with a 1-year conditional warranty whose policy
  sections exclude softening and settling of thickness. Sold on Amazon, so returns are Amazon terms; no topper
  trial is advertised.
- No topper prints a foam or latex density. Every card carries a density row saying so.

### Standing shelf rules added 29 Dec 2026 (from main)
1. **Marketplace trial trap.** Where a maker advertises a trial, return window or guarantee, check whether it
   applies to the channel the product is sold on, and put the answer on the card. SleepyCat excludes Flipkart,
   Amazon and quick commerce from its 100 nights; the topper has its own 7 days.
2. **Warranty from the policy, not the product page.** State which components are covered and what the remedy
   is in each year. Ten years that means one year of replacement is a different product from ten years of
   replacement.
3. **Conflicting maker documents: carry the stricter one and say they disagree.** Duroflex's 15-year product
   page against its 1-to-10-year policy is the model.
4. **Expired certification is not a current fact.** The Sleep Company's AIHA badge has a dated record running
   November 2022 to October 2024 in a government tender document, and no published report. Do not re-add it
   without one.

### Honey, first pass 29 Dec 2026

Gate: a Manuka carries a UMF licence number the association lists; every other jar says whether the maker publishes
an NMR or C4 result, from which laboratory; floral source needs a named region and season.

- **Manuka Health Raw Manuka Honey UMF 10+ / MGO 263+.** Checked against the UMF Honey Association brand directory
  on 29 Dec 2026: the association lists **Manuka Health under licence 1074**, for Manuka Health New Zealand Limited,
  and states that every batch sold under the mark is independently tested by the association. The card carries the
  licence number and the conversion (UMF 10+ is MGO 263+, one grade on two scales, not two products).
  The directory is a GET form: `https://www.umf.org.nz/certified-brands/?s=<brand>#brands` returns the matching
  brands with their licence numbers. That URL is the fast way to check any manuka brand.
- **DADEV raw forest honey.** The maker trust page says every batch is NMR tested "at advanced international
  testing facilities in Germany". It names no laboratory and publishes no batch report, and the product page
  publishes none either. The card says exactly that rather than calling the honey verified. FSSAI licensing is
  not a substitute: the CSE 2020 investigation found 77 per cent of the honey it bought on the Indian market
  adulterated despite licences.

Still to do in this category: single-origin floral and infused are empty branches. Candidates with the right
evidence so far, all needing a review count checked before they card:
- Shuddhta Litchi Blossom Honey: monofloral litchi, region named (Bihar and West Bengal), NMR claimed per batch,
  50 g Rs 74 / 250 g Rs 299 / 500 g Rs 515 / 1 kg Rs 949. No laboratory named, no report published.
- Indigenous Honey Raw Jamun Blossom, 530 g Rs 779: Maharashtra forest, harvest named as March and April (the only
  jar found that names both region and season), unheated, "lab tested every batch", report on request only.
- Indigenous Honey with Turmeric, 530 g Rs 779: raw multiflora plus certified organic turmeric powder, NMR tested,
  NPOP organic, report on request.
- Honey Twigs ginger infused, Rs 325: infusion is real ginger, but the page prints no jar weight, so the price
  cannot be turned into a per-100 g figure yet.

### Honey, second half 29 Dec 2026

- **Shuddhta Organic Litchi Blossom Honey carded** in single-origin floral. Monofloral litchi, region named
  (Bihar and West Bengal), raw and cold-filtered, NMR claimed on every batch with no laboratory named and no
  report published, moisture not printed. Rs 515 for 500 g, 4.8 from 59 reviews on the maker's own store.
  Several of those reviews repeat the same sentence about the flavour, so the sample is small and the card says so.
- **Indigenous Honey Raw Jamun Blossom held, not carded.** It was the best single-origin candidate on paper:
  Maharashtra forest, harvest named as March and April, which is the only jar found that names region and season
  both. It is held because one of its 18 published reviews is a machine-written review pasted in whole, including
  the model's closing line offering to make the review "more specific, realistic, and impactful". A store that
  publishes that as a customer review has not earned a rating on a shelf card. Revisit only if the reviews change
  or a marketplace listing carries a real buyer base.
- Honey Twigs still cannot card: its page prints no jar weight, and a price with no weight is not a price.
- No maker in the category prints moisture. Above 18 per cent honey ferments, which is why it is the number to
  print, and why the category line will say nobody prints it.

### Review-integrity rule (added 29 Dec 2026, from main)
A store that publishes a machine-written review in its own review list has no buyer base to measure, and the card
says that rather than carrying a rating from it. The tells: a review that ends with the model offering to make the
review more specific or realistic, a review that addresses the reader rather than describing a purchase, or the
same sentence repeated across different reviewer names. Held case: Indigenous Honey Raw Jamun Blossom, whose 18
reviews include a pasted chatbot answer complete with its closing offer to "make it more specific, realistic, and
impactful". It stays held until a seller with a real review list carries the same jar, and the infused branch cards
from a marketplace listing with an independent count rather than from that store.

### Perfume gate (from main, 29 Dec 2026)
Built from the few facts that are printed rather than felt:
1. **Concentration, printed by the house.** EDP, EDT and parfum are concentration bands; a maker who will not say
   which is selling an impression. Where the house prints the percentage, print it.
2. **The house's own note pyramid**, quoted from the house, not a retailer or a reviewer.
3. **Price per millilitre, always.** Bottle sizes are chosen to make that comparison hard.
4. **Authorised distribution in India.** Grey-market and counterfeit fragrance is the norm, so a genuine bottle
   from an unauthorised seller is not a good price. Card the authorised channel and say what it is.
5. **The expected lead finding: a discovery set or decants beat a bottle.** Fragrance cannot be judged from a
   description, a house discovery set costs a fraction of a bottle and is sold authorised, so if a house sells one
   in India that card goes first, ahead of any single bottle.
Not gate facts: longevity and projection (they vary by skin and batch, and a card promising eight hours is
guessing). Worth a row where printed: reformulation date or batch code scheme, because a reformulated fragrance is
a different product from the one the reviews describe.

### Breast pumps, 29 Dec 2026: the Philips card came off, Medela replaces it

Gate rewritten to the facts the market prints: a pump that prints the vacuum it pulls in mmHg and the cycles it
runs at, and says whether it is single or double and how it is powered.

- **Philips Avent SCF323/11 removed.** Its own spec sheet prints a closed expression system but no vacuum and no
  cycle rate, and no buyer count exists for it on the maker's store, Flipkart or 1mg. Under the below-bar rule that
  is neither a sample nor a figure, so it cannot stay on the shelf. On Flipkart the Avent electric pumps that do
  have counts rate 4.0 from 197, 3.8 from 34 and 3.7 from 51, all under the bar.
- **Medela Swing carded.** Rs 8,999, 4.3 from 21 ratings on Flipkart. Medela's FDA 510(k) summary **K053052**
  prints the deciding numbers: "vacuum levels from 0 to 250 mmHg, with cycling rates up to 130 cpm". That filing is
  where a pump's real specification lives when the marketing page prints none.
- Neither maker prints the words closed or open. The Swing manual shows tubing, a valve head and a valve membrane,
  and the card describes that rather than converting it into a label.

### Luggage, first pass 29 Dec 2026

Gate: printed dimensions including wheels and handles, printed capacity in litres, and the warranty quoted by
component. The cabin branch adds the airline test.

- **IndiGo cabin allowance read at source (goindigo.in):** 55 x 35 x 25 cm, sum not over 115 cm, one piece up to
  7 kg, and the dimension includes handles and wheels. That last clause is what makes most "cabin" bags a gamble.
- **uppercase Cargo cabin, Rs 2,280:** 25 x 36.5 x 52 cm, 47 litres, 2.26 kg. Fits with 1.5 cm spare on the sum.
  Warranty 2000 days; the policy ships wheels, handles, telescopic handle and lock as parts, replaces shell cracks
  in India and repairs zips in India only.
- **Mokobara Transit Cabin, Rs 6,999:** 54 x 37.5 x 23.5 cm, 40 litres, 3.23 kg, Makrolon polycarbonate. Sums to
  exactly 115 cm, so it fits with no margin. Warranty is 3 years on the Transit series (6 years on the main line),
  and the policy names wheels, zips, handles, nylon compression pads and shell cracks, with parts shipped.
- **Mokobara The Cabin is the cautionary case:** 37 x 22.8 x 57.8 cm and 41 litres, which is 2.8 cm over IndiGo's
  55 cm maximum and 2.6 cm over the 115 cm sum, while being sold as a cabin bag. Not carded.
- **American Tourister Circurity 68 cm:** 45 x 68 x 27 cm, 4.75 kg, no litre capacity printed; 3-year Samsonite
  global warranty, defects only, repair or replace at a service centre, capped at the product value.
- The AT Hemis and Kamiliant Ather cabin cards print "55 cm" as a case height and no overall dimension, so the
  IndiGo test cannot be run on them from the page, and both cards now say that instead of implying a fit.

### Fragrance, opened 29 Dec 2026

New category in personal-care.json with two branches: discovery-sets (carded) and full bottles (open, empty).

- **NEESH Discovery Set carded**, Rs 2,950 for 13 vials of 2 ml, 26 ml in total, which is Rs 113 a millilitre.
  Extrait de parfum at over 20 per cent oil, aged six months, printed by the house; all 13 fragrances named with
  their note families; sold on the house's own store, which is the authorised channel by definition. The store
  review widget shows 115 reviews, 79 five-star and 36 four-star, averaging 4.7, reported rather than used as the
  gate because this is a sampling set.
- **Tom Ford Signature Discovery Set (Nykaa, Rs 3,350 for six 1.5 ml eau de parfums, Rs 372 a millilitre) not
  carded.** The price and the composition are fine, but the channel is unverified: Nykaa's published authenticity
  certificate wall lists eight brands (Glamglow, Laneige, Bioderma, Wella, Huda, L'Oreal, Smashbox, HUL) and Tom
  Ford is not among them, and no house authorisation document was found for it in India. A retailer's promise of
  authenticity is not a house authorisation.
- Full bottles stay empty until a house either sells here itself or names the retailer it authorises, because
  grey-market and counterfeit fragrance is the norm in this market rather than the exception.

### Clothes care: detergents to the printed dose, 29 Dec 2026

The gate was written weeks ago and is now answered: a detergent that prints a dose so price becomes cost per wash,
and where no active percentage is printed the card says so in one line rather than guessing.

- **Surf Excel's own dose guide** prints the numbers: front-load liquid and top-load liquid both take 1 cap, about
  60 g, for a regular load, and 1.5 cap, about 90 g, for a large or heavily soiled load. The Express liquid takes
  1 cap, about 40 ml. Note the maker prints a *liquid* cap in grams, so washes per pack assumes roughly 1 g per ml
  and the cards say "about".
- **Cost per wash:** the front-load 1 litre at Rs 250 is about 16 washes, so about Rs 15 a wash. The top-load 5 kg
  pouch at Rs 710 is about 83 washes, so about Rs 9 a wash. That ratio, not the shelf price, is the argument.
- **No surfactant percentage is printed** for any of them, and every card says so in one line. HUL prints "98%
  biodegradable surfactants", which is a biodegradability claim, not an active content figure.
- **Bars cannot be costed per wash:** a bar is rubbed on the fabric, so there is no dose to divide. The Tide card
  says that instead of inventing one.

### Cleaning tools, 29 Dec 2026: the wiper gate rewritten to what makers print

- **Gate change:** the wiper gate asked for "blade material and the width". No maker prints either: 3M's own page
  for the Dual Blade Squeegee prints two blades, that the blade is moulded to the handle, and an ergonomic handle,
  and nothing about material or width. So the gate now asks for a doubled blade, the maker's statement of whether
  the head can be replaced, and a handle that does not bend. That is the durability fact, and it is printed.
- **Carded: Scotch-Brite Dual Blade kitchen squeegee, Rs 425, 4.6 from 98 ratings.** Two blades moulded into the
  handle, Replaceable Head: No and Adjustable Handle: No on the listing spec table. Because the blade is moulded in,
  the whole squeegee is the consumable, so Rs 425 is the replacement cost rather than a head price, and the card
  says so. That is the same consumable logic as the electric brush heads, applied where the head cannot be swapped.
- Brushes, gloves and brooms stay empty: none of the sellers prints the bristle material, the glove cuff and seam,
  or a screw-on handle, and the buyer counts sit at 4.0 to 4.1.

### Dishwash, 29 Dec 2026

- **Vim Dishwash Core gel, 3 L pouch, Rs 435, 4.4 from 4,451.** Dose from the product directions: one teaspoon, about
  5 ml, in a bowl of water. That makes the pouch about 600 washes, about **Rs 0.73 a wash**, the cheapest per wash in
  the category. Flipkart also prints the unit price, Rs 14 per 100 ml for the 3 L against Rs 18 for the 2 L. The
  pouch front prints the volume and the "100+ odours & grease gone in 1 wash" claim, and prints no dose and no
  surfactant percentage, and the card says so.
- **Bars stay empty.** Vim 100 g at Rs 10 is rated 4.2 from 5,902 ratings, Rs 100 a kilo, and it is the cheapest way
  to wash a dish. It cannot card: a bar is rubbed on the plate so there is no printed dose and no cost per wash, and
  the listing frames for it are the tub pack and a composed "power of 100 lemons" advert, not a photograph of the bar
  being sold. The branch fills when a listing shows the bar and a maker prints how many washes a bar gives.

### Coffee, opened properly 29 Dec 2026: the deciding fact is the roast date

Gate for every coffee branch: **a roast date printed by the roaster**, with the estate or farm, the process, the
varietal where printed, the roast level against the brew method, and a price per 100 g so a 200 g and a 250 g bag
compare. The roast date decides because freshness is the largest single factor and it is a printed fact, not a claim.

What the product records print, read 29 Dec 2026 (no browser needed - every roaster here is Shopify, so `<url>.json`
returns the full record):

- **Blue Tokai, Attikan Estate, 250 g Rs 700** (Rs 280 a 100 g): estate named, no process or varietal in the record.
- **Devan's, Monsooned Malabar Arabica AA, 250 g Rs 550** (Rs 220): grade named, grind options per method, no estate.
- **Subko, VLGE Paderu Lot SV09, 250 g Rs 895** (Rs 358): process (Gurram hand washed), varietal (SLN 9), altitude
  935 MASL, Agtron 60 - the roast-level instrument figure rather than a word.
- **Third Wave, Chikmagalur, 250 g Rs 665** (Rs 266): region only, no process, no varietal.
- **Araku Signature**, Rs 2,680 as four 250 g pouches (Rs 268 a 100 g): blend, grind options.
- **Grey Soul, Shevaroys Washed, 200 g Rs 799** (Rs 399.50): the most complete printed record found - roast level
  with a 9 minute roast time and controlled airflow, mechanically washed with stream water and a 48 h soak,
  varietal SLN 9 and Catimor, altitude 1400 MSL, estate named (PKC Kudiraipanjan, Shevaroys hills), tasting notes
  and a BRIX figure.
- **Kapikottai, Kilpauk Standard, 250 g Rs 650** (Rs 260): grinder named at checkout, no process in the record.
- **Bombay Island, Bynemara Estate, 250 g Rs 600** (Rs 240; 500 g Rs 1,140): estate named, no process in the record.

**Not one of them prints a roast date in its product record.** So no card can lead the branch on the deciding fact
yet, and the branch must not pretend otherwise. Two routes left, in this order: a roaster that prints one (Siolim,
Caarabi - whose product record 404s and needs a browser - and Roastery Coffee House are unchecked properly), or the
branch says plainly that none of the twelve does, with the pick resting on process, varietal and altitude, and says
which of those it used instead. Grey Soul is the current leader on printed facts, at Rs 399.50 a 100 g.

### Bags and purses, opened 29 Dec 2026 (field research only, nothing carded)

Harsh asked for this by name and put it ahead of the rest. Started on the same bar as every other
category: establish what the category is for and what decides a good one, then sweep, then card.

The field, from the printed records read so far: **the leather grade the maker prints** (full grain,
vegetable tanned and unsealed, versus corrected grain or bonded, which is the same word "leather" over a
split), **the hardware metal** (solid brass against plated), **the stitching and fittings warranty in
months**, and **the measurements in centimetres**. Where a bag is not leather, the fabric weight and the
zipper brand are the equivalent printed facts.

What the records print, read 29 Dec 2026 (every store below is Shopify, so `<product url>.json` returns
the whole record - no browser needed):

- **Craft & Glory Alyssa tote, Rs 10,990:** full-grain pull-up leather from an LWG gold-rated tannery, 100%
  solid brass hardware, YKK zippers, hand-set copper rivets, 13.5 x 12 x 6 inches with a 13-inch laptop
  sleeve. Warranty is 24 months and it names what it covers: leather structural failure, hardware (rivets,
  buckles, eyelets, zippers) and stitching failures. That is the most complete printed record found today.
- **Carmanyaa Mihira tote, Rs 8,699:** vegetable-tanned full-grain leather, deliberately unsealed so it
  patinas, solid brass fittings and zipper puller, cotton lining, 40 cm at the top and 30 cm at the base x
  28 cm high x 15 cm deep, 24 cm handle drop. No warranty printed on the store page read.
- **Hidesign Moon 04 tote, Rs 9,796.50:** vegetable-tanned leather "tanned with natural seeds and barks",
  solid brass fitting on the leather tab, fits a 15-inch laptop, back slip pocket. The store page does not
  print full grain as a grade, and no warranty is printed on the product page or the refund policy read.
  Hidesign is the oldest leather house of the three, which is why it is on the list at all.
- **Eleven Theory Daily Dash, Rs 9,990:** not leather, and it is here as the control. 1680D Cordura
  ballistic nylon, YKK Racquet Coil zippers, 24 litres measured usable, 48 x 32 x 20 cm, 1.28 kg, a
  suspended laptop sleeve with a one-inch raised false bottom, lifetime warranty that registers itself when
  the bag is bought. Every fact printed, nothing left to a photograph.

What is still to do before anything is carded: a wider sweep (the premium end of the leather houses sold in
India, plus the specialist luggage makers), a recorded reason for every reject, the branch structure decided
from what the sweep finds rather than guessed now, and the count reads on whichever product finally leads.
Nothing in the app changes until that sweep is written down.

Second pass on the bags sweep, same day. What was tried and what it returned, so the next run does not
repeat the dead ends:

- **Knights & Walker Westminster messenger, Rs 11,200:** full-grain leather stated, top zipper closure,
  internal zipped pocket, exterior pocket, adjustable strap. No measurements, no leather weight, no hardware
  metal and no warranty printed in the product record, so it cannot be judged on this field yet. Kept as a
  candidate, not a pick.
- **Outback Dublin leather tote:** product record not served (404 on the product JSON). Needs the page read
  in a browser rather than the record.
- **Jeengar (Nagaur sling):** store refused the fetch (403). Browser only.
- **Foal:** product record not served. The store's listing did not resolve either.
- **Da Milano:** the store's product feed returned empty content to the fetch. Browser only, or its own site
  search.
- **Craft & Glory and Carmanyaa and Eleven Theory** remain the three whose records are complete enough to
  compare (first pass above).

Lesson recorded: the Shopify record trick works on Hidesign, Carmanyaa, Craft & Glory and Eleven Theory and
fails on the custom-built stores (Outback, Jeengar, Foal, Da Milano). Those four need the cloud browser, so
the rest of the sweep costs a lease rather than fetches.

### Bags and purses, sweep closed 29 Dec 2026 (structure proposed, still nothing carded)

Browser pass over the four stores whose records would not serve, plus Da Milano's real domain. One
finding first: **damilano.in is a GoDaddy parked lander.** Da Milano's store is damilano.com. A sweep that
started from the old domain would have concluded the house had no printed specs.

Nine records now read. Printed facts only, and the gaps named rather than filled:

| Bag | Price | Leather / fabric | Hardware | Size and weight | Warranty |
|---|---|---|---|---|---|
| Craft & Glory Alyssa tote | Rs 10,990 | full-grain pull-up, LWG gold tannery | 100% solid brass, YKK, copper rivets | 13.5 x 12 x 6 in, 13-inch laptop | 24 months, names stitching and hardware |
| Outback Dublin tote | Rs 11,999 | full-grain leather, organic cotton lining | solid metal, YKK zips | 21 L, 41 x 34 x 15 cm, 0.78 kg, 13-inch laptop | 1 year |
| Carmanyaa Mihira tote | Rs 8,699 | vegetable-tanned full grain | solid brass | 40/30 x 28 x 15 cm, 24 cm drop | not printed |
| Hidesign Moon 04 | Rs 9,796.50 | vegetable-tanned, grade word absent | solid brass fitting | 15-inch laptop | not printed |
| Da Milano Saffiano shopper | Rs 21,999 | saffiano (a textured finish, grade not printed) | not printed | 32.5 x 11.5 x 25 cm | not printed, exchange only |
| Da Milano Noir shopper L | Rs 25,999 | croco-textured leather | not printed | not printed, 15-inch laptop compartment | not printed |
| Knights & Walker Westminster messenger | Rs 11,200 | full-grain stated | not printed | not printed | not printed |
| Jeengar Nagaur sling | Rs 1,785 (Rs 1,695 online) | certified real leather, natural grain, babul-bark tanned, Ajrakh cotton lining | not printed | 18 x 13 x 6 cm, about 175 g | 1 year |
| Foal Mercury duffel | Rs 13,950 | not printed | not printed | 23 x 47 x 27 cm | not printed |
| Foal Dale | Rs 8,950, sold at Rs 3,000 | Napa (a finish, not a grade) | not printed | 28 x 30 x 8 cm | not printed |

Rejects, with the reason each lost on this field:

- **Da Milano, both shoppers:** unjudgeable, not beaten. The house prints measurements and a leather name
  but no hardware metal and no warranty term. A Rs 25,999 bag that will not say what its fittings are made
  of does not get a card on the strength of its photographs.
- **Knights & Walker Westminster:** unjudgeable. Full grain is stated; nothing else is.
- **Foal Mercury and Dale:** incomplete. Napa is a finish and no grade is printed, no hardware metal, no
  warranty term; the site's own Warranty page was not read, so this is "not printed in the record", not
  "refused".
- **Hidesign Moon 04:** behind, not out. It names the tanning and the brass but never says full grain and
  prints no warranty, so it cannot beat Craft & Glory on the facts that decide.
- **Jeengar Nagaur sling:** complete record, but it is a phone sling, a different job from a tote. It leads
  the compact branch if that branch is made.

Structure the sweep supports, three branches:

1. **Everyday tote** - a bag that takes a 13 to 15 inch laptop and a working day, carried by hand or on the
   shoulder. Gate: full-grain leather (or a stated technical fabric), the hardware metal named, litres or
   centimetres printed with the weight, and a warranty term that covers stitching and fittings. Leader on
   those facts is Craft & Glory Alyssa, the only bag found whose warranty names stitching and hardware;
   Outback Dublin is second with a stronger measured record and a weaker warranty.
2. **Work backpack** - the technical side of the same job, decided on fabric weight, zipper brand, measured
   litres and a lifetime warranty. Eleven Theory Daily Dash is the complete record: 1680D Cordura, YKK,
   24 L measured, 48 x 32 x 20 cm, 1.28 kg, lifetime warranty that registers itself.
3. **Compact carry** - phone, cards, keys. Jeengar Nagaur is the only complete record at 175 g and Rs 1,785.

Purses are not a branch yet, and the reason is evidence rather than taste: the two premium purse houses
sold in India print measurements but not the hardware metal or a warranty, so nothing in that field can be
carded under the rule that a bag is judged on printed facts. What would change it is one purse page that
prints its fittings and a warranty term.

### Purse field, first pass with the browser 29 Dec 2026

Main's rule for this branch: a purse card states in its own line what the maker does not publish. Two cards are up
on that rule (Hidesign Moon 04, Da Milano Saffiano shopper). Two cards are not a field, so this pass went after
the rest of the houses sold in India. What each returned:

- **Esbeda** (Intouch Leather House India): reachable, and it is the only mid-market house found that prints a
  warranty on the product page - "6-Months Warranty included with purchase". Its product pages print no material
  composition and no measurements in the text a reader sees, so it cannot be judged on leather grade or size.
  Recorded as partial: warranty yes, leather and size no.
- **Charles & Keith India** (charleskeith.in): reachable; charleskeith.co.in is dead (tunnel failure) and the real
  store redirects to /in. The bags listing renders its products through scripted tiles that expose no product links
  to a plain read, so no product record was captured this pass. Needs a slower read with clicks.
- **Lavie** (lavie.in): unreachable. SSL error, unrecognised name, both with and without www, in the browser as well
  as a plain fetch. Recorded as unreachable rather than unjudgeable - the site itself is down for us.
- **Coach India** (coach.com/in): 404 from the fetch; Coach's Indian retail runs through marketplaces rather than its
  own store, so there is no maker page to read.
- **Michael Kors, Kate Spade, Furla, Longchamp**: not attempted this pass. The international houses retail in India
  mostly through multi-brand stores, which do not print maker specifications, so the test may be unanswerable there
  by construction. That needs checking rather than assuming.

So the branch stands at two carded and five houses examined, three of them with a recorded reason and two waiting
on a slower read. It is not yet the whole field and the disclosure line says so.

### Purse field, second browser pass 29 Dec 2026

- **michaelkors.in is a parked domain.** The page reads "Buy this domain", so there is no Michael Kors store at that
  address. Any Michael Kors bag bought in India comes through a multi-brand marketplace, which does not print the
  maker's specification, so the maker's own record is only available on michaelkors.com. That means the two facts
  (spec, and can it be bought in India) would come from two different sources for this house.
- **katespade.in is unreachable**, tunnel failure, the same class of failure as lavie.in.
- **Longchamp India** (longchamp.com/in/en) loads and prints material, so it is worth a product-level read next.
- Coach India remains the only international house found so far with a live Indian store that prints the full
  specification in rupees.

### Michael Kors, the two-facts split done 29 Dec 2026

Main's method: spec from the maker's global page, price and availability from the Indian marketplace. Both halves
hold for the Jet Set Travel Large Tote, and the result is a finding rather than a card:

- **Maker's spec** (michaelkors.com, style 35F6GTVT7S, read 29 Dec 2026): **bonded leather blend - 55% bonded
  leather, 40% polyester, 5% polyurethane**, trim 60% polyurethane / 40% polyester, gold-tone hardware,
  15.5 in (39.4 cm) wide, 9.75 in (24.8 cm) high. The maker prints the composition rather than the word "leather"
  on its own.
- **Indian availability and price** (luxury.tatacliq.com, read 29 Dec 2026): the Black Jet Set Travel Large Tote,
  Rs 14,000 against an MRP of Rs 20,000, sold by Genesis Luxury Fashion, inclusive of tax.

So the bag can be bought in India and the maker does print its specification - and the specification is bonded
leather, which is leather fibre glued to a backing, the bottom of the grade ladder. On this shelf's test that is a
recorded reject rather than a card: the printed grade is the fact that decides, and a bonded blend loses to the
full-grain bags already carded at a third of the price. The brand is not the reason; the printed composition is.

Worth carrying forward: for a fashion house, the maker's page often prints composition percentages rather than a
grade word. Read the percentages before believing the word "leather" anywhere on the page.

### Purse field, third browser pass 29 Dec 2026 (Longchamp carded, two more judged)

- **Longchamp Le Pliage Xtra S, Rs 71,000 (longchamp.com/in, reference L1512987P55), carded.** Cowhide leather,
  25 cm at the base x 23 cm high x 16 cm wide, zip and snap closure, detachable adjustable strap, recycled jacquard
  lining, available in India, 30-day returns. It prints no leather grade, names its hardware only as "dark silver
  colour" and prints no warranty term, so it answers fewer of the four facts than anything above it and sits last.
- **Charles & Keith (charleskeith.in), unjudgeable.** The product page for the Ivette Woven Shoulder Bag prints a
  price (Rs 10,999 on the page read) and "Product Details & Care Instructions" as an accordion, and no material,
  measurement or hardware anywhere in the text - the accordion did not open to any specification content either.
  A bag whose page will not say what it is made of or how big it is cannot be judged on this field.
- **Esbeda, partial.** Its product pages print a 6-month warranty, which no other mid-market house here does, and no
  material and no measurements in the page text or in any specification table in the DOM. Warranty yes, leather and
  size no, so it stays unjudgeable on the two facts that decide grade and fit.

The branch now reads Coach (3 of 4), Hidesign (2), Da Milano (2), Longchamp (1). Four houses examined and not carded
so far: Charles & Keith, Esbeda, Michael Kors (bonded leather), Kate Spade (unreachable).
