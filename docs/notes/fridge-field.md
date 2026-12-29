# Fridges as the demonstration: the field to read before a card goes up

Harsh's standard, 29 Dec: one standard for every category, the whole field gone through, the best of that kind picked, and the comparison behind it on the card so he can
see what it beat and why. Fridges is the demonstration. This file is the field, the sources and the order, so the work is the same on the second run as on the first.

## The two branches that matter

**Side by side** (550 to 700 litres) and **French door** (550 to 700 litres). Double door, convertible and small fridges sit below them and are not the demonstration.

## Every maker to look at, not the first two that load

LG, Samsung, Bosch, Siemens, Haier, Panasonic, Hitachi, Sharp, Mitsubishi. If a maker has no side-by-side or French-door range in India, that is a line in the notes
("Panasonic: no French door listed in India on 30 Dec"), not a gap.

## What gets recorded for every model, before any comparison

| Field | Where it comes from |
| --- | --- |
| Model string and SKU | the maker's page, then the same string at a retailer |
| Capacity, and the fridge/freezer split | the maker's spec table |
| Star rating and annual units | the BEE register (starlabel.in/refrigerator/<brand>) and the maker's own sheet; both, or say which is missing |
| Compressor warranty | the maker's page |
| Finish and how it looks | the maker's photographs: plain panel against printed, colour, handle style, how it reads in a kitchen |
| Street price | a retailer listing naming the SKU, read in the browser - never an MRP, never an aggregator |
| What it is for | freezer litres in real terms: a week of food, ice and a turkey, or trays only |

## The rule for the card

The reason line says why this is the best of its kind; the numbers are the evidence. The comparison paragraph says what it beat, on what, and where it lost - including
the model that was better on one axis and lost on another. Where a figure is missing for a candidate, the card says it is missing rather than letting the silence decide.

## Order of work

1. Maker model lists for all nine makers, side by side first, then French door.
2. Every model's capacity split, star, units and warranty into one table (`docs/notes/fridge-field.csv` or the equivalent), so the comparison is over the field rather
   than over memory.
3. Street prices in the browser, once the daily lease limit resets at local midnight: Reliance Digital, Croma, Vijay Sales, in that order, each naming the SKU.
4. One pick per branch, written to the card with the comparison, then the report to main with the field size, the pick, the parameter it won on, and what it beat.

## What already exists, so it is not re-read

- BEE register read: `docs/notes/fridge-bee.md` (double door, single door, the side-by-side candidates found so far).
- Side-by-side candidates: LG GL-X257AMC3 (630 L, 416/214, 3 star, 524 units a year from LG's own catalogue PDF, matte black) and Samsung RS76CG8003S9HL (653 L,
  409/244, 3 star, 20-year compressor, no published units found). Neither has a street price yet.
- The three entry-level fridge cards were pulled on 29 Dec and the category was reordered: side by side, French door, convertible, double door, small fridges last.

## Field so far (30 Dec, in progress)

Maker pages reached and the models they list for India:

- **LG**, side-by-side range: GL-X257AMC3, GL-X257AMCX, GL-X257ABSX. LG's 2026 side-by-side catalogue PDF carries the specs and the running cost per model, so the
  LG half of the field can be read from one document rather than from ten product pages.
- **Samsung**: the range page renders its model list in JavaScript and returned no model strings to a plain fetch. Its models have to be read in the browser, or one at a
  time from the product URLs already known (RS76CG8003S9HL is the 653 litre 3 star).
- **Bosch, Siemens, Haier**: the category URLs tried are not the ones those sites use - they returned not-found rather than a range. Their India catalogues need finding
  from their home pages first, which is the next step.

The field table (`fridge-field.csv`) is not started, because a table with two makers in it invites the same fault as a card built from the first two pages that loaded.

