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
