# Fridges: what the BEE register actually says

Read 29 Dec 2026. The method first, so the numbers can be re-taken rather than trusted.

## Where the numbers come from

`starlabel.in/refrigerator/<brand>` mirrors the Bureau of Energy Efficiency's register of star-labelled models, one line per model:

```
GLD215
 5★ BEE · 201L · 111 kWh/yr
```

That gives the model string, the star rating, the rated capacity and the annual consumption in units, which is the number a BEE label prints and the
number the electricity bill is actually made of. A star count alone is not comparable across sizes: two 3 star fridges of the same capacity can differ by
forty units a year.

Brand pages read: lg, samsung, haier, bosch, whirlpool. The whirlpool page returned empty on this pass and needs a retry. The LG page lists 821 registered
models but the fetch returned a subset, so a model absent from these notes may still be registered.

## Double door, 250 to 400 litres

**Nothing frost-free in this band is above 3 star.** The only 4 star in the band is LG's `GL-B281` family at 261 L and 138 kWh/yr, which is a direct-cool
fridge with a manual defrost - a different job from a frost-free double door.

So the star number is not a decision at this size. The axis is annual units and freezer litres:

| Model | Capacity | Star | Units/yr |
| --- | --- | --- | --- |
| Samsung RT40H30U3T (the carded pick) | 256 L | 3 | 202 |
| Samsung RT34HG5A23BXHL | 330 L | 3 | 210 |
| Samsung RT34HG5A23S8HL / A43B1HL | 330 L | 3 | 210 |
| LG GLT283 | 276 L | 3 | 206 |
| LG GLT323 | 322 L | 3 | 211 |
| Haier HEB-293 | 282 L | 3 | 210 |
| Bosch CTC29 family | 269 L | 2 | 245 |

The 330 L Samsung is the better fridge on both axes - 75 L freezer against 53, 210 units against 202 - and is recorded in the branch's also-considered list
because no seller in India names it at a price (Flipkart returns a title with no price, Reliance Digital and Croma carry only older SKUs in that class,
Vijay Sales shows a category page, Pai International's page is gone, Amazon is unreachable from this environment).

## Single door, 150 to 270 litres

This band is where 5 star actually exists, because direct-cool fridges are cheap to run:

| Model | Capacity | Star | Units/yr |
| --- | --- | --- | --- |
| LG GLD215 | 201 L | 5 | 111 |
| LG GLD195 | 185 L | 5 | 115 |
| Samsung RR21H2 family (many colour codes) | 189 L | 5 | 115 |
| LG GLD225 | 210 L | 5 | 117 |
| LG GLD235 | 224 L | 5 | 118 |

The single-door branch is empty on the shelf. LG's `GLD215` at 201 L and 111 units a year is the efficiency leader in the band; the next step is a price on
a listing that names the SKU, then the freezer and shelf facts from the maker, then the card.

## What to do next time

Read the register first, not the retailer. It answers the star-and-units question for every model at once, it is the label's own number, and it turns a
market sweep from twenty product pages into two. Then verify the finalists on the maker's sheet for capacity split, freezer litres, dimensions and warranty,
and only then look for a price that names the SKU.

## Side by side: the register does not say the type (29 Dec, open)

The BEE register line gives model, star, litres and units - and nothing about the shape of the fridge. Filtering 450 to 800 litres and sorting by star puts
Samsung RT80H51C3BHL (467 L, 3 star, 225 units a year) at the top of the band, and Samsung's own page calls it a double door top mount, not a side by side.
So the band and the star ranking are a shortlist, not a candidate list: every model has to be typed on the maker's page before it can stand in the side-by-side
branch, and the capacity band alone will not do it.

Next pass: pull the side-by-side families from the makers directly (Samsung side-by-side ranges, LG GL-X, Bosch, Haier), take their model strings back to the
register for the units, then the usual price on a listing that names the SKU. Do not rank the register by capacity and call the winner a side by side.

## Side by side, 29 Dec: what is printed and what is not

Two candidates, and neither has both numbers a card needs.

**LG GL-X257AMC3** (630 L: 416 L fridge, 214 L freezer, 3 star). LG's own 2026 side-by-side catalogue PDF prints "Energy Consumption - 524 Units/Year",
which is the maker's figure and the only printed annual number found for any side by side. Price: Smartprix shows Rs 1,90,990, which reads as MRP; Reliance Digital,
Vijay Sales and Croma all name the SKU but their pages render the price in JavaScript, so no selling price came back through a plain fetch.

**Samsung RS76CG8003S9HL** (653 L: 409 L fridge, 244 L freezer, 3 star, 20-year compressor warranty). Price around Rs 80,990 (Smartprix; Croma names the SKU but
renders no price to a fetch). Energy: Samsung's page carries the 3 star mark and a marketing line about AI Energy mode, and prints no annual units; fridgetracker says
outright that it has no annual figure for this model. So the 653 litre Samsung has thirty more litres of freezer and costs less than half, and its running cost is
unknown from any source reached tonight.

**Blocked, not decided.** The cloud browser lease limit for the day was reached (1500), which is what would have read the JavaScript prices; it resets at local
midnight. Next pass, in this order: the real street prices in the browser (Smartprix's Rs 1,90,990 and Rs 80,990 are leads, and the LG figure reads as MRP, which is
probably not what anyone pays), then Samsung's BEE figure from its label image or spec PDF if it exists, then the decision.

**And the decision is not made on what is printed.** An absent running cost is a fact about Samsung's marketing, not about Samsung's fridge. If the figure cannot be
found, the card says the figure is missing and the pick is made on freezer litres, build, compressor warranty and price - the four things a person actually weighs.
A product must never win because its spec sheet happened to be the complete one; that is the fault this shelf is being rebuilt to remove.