Correction from reading the LG catalogue itself (29 Dec): it carries the full spec line - BEE rating, units a year, capacity split - for **GL-X257AMC3 only**. The other two
models LG lists on its India range page, GL-X257AMCX and GL-X257ABSX, are not in it, and they must not be given the AMC3's 524 units by assumption. Each needs its own
figure from the register or its own page, or a line saying the figure was not found.

## Field, second pass (30 Dec, 00:00)

Maker paths that actually work, so the next run does not guess again:

- **Bosch India**: `bosch-home.in/en/product/fridges-freezers/side-by-side/side-by-side/<model>` - the catalogue path is `/en/category/fridges-freezers/side-by-side`, not
  `/products/refrigerators/side-by-side` which returns not-found. First model seen: KAN92VI35I.
- **Hitachi**: the range is sold through retailers rather than a readable maker page. Models seen: R-W720FPND1X (638 L, Glass Black "Big French Deluxe", Reliance Digital) and
  R-WB730PND5 (650 L, Grey, JioMart). Both need the maker's spec sheet and a BEE figure before they can be compared.
- **Siemens India**: the BSH sibling of Bosch, same catalogue shape; not yet found.
- **Haier, Panasonic, Sharp, Mitsubishi**: no side-by-side range page found yet in India. Each needs either a range page or a recorded line saying the maker does not sell
  that kind here.

Nothing in this pass is a candidate yet - a model string without its capacity split, star, units and street price is a lead, not a fridge.

## First street prices, read in the browser (30 Dec, 00:49)

- **LG GL-X257AMC3, 630 L, matte black.** Vijay Sales, read in the browser: **Rs 1,90,990**, against an MRP of Rs 2,69,990. So the Smartprix figure was the
  street price rather than the MRP - the opposite of what it looked like. Its maker-printed running cost is 524 units a year, and the finish is a plain matte black panel.
- **Samsung RS76CG8003S9HL, 653 L, refined inox.** Croma loaded and named the SKU but shows no price until a pincode is set, and its spec block gives 1 year on the
  product with 10 years on the compressor. The Rs 80,990 Smartprix figure is still unverified, so it cannot be used in a comparison yet.
- Nothing was read for Bosch KAN92VI35I or the two Hitachi models. Their prices are the next browser pass.

The lesson for the rest of the field: a price needs a retailer page that prints it without a pincode, or the pincode set first. Croma will not show one until then, and
Smartprix is a lead in either direction - it was right about the LG and unverified about the Samsung.

## The field table so far (30 Dec, 00:50)

| Model | Maker | Capacity | Star | Units/yr | Street price | Finish | Source of price |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GL-X257AMC3 | LG | 630 L (416/214) | 3 | 524 | Rs 1,90,990 | Matte black, plain | Vijay Sales, browser |
| RS76CG8003S9HL | Samsung | 653 L (409/244) | 3 | not found | unverified (lead Rs 80,990) | Refined inox | Croma shows no price without a pincode |
| R-W720FPND1X | Hitachi | 638 L | not read | not read | Rs 1,52,900 | Glass black | Reliance Digital, fetch |
| KAN92VI35I | Bosch | not read ("American side by side") | not read | not read | Rs 1,29,420 | not read | Bosch's own product page |

Still to read before any pick: Bosch's capacity, star and units; Hitachi's star, units and freezer split; Samsung's units and a real price; Siemens, Haier, Panasonic, Sharp,
Mitsubishi either a range page or a recorded line saying the maker does not sell this kind in India.

**The shape of the field is already visible:** the LG is the dearest at Rs 1,90,990 and the only one with a maker-printed running cost; the Bosch is the cheapest at
Rs 1,29,420 on its own maker page; the Hitachi sits between at Rs 1,52,900. Price alone decides nothing here - the LG has to earn a Rs 60,000 gap on running cost, build and
finish, and the Bosch has to be shown to be weaker on something other than price before it loses.

### Hitachi R-W720FPND1X, read 30 Dec

638 L, glass black ("Big French Deluxe"), Rs 1,52,900 at Reliance Digital. From the listing: inverter control, dual fan cooling with independent freezer and fridge circuits,
automatic ice maker, tempered glass shelves rated 100 kg each, R600a refrigerant, mould-proof door gasket, one-year manufacturer warranty. **Not stated:** the star rating, the
annual units, the freezer/fridge split, and the compressor warranty - so it cannot be compared on this branch's axis yet, and it is the one model where the finish (glass black)
is the kind of panel the owner has already objected to on a fridge.

Bosch KAN92VI35I's page renders its specification table in JavaScript, so its capacity, star and units need the browser rather than a fetch. That is the next browser pass, with
Samsung's pincode-gated price.

### Bosch KAN92VI35I, read from Bosch's own spec sheet (30 Dec)

Bosch publishes a spec-sheet PDF for this model, which is the best source any of the four has given so far:

- **Gross capacity 658 L: fridge 407 L, freezer 251 L** - the largest freezer in the field by 37 litres over the Samsung and the LG.
- **Energy: A++ on the EU scale, 639 kWh a year.** A unit is a kilowatt hour, so this and the LG's 524 are the same quantity in the same unit. The regimes differ - EU A++
  against BEE 3 star, different ambient and loading - which makes the gap indicative rather than exact, but the direction is not in doubt: **the LG draws about 115 units a
  year less**, which at a Delhi tariff of about eight rupees is a bit under a thousand rupees a year. The label is not the measurement; the measurements are comparable, so
  compare them and name the caveat.
- 91.2 cm wide, 175.6 cm tall, 73.2 cm deep, 114.8 kg, 43 dB(A), two independent cooling circuits with separate controls, VarioInverter, Total No Frost.
- Finish: brushed steel, anti-fingerprint. A plain panel, which is what the owner asked for, and the only one of the four that is not glass or a colour.
- **Rs 1,29,420 on Bosch's own India site, with the MRP the same figure** - the cheapest in the field by more than twenty thousand rupees.

That changes the shape of the branch. On freezer litres, finish and price the Bosch leads; the LG's case now rests on a lower measured running cost and a matte black panel, and
the two energy figures are not comparable until one regime is converted or both are read from the same test.

### The comparison, stated properly (30 Dec)

The labels are not comparable; the measurements are. LG 524 kWh a year against Bosch 639, both declared by the maker, both in the same unit, measured under different test
regimes - so the gap is indicative rather than exact and the direction is not in doubt: the LG draws about 115 units less a year, roughly Rs 920 at a Delhi domestic tariff.

What that is worth: over a ten-year life, about nine thousand rupees. What the Bosch costs less than the LG: sixty thousand. So on running cost the LG wins a thousand a year
and on price the Bosch wins sixty thousand once, plus 37 litres more freezer, two independent cooling circuits, a plain brushed-steel finish and a maker spec sheet that prints
everything. That arithmetic is the card's argument, and it currently points at the Bosch.

### Where the field stands at 01:51, and what is next

Read with a primary source: LG (maker catalogue: 630 L, 416/214, 3 star, 524 kWh, matte black, Rs 1,90,990 Vijay Sales), Bosch (maker spec sheet: 658 L gross, 407/251,
A++ EU, 639 kWh, brushed steel anti-fingerprint, Rs 1,29,420 on Bosch's own site), Hitachi (Reliance Digital: 638 L, glass black, Rs 1,52,900 - star and units not stated).

Unconfirmed: the Hitachi's "5 star" headline and its Rs 98,490 aggregated price (Gadgets360), the Samsung's annual units and any verified price, and the star and units for the
Bosch on the BEE scale (its sheet gives only the EU A++).

Dead ends worth not repeating: `starlabel.in/refrigerator/hitachi` does not exist, so the register cannot be read for Hitachi under that name; Samsung's support page for
RS76CG8003S9HL returns no energy figures; Croma shows no price without a pincode.

Next, in order: Hitachi's own India sheet for the star and units; a retailer that prints the Samsung's price with the SKU (Reliance Digital or Vijay Sales, in the browser);
then Siemens, Haier, Panasonic, Sharp and Mitsubishi, each a range page or a recorded line that the maker does not sell a side by side in India. Then the pick, with the
arithmetic already worked out in this note.

### Gross against net, which nearly made a false pick (30 Dec)

Bosch's spec sheet prints **gross** capacity: 658 L total, 407 fridge, 251 freezer. LG's catalogue prints **net**: 630 L total, 416 fridge, 214 freezer. Gross includes the
space the insulation, the compressor housing and the shelves take; net is what a person can fill. Setting 658 against 630 as though they were the same measure makes the Bosch
look 28 litres bigger when on a like-for-like basis it is probably smaller - Bosch does not print a net figure at all.

So the branch's first number cannot be settled until either Bosch publishes net capacity or a Bosch net figure is found on a source that prints it. Until then the card says
"658 L gross, no net figure published" against the LG's "630 L net", and the comparison on capacity is explicitly not made.

The freezer figure is in the same trap: 251 L gross for Bosch against 214 L net for LG is not a 37-litre win, it is an unknown. What does survive the check is the finish
(brushed steel against matte black, both plain), the price (Rs 1,29,420 against Rs 1,90,990), the running cost (639 against 524 kWh a year, about 115 units and roughly Rs 920 a
year in the LG's favour), and the warranty terms, which still need reading on both.

### Correction in progress: the Bosch is listed as 5 star, which would reverse the running-cost comparison (30 Dec)

Gadgets360 heads KAN92VI35I as "Bosch 658 L Frost Free Side by Side 5 Star Refrigerator", with an aggregated price of Rs 96,875 to Rs 99,990 - against the Rs 1,29,420 on
Bosch's own site.

If that 5 star is the BEE label the model is sold under in India, then the comparison written earlier is wrong in direction. Comparing Bosch's EU A++ 639 kWh against the LG's
BEE 524 kWh mixes two regimes; the correct comparison is BEE against BEE, and a 5 star 658 litre Bosch would very likely draw less than a 3 star 630 litre LG, not 115 units
more.

So the rule tightens: when two models both carry a BEE label, compare BEE with BEE and use the EU figure only when no BEE figure exists - and say which is which. The earlier
"115 units a year in the LG's favour" is withdrawn until Bosch's BEE units are read from the label or the register.

What settles it: Bosch's BEE label for this model (the register, or the label image on a retailer page), and a retailer price naming the SKU rather than an aggregated low.
Both are the next browser pass.

### The register, asked directly (30 Dec, 03:50)

Asked the BEE register mirror (starlabel.in) for all four by brand and model, as the authority rather than a retailer page:

- **Bosch KAN92VI35I: no entry.** The Bosch refrigerator page lists 163 models and this is not among them.
- **Hitachi: the brand is not in the register index at all.** There is no starlabel.in/refrigerator/hitachi page; the index lists 69 brand spellings and Hitachi is not one of them.
- **LG GL-X257AMC3: no entry.** The LG page carries 821 models and only two at or above 500 litres (GLT671 at 667 L 1 star 330 units, GLT681 at 674 L 1 star 331 units). The GL-X series is not in the mirror.
- **Samsung RS76CG8003S9HL: not found** on the Samsung page either.

So the mirror's coverage of large side-by-sides is thin, and the register cannot settle the number this branch turns on. Two consequences, both recorded on the shelf:

1. **The LG's 524 units a year is a maker's figure, not a register figure.** LG's own 2026 catalogue prints it. A maker's number and a register number are not the same claim even when they agree, and the card must say which it is.
2. **An absent register entry is itself a fact about the model in this market.** It does not mean the fridge is unlabelled - every fridge sold in India carries a BEE label - it means this mirror does not carry it, and the label itself would have to be read from the product or from BEE's own portal, whose search is not reachable without the form.

The branch therefore stands as it is: four candidates, prices and capacities named, the running-cost comparison explicitly not made, and the reason on the page.
