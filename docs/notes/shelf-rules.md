# Standing rules for every shelf lane

Last updated 29 Dec 2026. These rules apply to all lanes and all group files. This file is the copy that counts: if a rule here conflicts with a note on your own machine, this one wins, because this is the copy every lane can read.

## 1. Where to look first: the maker

For anything a maker sells direct, the maker's own page is the first place to look, not the fallback for obscure categories.

- The maker's page carries the spec the listing often never prints, and it often carries the larger sample. A reseller listing only carries the reviews left on that listing.
- Worked case: Wakefit's Solatio reads 4.3 from 706 ratings on Flipkart and 4.4 from 1,892 on wakefit.co at the same Rs 19,265. The listing understated the sample threefold.
- Mirror case, variant splitting: Wakefit's Napper reads 4.4 from 53 on the variant's own listing, not the 4.5 from 84 a search snippet implies.
- Take the count from the source that carries the price, use the larger where the two differ, name the source on the card, and record the smaller figure in the proof line.
- Where the maker publishes no rating at all, say that in plain words on the proof line.

## 2. Prices, and what replaces a struck-through one

A struck-through price stays on a card only if you can establish the higher price was actually charged, and you say when. If you cannot, drop it.

What replaces it is a fact about the product, not a judgement of value. "Good value" on a card is the same kind of claim as a fake MRP: the card telling the reader what to think.

Use instead:

- a price range where one exists;
- the lowest price seen in ninety days, or launch price against current price, both checkable;
- otherwise a dated snapshot of the price.

Put the number next to the thing that makes it meaningful: the spec, the count, or the alternative at another price. Urban Ladder prints a deal price against a struck MRP on every product; that MRP is a number to test, never a number to print.

## 3. Which frames can be a card photo

The test is what the photograph is of, not what is printed on the thing being photographed.

- A pack shot of the actual product is fine, even where printed claim bands show on the pack. A box with a model's face printed on the front is a pack shot of a box. A model holding a tube is a model shot.
- Banned: callout boards laid over the product, lifestyle renders with printed text across them, open-and-folded composites that show the product twice, comparison graphics ("this or that", "5x longer lasting"), and any frame whose subject is a person rather than the product.
- A pack shot of a different size or a different product in the same range fails. Check the label: if the frame says 7 kg and the card is 9 kg, it fails.
- Exception 1, dimension drawings: a maker's dimension drawing is allowed as the lead frame where the dimensions are the decision (a mattress, a topper, a bag with cabin limits), provided it is labelled as a diagram on the face and any rival comparison is cropped out.
- Exception 2, construction cutaways: a construction cutaway is allowed as the lead frame where the construction is the decision (mattresses, toppers, pillows). What is inside, the layers, their order and their thickness, is the whole question, and a cross-section answers it in a way no photograph of a white slab can. Label it on the face as the maker's construction diagram.
- The line for both exceptions is technical labels against marketing claims. A cutaway that names coil count, foam layers and thickness is a diagram. The same cutaway with "10x deeper sleep" across it is a callout board and stays banned. A firmness scale, a hand pressing the surface, or a model lying on the product are pictures of an idea rather than of the product, and they stay out.
- Retailer white-ground photography is a legitimate frame source when a maker publishes only hero renders. Croma, Reliance Digital and Vijay Sales publish plain product shots for mattresses and large appliances. Take the frame from the retailer and the spec and price from the maker, and keep the model-code match: a retailer's white-ground image can be of a different size or finish, and the file name or the variant selector is what tells you.
- Resolution floor: 800 pixels on the short edge. Below that a frame upscales to mush on a retina screen and is refused; at or above it a frame is usable. Write the number rather than judging each case, because "looks slightly soft" drifts with whoever is looking.
- Look at every frame before using one. A gallery that appears to have no clean frame is a parsing miss until proven otherwise: parse `picture source srcset` and `data-src`, not only `img src`.
- Where a maker publishes no clean frame, the branch stays empty and its note says the product waits on a photograph. Never pad a row with a stand-in.

## 4. When a branch is emptied

The note under an empty branch says which of two things happened:

- no product in the market is good enough, with the listings, counts and prices that failed; or
- the listing the card pointed at stopped being that product.

The second is never a reason to empty a branch. It is a reason to go to the maker. A product that changed hands on a marketplace still exists, still sells, and usually has a maker's page with the spec on it. Where a branch comes back that way, the card's proof line records that it was emptied once and why it came back.

## 5. Owner counts

A count is evidence, not a gate. The bar is a door, not a verdict, and a flat count is not what decides.

- The number of buyers goes on the card in the reader's words: "4.3 from 7,092 ratings on the listing that carries the Rs 1,140 price".
- A thin count on a safety device is a different thing from a thin count on a kettle. Where the failure mode is damage or money, a record built on dozens of buyers cannot vouch for the product, and the branch is better empty with a note than filled with a number that reads like authority.
- Where the page prints a review count rather than a ratings count, say reviews. Otherwise say ratings.

## 6. Slug collisions

Collect every category slug across all of `data/groups/*.json` into one list.

- A duplicate CATEGORY slug across two group files is the failure that matters. The app resolves a category route by looking up the first category with that slug anywhere in the catalogue, so the second becomes unreachable and its link silently renders the first group's page instead of erroring.
- A branch slug equal to its own category slug is harmless, because product routes are built as `#/p/category--branch` and split on the double dash. The worst it produces is an unreadable URL.
- Run against the tree on 29 December 2026: 19 group files, 104 category slugs, 365 branch routes, zero collisions of either kind.

## 7. Source hygiene on marketplaces

- A Flipkart page shows two ratings in one block: the product's under the title and the seller's under Sold By, one line apart. Any number read from a marketplace page has to be checked for which of the two it belongs to.
- Read the product page, not the search grid. The grid mixes neighbouring products, parent variants and the seller's score into one card.
- A note edit may only remove or restate what the note already said. If a rewrite needs a fact the note does not carry, that fact comes from a read, not from the rewrite. Sweeping fifty placeholder headings is the situation that invites this: the quickest way to make each note read well is to invent the detail that makes it read well, and a price or a count that appears first in a rewrite is invented even when it later turns out to be true.
- An empty branch's heading says one of four things and nothing else: a named reason no product clears the bar; a named product held on a photograph or a fact we could not verify; "not built yet", said plainly as work in progress; or "searched, nothing of the right kind exists", naming the product type - no standalone NAS here, only spinning disks and no SSDs. The fourth is a finding and it is worth more than the other three, because it tells the reader the search happened and what it found.
- A maker's store score is usable only if two products on that store print different scores. If the same number appears on products that share no reviews, the score belongs to the shop and the card claims neither the score nor the count - a shop average has one sample size, so a count printed beside it is not the product's either, and taking it would be a second false fact dressed as a smaller one. The card says the store prints one average across its range. Worked cases: SleepyCat printed 4.56 with 9 reviews on a lumbar cushion and 4.56 with 229 on both of its toppers; Borosil printed 3.9 from 51 on four container sets that share no reviews; Wonderchef printed 4.5 from 20 on a ten-piece dinner set and a six-plate set. The test takes ten seconds and a confident-looking page cannot fool it.
- A rating can belong to the shop, to a product line, or to the SKU, and the tests mirror each other. Shop: the same score appears on products that share no reviews, so claim neither score nor count. Line: the counts across variants of one line sit within a handful of each other, so it is one counter with the colours splitting a few off it, and no variant claims the count. SKU: different scores and genuinely different counts across the store, which is the only level where the number is the product's. A flask is the worked case for passing the line test: Milton's Aura 1000 reads 4.3 from 36,582 and the Aura 750 reads the same 4.3 from 5,317, and because the counts differ by thousands rather than by a handful they are two counters, so each is the SKU's own. Worked cases: Wakefit passes the shop test (Nash 4.3 from 1,751, Studra 4.3 from 12, Twill 3-door 4.4 from 8,899, Solatio 4.4 from 1,892) but fails the line test on the Twill, which reads 8,902 in Napa Oak, 8,907 in Dark Brown and 8,899 in the 3-door - three SKUs inside ten reviews. SleepyCat, Borosil and Wonderchef fail the shop test outright.
- Select the variant the card names before reading any number off a listing. The listing opens on a different size by default, so a price or count read from the default belongs to another variant. A card that names its size is only checkable if that size is actually on screen.
- A listing's pid can be reassigned to a different product. Before a card ships, confirm the page still sells the thing the card describes, matched on brand and model.

## The maker's page as an image source (29 Dec, from three lanes)
A maker's product page is an image source as well as a spec source, and it is per-maker, not per-platform. Fetch the page, look for image URLs in the markup, and treat their absence as the finding. Write the maker's name against the result.
- Havells: yes. Magento media path (`/media/catalog/product/...` plus `/media/wysiwyg/...`) sits in the product page markup; the Moderna Plus studio shot came at 1200 px square with no lease.
- LG: yes. The 43UT73006LA page carries its gallery in the markup, clean white-ground front view at 2010 x 1334.
- Samsung: no. The Tab A9+ page returns a 433 KB JavaScript shell with no image URLs anywhere.
- boAt: no. Shopify `products.json` returns 18 bytes rather than a catalogue, so the Shopify route is not universal either.
- SleepyCat: data yes, photographs no. `products.json` returns 96 products with prices and image URLs, but the pillow galleries are model shots and claim graphics - the natural latex pillow has seven images and not one is the pillow on a plain ground.
A lane that reads "Samsung does not work" saves the next person a lease; "the maker route does not work" would stop them trying LG.

## A hold says what it is holding
A hold names the actual obstruction, and the heading changes when the obstruction does. A branch held on a photograph that later gets its photograph is not still "held on a photograph" - it is held on whatever is now missing, often something smaller and more specific (a listing that sells a set with no model number on the page, so the price cannot be attached to it).

## No unit price out of a listing that disagrees with itself (29 Dec, parent)
A card may not derive a per-unit or per-serve number from a listing whose own numbers contradict each other. A Duracell AA page showing a Rs 315 headline, a chip printing Rs 25 a cell, and an MRP pair of 300 and 194 is a listing disagreeing with itself; any number computed out of it belongs to the card, not to the listing. When the headline and the chip disagree, the card carries no unit price until one pack size reads clean.

## A counter shared across colours belongs to the product, not the colour
Fourth level under the rating rule. When a count is identical on sibling variants - 20,079 on the green coil and 20,079 on the yellow - it is one counter across the range, so it may not print beside one variant's price. Same shape as the shop-level average and the line-level count. The tell is the identical number, not a similar one.
Corollary: a sub-brand's packaging may not sit on a card titled with a different model code. Card the listing whose model code matches the box, or card it under the sub-brand the box names with the code in the copy.

## Which kind of fact closed a branch (29 Dec, parent)
A branch closed on a listing fact gets re-opened on a schedule, and the note says which kind of fact closed it.
- "No product clears the bar" is a fact about the market. It holds until something changes it.
- "No listing carries a product photograph", "the listing disagrees with itself on price", "the listing stopped being that product" are facts about a listing. Listings change - a maker re-shoots a pack, a marketplace re-prices, a chip gets fixed. Those are re-checked on the next price-watch pass rather than left closed forever.
Otherwise tonight's honest close becomes next year's stale shelf.
The shelf-wide tally of which kind closed which branch is `docs/notes/closed-branches.md`, regenerated by `python3 docs/notes/closed-branches.py`: 11 photo, 2 listing, 162 market as of 29 Dec.
Order photo-held work by whether the maker route needs a browser: maker pages that serve their own images run now; ones only reachable through a JS-rendered stockist wait for a lease.

## A thin listing is not an empty market (29 Dec, from Havells and Plantex)
A branch that looks empty because the listings are thin may be a fact about the market rather than a gap in the search, and the maker's own catalogue is what tells you which. Havells' Moderna Plus had no usable retailer frame and a clean studio shot on its own product page; Plantex's own store sells step ladders with hand rails and nothing with a standing platform and guard rail, which turned a marketplace gap into a market fact. Both were answered without a browser.

## Absent is not empty, in the renderer too (29 Dec, parent)
A renderer that prints "Nothing worth a card yet" when a branch has no heading is worse than one that prints nothing, because it manufactures a plausible sentence that reads as a considered judgement. A branch with no emptyHead was never judged. The fallback is now the neutral true string "Not built yet", and a branch without a heading fails the shape sweep before it can be published.

## A blurb carries no score (29 Dec, parent)
A category blurb says what the category is for and what a buyer is choosing between. It never carries a rating, a buyer count or a threshold next to a verdict word - "sell at exactly 4.2 from thousands", "top out at 4.1" - because a score in a blurb goes stale the moment a listing changes and nobody re-reads a blurb. Where a number is the reason a branch is closed, it lives in the branch note, where the check that closes the branch can see it. `docs/notes/blurb-sweep.py` measures it across all nineteen groups.

## The cheapest maker-image route: append .json (29 Dec, catalogue lane)
Appending `.json` to a Shopify product URL returns the full product record with every image at full resolution, named per variant - fourteen images on one Philips light, one per wattage. One plain fetch, no browser, no lease. Use it before any stockist route.

## Refresh scripts key by URL, never by branch plus store
A refresh keyed by file plus branch plus store collapses two picks that share a branch and a store - the two front-load washers, the two chimneys, the two induction hobs, the two purifiers, the two geysers - and writes one pick's numbers onto its neighbour. Key every row by its URL and re-derive from there. (Catalogue lane, 29 Dec 2026, caught on its own alignment check.)

## The maker route splits the photograph from the owners
The picture and the owner evidence do not have to come from the same page. Take the frame from whoever photographs the device properly - usually the maker, whose white-ground render carries no celebrity signature, no hand and no comparison panel - and take the rating and count from whoever actually sold it, on the marketplace listing for that exact model. Name both in the proof line, with the maker's own price if it differs. Only say "no rating is claimed" when no listing for that exact model carries one, and say what you checked when you do. Identity of "the same device" rests on the line name, the colour and the features both records print - never on a guessed model number. (Set by main, 29 Dec 2026, on the Dr Trust oximeters.)

## A branch intro is a sentence, the gate is a checklist (29 Dec, parent)
What a reader meets at the top of a branch says what question the branch answers, in a sentence a person would say out loud. The gate is a list of what a card must prove, and it lives in the data rather than on the page. `desc` carries the sentence; a branch without one falls back to its gate, so a gate written as a checklist of measurements is a gate that needs a `desc`. Convertible was the case that surfaced it ("the conversion modes named with the temperature range of each"), and the long lighting intros had the same shape.

## A gate asks for what a maker actually prints (29 Dec, parent)
A gate may ask only for something a maker prints. Where the maker prints the mode but no range, the gate asks for the mode and the card says the range is not printed. The requirement moves to where it can be met; it never disappears. This is the third gate rewritten on that ground, so it is a rule and not a case.

## A pooled count belongs to the listing, not the model (29 Dec, catalogue lane)
Flipkart pools ratings across capacity variants on one listing: the Samsung 236 L and 256 L fridges both read 4.4 from 47,634 because they are two variants of one listing. When a count looks implausibly large for the model, check whether the listing pools variants before treating it as the model's own sample, and have the card say so.

## The label says what the source counts (29 Dec, parent)
A card's count line uses the word the listing uses. Where a retailer prints reviews, the card says reviews; where it prints ratings, ratings; where it prints both, the card says which of the two the number is. The optional `countLabel` field on a pick carries the word and defaults to "ratings", so a card that never sets it behaves as before. A number whose source word nobody recorded stays "ratings" and is listed as a known unknown rather than guessed at - the shelf would rather carry an open question than a confident mislabel. First case: Decathlon prints "reviews" on its own product pages, so both raincoat cards say reviews.

## The publish gate, which applies before every branch's own gate (29 Dec, parent)
Deep research first, then the shelf. A card does not publish unless all five hold:
1. The maker's own spec page read in full, including whatever a plain text fetch cannot see - a JSON spec block, a script-rendered table, a suggest endpoint.
2. The branch's gate answered with a figure the maker prints.
3. The exact model identified against a second listing, so the rating and the frame belong to the same box rather than to a sibling variant.
4. The rating written with its source next to the number, or a verified statement that no count exists, made after opening the maker's page.
5. The frame judged on whether a person would recognise the product from it, with the built file checked rather than the source image.
Where any of the five fails the branch stays empty. An empty branch is a defensible state; a card that fails one of these is not. The renderer now appends the source to every count line automatically, so check 4 is enforced on the page as well as in the data.

## A spec can live where the page text does not reach (29 Dec, parent)
Two makers in this set print the number the gate asks for in a place a plain text fetch never sees. Decathlon prints waterproofing and breathability only inside a JSON spec block on the product page - the visible text carries the rating and the review count and no mm figure at all. Havells prints the whole specification table only after the page renders: its Moderna Plus lamp shows wattage, weight, dimensions, warranty and CRI >= 80 in the rendered page, while a text fetch of the same URL returns 2,240 characters with no lumens, no CRI and no warranty. So "the maker does not print it" is only a finding after the rendered page and the raw HTML have both been read. Before closing any branch on a missing printed figure, read the page in a browser and grep the HTML, not just the extracted text.

## Three routes, and what each one is for (29 Dec, parent)
Each of these cost a branch before it was written down. Use the one that matches where the fact lives.
- **A store's own search page is script-rendered; its suggest endpoint is not.** `<store>/search/suggest.json?q=<words>&resources[type]=product&resources[limit]=8` returns product handles, titles and a description fragment as small JSON, in one fetch, on any Shopify store. The search page itself returns nothing to a fetch. This is how the SleepyCat Pro travel pillow, the Femora loaf pan and the eight Ambrane SmartStrips were found after their search pages came back empty.
- **A JSON spec block (Decathlon).** Decathlon prints waterproofing and breathability only inside a JSON block on the product page; the visible text carries the rating and the review count and no figure. A text fetch of that page loses the block entirely, so read `document.documentElement.innerHTML` in a browser and match the figure there.
- **A script-rendered spec table (Havells).** Havells prints the whole table only after the page renders - wattage, weight, dimensions, warranty, CRI >= 80 - while a text fetch of the same URL returns a fraction of the page with none of it. Read the rendered page.

## A claim of absence is a claim (29 Dec, parent)
"No count is claimed" is only true if someone opened the maker's own product page and saw none. The Oracura OC450 card said the maker publishes no rating while Oracura's own page printed 4.3 from 458 reviews, so the card told a reader the opposite of the truth about a page anyone can open. Treat every "no count claimed" as unverified until the maker's page has been read in a browser - the widget is rendered by script on most Shopify stores and a text fetch shows nothing either way. When a count is found, it goes on the card with its source and the date it was read, and the note that claimed absence comes off.

## Which evidence layer a card needs, 29 Dec 2026

The layer a card needs is the one that can settle the claim it makes.

- **Effect claims** - anti-dandruff, hair fall, anything promising a change in the scalp or the hair -
  need an independent assessment as well as the label, because the printed formula cannot settle
  whether it works. A named doctor, with the video and the timestamp, is that assessment.
- **Composition claims** - sulphate-free, fragrance-free, what the surfactants are - need the printed
  composition and nothing more. The list answers the question completely; a dermatologist saying a
  shampoo is mild adds nothing to an INCI that shows an all-glucoside system.
- **Both need the source named.** A brand that publishes no ingredient list anywhere has answered the
  question by refusing to, and that is the reason it stays off the shelf.

## The rating bar for products, 29 Dec 2026

The bar is 4.2 with a real sample behind it - a thousand ratings is the comfortable sample, not the
door. It is a door and not a decision, and it is not the food bar; food and products are judged by
different numbers and borrowing one for the other is how a shelf stops being trustworthy.

- **At or above the bar:** card it if the maker prints the deciding figure.
- **Below the bar with a real sample:** card it only where the maker prints the deciding figure and no
  better-sampled product in the branch does, and say the score on the card. Araldite Standard at 4.0
  from 744 ratings is that case: 120 kg per sq cm printed by Pidilite, and the card says the rating
  is under the door.
- **Below the bar with a thin sample** (under a few hundred): hold it, and say which of the two is
  missing - the score or the sample - rather than calling both weak.
- **No count at all:** a printed-spec card is allowed and says no count is published, but only when
  the claim is compositional or the maker's figure decides the purchase on its own.

## A claimed third-party test must be opened, 29 Dec 2026

Where a card rests on a claimed third-party test - a lab report, a NABL certificate, a government
test result - the report is opened and read before the card is written. A placeholder, a sample
file, a report for a different product or a report whose figures do not match the page disqualifies
everything the page says, not just the claim it was attached to.

The case that wrote the rule: Shuunnya Care's toothpaste page advertises four NABL reports and its
only report link downloads a one-page file reading "mock 3rd-party quality report (for testing)",
with protein, purity and moisture figures. The brand came off the candidate list on that alone.

**A missing count is a fact about the page, never about the market.** The rating line for a card with no count now
renders the card's own ratingsNote, and falls back to "sold direct from the maker, no rating published on the maker
page". The old fallback said "no public rating count", which reads as a claim that nobody anywhere has rated the
thing. The Oracura case is why this rule exists: the OC200 card said the brand publishes no rating, while Oracura's
own page for the OC450 in the same store printed 4.3 from 458 reviews. A phrase the shell no longer prints must not
survive as baked text in a card either, because the next person copies the data file, not the shell.

**Three places a number hides, in order of how often they pay.**
1. **The maker's own manual or spec sheet, first.** For almost anything, the manual is the document that either
   confirms the marketing or exposes it: Philips' HX6807 frequency (31,000 brush-head vibrations per minute) is in
   its specification sheet, not the product page, and Dreame's D10 Plus Gen 2 manual prints 75 W rated power and no
   pascal figure at all, which tells you the 6,000 Pa on the page is a marketing number.
   **The regulatory filing is the special case:** it exists only for regulated devices, and where it exists it states
   performance rather than marketing. Medela's Swing vacuum and cycle rate (0 to 250 mmHg, up to 130 cpm) are printed
   in its FDA 510(k) summary K053052 and nowhere on its Indian pages;
   `accessdata.fda.gov/cdrh_docs/pdf<YY>/K<number>.pdf` is the URL shape. Do not go looking for a filing on a kettle.
2. **The body that owns the mark.** UMF grades are only real if the UMF Honey Association lists the brand as a
   licensee: `https://www.umf.org.nz/certified-brands/?s=<brand>#brands` returns brands with licence numbers.
3. **The manual or spec-sheet PDF.** Philips' HX6807 frequency (31,000 brush-head vibrations per minute) is in the
   specification sheet, not the product page. Search the model number plus "pdf" on documents.philips.com.

Where a filing gives a figure for a line rather than a model, it does not transfer. Oral-B's technical manual prints
8,800 oscillations per minute for its oscillating-rotating brushes as a line; no figure is published for the iO
specifically, so the iO card says the line figure and says it is the line's, not the model's.

**A page that answers a question with something that is not the answer cannot be used for that question.** The
listing-mismatch case: VIP's own product page for the Adept returned a Rs 750 figure that belongs to a collection
and an image that belongs to a collection, not the bag. A price like that is not corrected by hand, the page is
simply not usable for price. It sits beside the placeholder-report rule, because both are the same failure in
different clothes: a document that looks like evidence and answers a different question. Use another listing that
carries the product, and keep the maker's page for what it does print (dimensions, capacity, warranty).

**A sampling set is a different product class, and its gate answers a different question.** The 4.2 bar exists to
stop a bad product being recommended. A discovery set's job is to produce information: the amount at risk is
bounded and small, and the buyer is deliberately buying an experiment. So the gate for a sampling set is the
composition printed by the house (which fragrances, what volume each, what concentration each), the price per
millilitre, and an authorised Indian channel. The buyer score is reported on the card and is not the door, because
twenty-seven people rating a nine-millilitre set tells you almost nothing about the fragrances inside it. This is
not the below-bar exception being widened: it is a different question, and the card says which question it answers.

**Authenticity is checkable when the retailer publishes its certificate list.** Nykaa keeps a page of brand
authenticity certificates at `nykaa.com/authenticity-nykaa-guarantee`, naming the brands it holds letters for
(Glamglow, Laneige, Bioderma, Wella, Huda Beauty, L'Oreal, Smashbox, HUL as of 29 Dec 2026). A brand absent from
that list is a brand whose authenticity rests on the retailer's word alone, so the test is checkable by a reader and
belongs on the branch, not only in a note. Tom Ford is absent from the list, which is why its discovery set is not
carded. A retailer promising authenticity is not a house authorisation.

## Every rupee rate must say which of three things it is (29 Dec, parent, from the derived-figure sweep)

A figure like "about Rs 4,300 a year" is only honest if a reader can trace it to something the maker prints.
The sweep on 29 Dec found 66 of them across 50 card fields and 33 were a habit the card had assumed and then
turned into money, which nobody had decided to do. So a card that states a rate names which of the three it is:

1. **Printed dose.** The maker prints the dose or the interval, so arithmetic on it is allowed and the card names
   the input. Vim's directions print one teaspoon, about 5 ml, against a 3 litre pouch, which is Rs 0.73 a wash.
   Surf Excel's own guide prints one cap, about 60 g, so washes per pack is pack weight over printed dose, Rs 15
   a wash for the litre and Rs 9 for the five-kilo pouch. Finish prints one tablet per load, Rs 28 a tablet.
   Philips prints a three-month interval for its brush heads, so Rs 4,880 a year stands. Urban Company prints
   Rs 5,500 every two years for the Native purifier's service, so Rs 2,750 a year stands.
2. **Printed pack size.** Price over a printed pack size needs no assumption about use and is always allowed:
   Rs 90 and Rs 183 per 100 ml, Rs 178 and Rs 1,780 a litre, Rs 9 a diaper from an 86-pack, Rs 34 a pair. Coffee
   sits here too, at Rs 280, Rs 220, Rs 358 and Rs 591 per 100 g, because a per-cup figure rests on grams a cup
   that no roaster prints.
3. **Assumed habit.** The rate is the card's own: a spoon a day, a handful a day, twice a day, one load a day,
   five touch-ups, ten nappies a day, three drops nightly. Then there is no money total. The card gives the pack
   price and the pack size and says the running cost follows use. A printed one-a-day dose on a supplement label
   is a printed dose and belongs in the first category, not this one; check the label before assuming.

**Standing check before every push:** `python3 docs/notes/rate-sweep.py` lists every rate figure in every card and
branch; `--habit` narrows to the ones with no printed denominator. Classify each hit before pushing. The failure
this prevents is the same one the ratings rule prevents: a number that nobody can trace, which the owner will
catch before we do.

A maker's advice is not a printed interval. Xiaomi advises a filter change every six to twelve months and prints
no interval, so its card carries Rs 2,999 a filter and the advice, and no per-year figure. Where the interval is
missing, the card says the interval is not published rather than deriving one.

## A patch is verified by reading the cards, not the shape (29 Dec, parent)

Another lane's patch usually carries whole card bodies rather than diffs, so an apply can silently put back text that
was fixed here an hour earlier - twice on 29 Dec it restored a duplicated noise row, an "Air moved" row that repeated
the CADR, and a derived Rs 100-a-month running cost that had already come off. Structural checks pass either way.

So after every patch application, before reporting: run `tmp/checkproof.py`, `docs/notes/shelf-sweep.py`,
`docs/notes/blurb-sweep.py` and `docs/notes/rate-sweep.py`, then render the affected category pages and read them.
Re-apply whatever the patch undid, and say in the report that the patch carried older card bodies - that tells the
parent the source is sending whole cards and which fields are at risk on the next one.

## The best sample may be the maker's own site, and a price names its variant (29 Dec, parent, audit batch 1)

**Count check looks at both sides.** A marketplace listing can be the thinnest record for a product the maker sells well.
Oral-B's iO9 shows 4.4 from 9 ratings on Flipkart while oral-b.co.in shows 4.3 from 834 reviews for the same brush, so the
card cites the maker count, names it as the maker's, and says the marketplace listing is thin. Removing a product because
the wrong listing was counted is the same error as carding one on a stale figure.

**A price states the size or variant it belongs to, every time.** Three cards in audit batch 1 nearly took a wrong price
because the fetched page defaults to a different variant: the American Tourister Circurity page opened on the 55 cm cabin
variant at Rs 4,085 while the card is the 68 cm check-in at Rs 5,390; the Wakefit Elevate page opened on 6 inch variants
while the card is the 8 inch queen; the STIM interdental page opened on 6 brushes at Rs 180 while the card's 10-brush pack
is Rs 230 and was right all along. Read the variant list, match the size the card names, and only then compare.

**The price check, as a procedure rather than a care.** Open the card's own cited URL. Where the listing carries a
variant selector, pin it to the size, pack or colour the card names, and only then read the number. If the selector
cannot be pinned to that variant, the price is unverified and the card keeps what it has - a wrong price is worse than a
stale one, because it is confidently wrong and it looks like work. Note which variant was read, in the proof line, when
the page carries more than one.

## Above the bar with a thin sample (29 Dec, parent's ruling)
The mirror of the thin-sample rule. Below the bar with a thin sample is not carded. Above the bar with a thin sample is carded only where the count is stated on the card and nothing in the branch has a real sample behind it. The card says the sample is thin in its own words; it never dresses three reviews up as a verdict.
- Kept under it: SleepyCat lumbar cushion, 4.56 from 9 reviews; Sleepsia coccyx, 4.65 from 26. Both are the whole sample the product has, and the branch would be empty without them.
- Held under it: Love for White 300 TC duvet cover, 5.0 from 3 reviews. Three reviews are too few even for a branch with nothing else, and the card's own proof already said so. The branch now carries a heading naming the cover and what would bring it back.

## A price has three sources on a Shopify store, and they disagree (29 Dec, audit)
One product gave three numbers in one hour: the extracted summary block on a plain fetch said Rs 3,999 for a variant, the product record at `<url>.json` said Rs 4,449, and the rendered page said Rs 4,449 on sale. On another the record said Rs 999 while the page said Rs 899 after the store's discount.
- **The rendered page is the price.** It is what a buyer pays.
- **The product record names the variants** and their prices, which is how the size the card names gets pinned.
- **The extracted summary block is never a source.** It disagreed with both of the others.
Where the page shows a discount, the card states the price the page shows and names the variant, and never prints the MRP as the price.

## Every category names the one printed fact that decides quality (29 Dec, from Harsh)
The sharpest form of the bar, and it goes in the gate, not in a note.

- **Each category names the single printed fact that decides quality in it**, and every product in that category is judged on that fact: the roast date for coffee, the fluoride ppm for toothpaste, the loft and adjustability for a pillow, the density for foam, the grams of infusion for infused honey, the denier for a soft bag, the printed CADR and decibels for a purifier, the GSM for a towel, the fill weight for a quilt.
- **A product whose only advantage is a low price comes off the shelf.** A cheaper product stays only where it matches the deciding fact, and the card says that is why it is there. "Good value" is never a reason on its own.
- **Apply it inside the audit, not as a separate pass.** For each category: write its deciding fact into the category gate first, then audit that category's cards against it. Anything carded on price alone comes off, with the reason recorded. Anything that matches stays and says so on the card.

Worked consequence, same day: the mattress branch's deciding fact is the density for foam and the material, thickness and warranty for latex. The Wakefit foam card stays because it prints a density the others do not, not because it is cheaper; the Hybrid Latex leads on sample, price and its printed latex layer; the Ultima stands beside it with its 4.18 from 131 stated.

## How a pick is decided (29 Dec, from Harsh)
His words, in two rounds: "over just rating or middle class popularity", then "else premium with some proof of ratings also
based on your understanding". Three parts, and they are one rule.

1. **The pick is decided by the category's printed fact** - material, specification, standard, construction - and nothing
   else. A star rating, a review count and popularity are never the reason a product is the pick; on 29 Dec several of them
   turned out not even to be the product's own number.
2. **Where the cheap product does not hold up on that fact, the pick is the premium one**, and its card carries its rating
   as proof with its own sample named - this product's count, never the listing's pooled number.
3. **The card states in plain words why it beats the rest.** That reasoning is the work, not decoration. A pick is never
   hidden behind a number.

A thin sample is not a disqualifier when the fact is right: say the sample is thin and keep the product. That is the same
ruling as the thin-sample rule, seen from the other side. The card's `beat` field is where part 3 lives, and every card the
audit touches gets one that names the alternative it beat and the figure that decided it.

Worked the same day, two picks moved on the printed fact rather than on the crowd:
- Water flossers: the Oracura OC450 Pro leads on a 450 ml tank and 8 tips over the OC200's 200 ml, though the OC200's
  count is the larger.
- Pressure cookers: Hawkins' Contura leads on a 6.6 mm sandwich base with an AISI 304 body over the Classic Tall's 3.25 mm
  base, though the Classic Tall's count is much the larger.

## Photographs, and where an illustration may stand (ruling, 29 Dec 2026)

A card's picture must be of the product and unannotated. Where no photograph of that model exists anywhere, a clean
unannotated product illustration may stand, and the card says so in the same block as the specs ("Shown as: the maker's
illustration, because no photograph of this model is published").

**Artwork printed on the pack is the product; anything added over the image is not** (clarified 29 Dec 2026). A pack
shot that carries the maker's own banners - "Voted India's Softest Diaper", a 360-degree comfort badge, a mother and
baby on the pack, a model on the box - is the product as it sits on a shelf, and it counts. The test is who put the mark
there: if it is printed as part of the packaging, it stays; if it was laid over the photograph afterwards - arrows,
callouts, a price flash, a shop badge, a watermark, a comparison table - the frame is rejected. The Pampers Premium Care
pants frame is the worked example: every banner on it is printed on the pack, so it passed.

**A sibling size may stand for a size with no clean frame** (29 Dec 2026). Where the exact size has no clean photograph
but the same product in another size does, the sibling's picture may be used, and the card says which size is pictured
under the picture in the same voice as the rest of the card. What must never happen is a picture that implies it is the
size in the title, or a price and why line that reads as though it is. If no size has a clean frame, the card carries no
picture and says so.

## A ratings count comes from the page's own sentence, never from JSON-LD (29 Dec, from Harsh)

The number to print is the one the page says in words: "based on N ratings by Verified Buyers". On a listing that sells
several sizes or colours it is pooled across them, and the card then says the count is the listing's rather than
pretending it belongs to the size in the title.

`reviewCount` in the page's JSON-LD block is **not** that number. It is smaller than the ratings count on a
single-variant listing, where nothing can be pooled at all - Gillette's 60 g shave gel prints 1,138 ratings and its
JSON-LD says 86 - so it is measuring written reviews, not ratings. It must never be used to correct a ratings count.

Two cards were corrected the wrong way on 29 Dec by reading it as the variant's count, and are reverted the same day:
Wakefit ShapeSense 5 inch king back to 1,62,906 (the listing's pooled figure) and LuvLap Sunshine pram back to 13,687.
A card that shows 26,105 where the listing says 162,906 is not more accurate, it is answering a question nobody asked.

## A price is never taken from JSON-LD (29 Dec, from Harsh)

The displayed price of the pinned variant is the price, read on the page with that size, pack or colour selected. The
`price` field in the page's JSON-LD is not a source: on 48 cards it disagreed with the card, and two of those figures were
Rs 1 and Rs 58, which are not this product's price at all. A figure like that is proof the field cannot be trusted for
money.

Where a pinned variant shows no price at all, the card keeps its dated price and says on the card that it is dated.

And one visit per card carries everything: the price, the ratings count and today's date come from the same reading of the
same pinned variant, so no card mixes a price read today with a count read yesterday. When a figure has moved, the old one
stays in the proof with the date it was read, so the change is visible rather than silent.

## A card inherits whatever the page opened on (29 Dec, from Harsh)

The count defect and the wrong-variant link are one family: a card that was built from a page without pinning the
selection inherits whatever variant the page happened to open on, and every field taken from that page inherits it too -
price, count, rating, photograph and the spec rows. So the fields are either all taken from one pinned selection or none
of them is taken at all.

The test is cheap and it must run before any price is read: open the card's link and read what the page's own selectors
say is selected, then compare that with the size, pack or colour the card's title names. Two of the first three mattress
cards checked failed it - a card titled "8 inch queen" whose link opened on Double + 6 inch, and one titled "5 inch queen"
whose link opened on Double + 4 inch. A price read off those links would have been a wrong number carrying today's date,
which is worse than an old number, because the date is what makes a reader trust it.

## The rendered, pinned page is the only source for a price (29 Dec, from Harsh)

Three fields have now looked like they could be lifted without opening the page, and all three were wrong in the same way:
they are a different thing wearing the same name.
- **The JSON-LD `reviewCount`** is written reviews, not ratings.
- **The JSON-LD `price`** is not variant-safe: on 48 cards it disagreed with the card, and two of those figures were Rs 1
  and Rs 58, which are not this product's price at all.
- **The static HTML price** is a different element on the page. The Pampers Premium Care 70-pack carries Rs 1,451 in the
  static HTML and shows Rs 792 rendered, for the same pid. That one case is the whole argument: the number was there,
  looked plausible, and was the wrong number.

So a price, a ratings count and a photograph all come from one reading of the rendered page with the card's variant
pinned. Nothing is taken from the markup, from JSON-LD, or from a summary block.

**And a big move is not a repricing, it is a new recommendation.** When a price moves by roughly 40 per cent or more, the
card is not simply updated: the product is re-checked against its branch's gate to see whether it still belongs as the
pick, and if it does not, the card says so and names what should replace it, for Harsh to decide. A lamp at Rs 298 can be
the best buy in its branch on value; the same lamp at Rs 949 probably cannot.

## A unit that cannot be true is a parse error (29 Dec, from Harsh)

Any extracted figure whose two units disagree by more than an order of magnitude is a parse error, not a fact. "54 cm
(1 inch)" came out of a page read today and was passed along by the extractor as a dimension; a human caught it, a check
would have caught it for free. The same applies to a size in inches that contradicts the centimetres beside it, a weight
in kilograms with a grams figure that is not a thousandth of it, and a warranty stated in two different terms on one card.

This is the cheapest check on any number that comes off a page, and the next person writing an extractor should build it
before they build the extractor.

## A minimum quantity is a price the reader cannot pay (29 Dec, from Harsh)

Where a listing sets a minimum order quantity, the card states the first-order total, not the unit price. Farmley's chia
seeds read Rs 139 on a listing that will not sell fewer than two units, so the card's Rs 139 was a number nobody could
check out at; the card now says the minimum and the Rs 278 first order. A reader who clicks through and finds the basket
at double is the surprise that makes a recommendation feel dishonest.

## Field lengths on the card face (29 Dec)

The three-line fields are hard limits, and checkproof names the one that breaks. The `why` line truncates at three lines:
141 characters fits, 187 does not. The branch gate truncates at two: 91 characters fits, 149 does not. Write to the
limit rather than trimming after the check fires.

## The gate must ask the strongest question, not merely a printed one (29 Dec)

A gate that asks whether a fact is printed selects for informative listings, not for the best product. "A gel whose
label states what is in it" is passed by a 1.16% gel in a category where 2% is sold at a lower cost per gram of the
drug. Every gate is read back as the question it should have asked: what is the strongest formulation or construction
sold in this category, and is it on the shelf. A gate that cannot tell the best from the merely well-labelled is a gate
to rewrite, whatever the cards under it say.

Where the strongest thing sold is not on the shelf, that is its own finding, kept on a separate list: the shelf is
missing a product, which is a different fault from a wrong pick.

## A photo gap never blocks a card (29 Dec)

A card that states the facts on a plain tile is worth more to a reader than a note saying we are waiting for a photograph,
because the note gives him nothing to buy and hides the recommendation entirely. A missing photograph is now a fact
recorded on the card - the page prints one plain line saying no clean frame of this exact product exists - and never a
reason the card does not exist. Only a missing price or a missing composition can hold a card back, because those are the
two things a reader cannot look up for himself in the shop.

The corollary is strict: a photograph of a different colour, a different variant or a different SKU standing in for the
product is worse than no photograph. Flipkart's composite with a 5G badge over a Wi-Fi listing, and Samsung's gallery
serving the graphite frame for the silver model, are both that error.

## Declaring a category's parameters before searching it (29 Dec)

The owner's instruction: research every product to the best possible standard, and replace any pick where something better
is found. "Better" is not open-ended, so each category declares its parameter set before the search - five to eight facts a
buyer would actually judge that product on, specific to the category - and that list is written into this file before any
candidate is compared. A category that cannot be reduced to five to eight parameters says what it reduces to instead.

The replacement rule: a challenger replaces the incumbent when it wins on a majority of those parameters and does not lose
on any of the ones the owner has said he cares about - price fairness for what the thing is, safety, and how long it lasts.
Losing on one of those means it does not replace, however well it does elsewhere. This is what stops the sweep becoming a
hunt for the most expensive thing in the category.

Where the incumbent stays and a challenger is better on a minority of parameters, that is not a replacement, but the card
carries it as the stronger or better-value alternative in one line.

### Refrigerators: the parameter set (declared 29 Dec, before the search)

1. Capacity in litres, net, with the fridge and freezer split.
2. BEE star band and the year of the band, with the annual consumption in kWh where the maker or the label prints it.
3. Cooling type: frost free or direct cool.
4. Compressor: inverter or reciprocatory, and the warranty on the compressor alone.
5. Refrigerant.
6. Stabiliser-free voltage range.
7. Physical size: width first, because it has to go through a door and into a 60 cm gap.
8. Price.

The three that cannot be lost: price fairness for the capacity, safety (electrical rating, stabiliser range, refrigerant), and
how long it lasts (compressor warranty). A challenger that loses on any of those does not replace the pick.

## Quality decides; price only breaks ties (29 Dec, overrides the earlier rule)

The owner's words: "i am not looking for to save money but to buy the best quality product". So a dearer product that is genuinely
better replaces a cheaper pick, and the card says what the extra money buys - capacity, the compressor, the warranty, the fabric
weight. Price is for two things only: breaking a tie between two products of equal quality, and flagging a product that costs more
without being better than something cheaper. That second case is not a replacement; it is a card whose pick needs reconsidering.

The lines that cannot be lost are now two: **safety** and **how long it lasts**. Price fairness has come off that list. A product
that lasts twelve years beats one that lasts seven even at a higher price.

The reason line says why the pick is the best, not why it is good value. A pick that is only there because it was the cheapest thing
that cleared the bar is now a candidate for replacement, not a safe default.

## A gate is written after the first three reads, not before them (30 Dec 2026)

The dosa batter category caught itself twice on the same fault. The gate was written from expectation - "whether it is a fresh batter with days of shelf life or a heat-treated one that keeps for months" - and the first three reads showed that no such choice exists in India: every batter sold online is a refrigerated pouch with about a week of keeping. The card was right and the page argued with itself, in the lede, before a reader reached the card.

The rule: read three products in the category first, then write the gate from what the market actually is. A gate written before the reads is provisional and must be rewritten once they land; a category with a gate and no cards is carrying an untested claim about the market, and the reader sees it as one. Applied to hing, jaggery, millets, copper, camphor, cotton, protein powders, makhana and kombucha: each gate gets rewritten after its first three reads, and the rewrite is reported rather than done quietly.

## Slow down: three reads, and the third is the maker's own document (30 Dec 2026)

Harsh's instruction, relayed by main: do not be in a rush, research properly, then put up a product. It changes the standard of evidence, not just the amount of it.

- **Three reads before a gate, and the third read is the maker's own technical or clinical document** - the instructions for use, the spec sheet, the lab report, the clinical indications page - not a retailer's copy of the marketing line. If the maker publishes nothing, the card says that in the open and the branch stays empty.
- **No card goes up on a single retailer page plus a reason.** A category without its three reads stays empty and says so.
- **The 175-card re-read is not a patch pass.** Removing a clause from a reason is fine. Where a card stands on value, the category gets re-read and re-gated properly before anything replaces it. It takes the days it takes.
- **The LumboTrain is the shape**: maker's printed indications, a stated mechanism, sizing by measurement in centimetres, and a price at a distributor rather than an import markup. The same standard applies to a Rs 200 object.

Reporting stays fast: each replacement goes to main as it lands.

## The card face is three plain lines (30 Dec 2026)

Harsh: "its fine if you briefly describe what its features are in simple language in 2-3 line max dont waste lot of time of anyone app should be simple to use".

- **The reason on the card face is at most two or three plain sentences** - what the thing is and what it actually does. No essay, no mechanism explained twice, no paragraph a reader has to work through.
- **The depth moves, it does not disappear.** The reads, the sources, the lab report number and the evidence class stay behind "How this was checked", collapsed. The card stays simple; the proof stays available.
- **This is not permission to card something unread.** A properly read card should still read as three plain lines; the work is in the panel, not the face.
- **Applied backwards.** Any reason that would run past three lines gets cut to what the object is and does, with the rest moved into the panel. `checkproof.py` now reports the count of reasons over 95 characters (about where a fourth line starts) so the pass has a number attached; 150 characters remains the hard truncation failure.

## A one-fact card is a worklist item, not a survivor (30 Dec 2026)

Cutting the face exposed the real problem: some cards read thin once the padding is gone because they were never standing on a comparison. The Omron 7124's whole case is "inflates only as far as the reading needs"; the Kore dumbbells' is "hex shape stops them rolling".

- **When the re-read reaches a category and finds a one-fact card, there are two outcomes and never a third**: a comparison against something real that justifies the pick, or replacement. Leaving it up because it survived the cut is not allowed - a shelf of decisive-looking sentences with nothing behind them is worse than a long paragraph that at least shows the reasoning.
- **Tracked separately from the cuts.** `python3 docs/notes/face-pass.py --one-fact` prints the count per group; the count goes to main with the replacements, because this list, not the face count, is the re-read's real worklist.
- **Order unchanged:** the face count reaches zero before any new category opens.

## The rating floor (30 Dec 2026)

Harsh opened the BigBasket page for the batter card himself and found 3.8 from 3,916 ratings and 279 reviews. The card had been built on the label and the rating was never looked at. The shelf has been caught on price before; this was the first time it was caught on something else, so the rule gets teeth.

1. **Any product with a rating aggregate must clear 4.0 with at least 1,000 ratings** - or the product's whole lifetime count where that is smaller - before it can be carded. Below that it is not the best in its category whatever the label says.
2. **The rating, its count and the platform go on the card face** as one of the facts, the way size bands and indications do. A reader should see that the pick is also well regarded by the people who bought it.
3. **Where a product has no rating aggregate** - a maker's own store, a small brand - the card says so in the open. Absence is a fact and is allowed; silence is not.
4. **Check the rating on the platform the link goes to, at the same time as the price**, and re-check it whenever the card is revisited. A rating is as live as a price.

State of the shelf at the rule's introduction (data-level scan, 30 Dec 2026, before any verification): 0 cards below 4.0 after the Rishta pull, 38 cards at 4.0 or above but with fewer than 1,000 ratings on the stored figure, 95 cards with no rating at all of which 72 carry no note saying so. The 38 and the 72 are the worklist; the numbers are from the data, not re-read from the platforms, and each gets verified as its category comes up.

## How to state a rating that does not exist (30 Dec 2026)

The 72 silent cards are the ones that would catch the shelf again, because silence about a rating reads as a rating. Three instructions from main, and the method that makes them true rather than plausible:

- **Each silent card gets a line** saying what the rating situation is: no aggregate on the platform the link goes to, a maker selling direct with none, or a count too small to mean anything.
- **Thin-volume cards keep the count on the face** - "4.6 from 60", never a bare 4.6.
- **Every stored figure is re-verified on the platform the link goes to**, on the same read as the maker's document. Live beats stored, and the card changes.

**Method, because a page that shows no rating is not the same as a page with none.** A text fetch of a Shopify store returns the price and variants and often no reviews at all, and that silence can be the extractor rather than the page. So: fetch the page, then open it in the cloud browser and look for the reviews widget (Judge.me, Loox, Stamped, or the marketplace's own block). Two independent reads that both show no aggregate justify the line "no rating aggregate on the product page, read 30 Dec 2026". One read justifies nothing, and a marketplace listing (Amazon, Flipkart, BigBasket, Blinkit, Zepto) almost always has one, so silence there means the read failed, not that the rating is absent.

## Which read surfaces a rating, tested 30 Dec 2026

The re-read batches by category, so the cost is the fetching. What each route actually returns, tested on the dental category's own links:

- **Marketplace listing pages** (Amazon.in, Flipkart, BigBasket, Zepto): the text fetch returns the price and, on BigBasket and Zepto, the rating and count. Flipkart's fetch has so far come back without the rating text even where the page carries one, and Amazon's is hit and miss, so a rating that must be verified is read in the browser when the fetch is silent.
- **Shopify maker stores** (oracura.in, himalayawellness.in, hyggelife.in, rforrabbit.com, mothercare.in): the fetch returns "Pricing & Reviews", the price and the variants, and no rating at all - even where a reviews widget is on the page. A silent fetch here is not evidence of no rating; the page has to be opened.
- **So the rule for the batch**: fetch every URL in the category in one pass, take the ratings the fetch gives, and put only the still-silent ones through the browser in a second pass. Record which platform needed the browser, because the same platform will need it every time.

## Which rating governs (30 Dec 2026)

A maker's own store rating is a self-selected sample: the people who bought direct from the brand, the most loyal slice of its customers. A marketplace aggregate is a broader crowd, including people who bought on price and people who returned it. So:

- **The governing rating is the marketplace aggregate**, and it is the number the 4.0 floor is judged against. Where the link goes to the maker's own store, the marketplace figure still governs if one exists.
- **The maker's own figure is shown labelled and never governs** - "SleepyCat's own store shows 4.75 from 1,827" is context, not a pass.
- **Where no marketplace aggregate exists**, the card says so and the maker's figure carries the weight, with that stated in the same line.

Worked on the two SleepyCat cards: the pillow now carries 4.3 from 3,220 on Flipkart as its rating, with the direct-store 4.75 from 1,827 labelled as secondary; the Hybrid Latex carries 4.2 from 6,181 on Flipkart against 4.77 from 3,076 direct. Omron the other way: 4.3 from 67,625 on Flipkart governs, and the maker's 4.9 from 323 does not.

**The typo check that found the one real error**: the same count printed twice with two different scores means one of the two is wrong. Wakefit's 4.3 against 4.4 on 8,173 was that, and the card now shows the lower pending a browser read.

## Amazon is unavailable to this account (30 Dec 2026)

The browser refuses amazon.in outright - "temporarily unavailable in Instinct while the team works with Amazon" - so an Amazon link cannot be verified in the browser, and the text fetch returns review counts without the star score. That means:

- **Where a card's only marketplace is Amazon**, the score cannot be read today. The card says that in the open: what was readable, and that the marketplace aggregate could not be read.
- **Where Flipkart also lists the product, Flipkart governs** and is read in the browser (its page carries "Ratings and reviews / 4.3 / based on 8,175 ratings by Verified Buyers").
- **Do not treat an Amazon count without a score as a rating.** It is half a fact and it does not clear anything.

Flipkart reading recipe, working: navigate in the cloud browser, then evaluate `document.body.innerText`, search for "Ratings and reviews", and take the score and the count that follows. The text fetch of a Flipkart page returns no rating at all, so the browser is the only route there.

## A flag has a deadline (30 Dec 2026)

A card held back because the marketplace listing does not print the card's model name is in limbo, and limbo is not allowed to be permanent.

- **Every flagged card carries its flag date and a pull date two days later**, in its rating line.
- **Within those two days, confirm the SKU**: the maker's page usually prints the exact model or variant name, and matching that against the listing settles it without a judgement call.
- **If the maker's page prints no model name either, the two cannot be matched** - that is a pull with the reason stated, not a flag held open.
- **At the deadline with no confirmation, the card comes down.** A card that might be about a different product is not a recommendation.

Open flags at 30 Dec 2026, both pull-by 1 Jan 2027: SleepyCat's GOLS latex topper (Flipkart 2.8 from 6 on a listing that does not name GOLS) and The Sleep Company's Smart Ortho cervical pillow (Flipkart 3.7 from 64 on a SmartGrid listing that does not print the model).

## A gate that cannot be passed is a broken gate, not a strict one (30 Dec 2026)

The research lane brought back three home-gym gates that no product in the Indian market can meet, and the fix is to move the gate onto a fact that exists while keeping the bar where it is.

- **Blocks**: density in kg/m3 is printed by nobody - Strauss prints "high density" and no number - so the gate is now the printed maximum load in kilograms, the printed dimensions in centimetres and the foam grade. Gorilla Sports prints "Maximum Load 150 kg", 23.5 x 15 x 8 cm and EVA: that is the shape the gate accepts.
- **Benches**: maximum user weight including the lifter, pad thickness and base material, plus a warranty term. Cult prints 350 kg including user, high-density foam on a 12 mm plywood base, Rexine. The pad question is answerable through thickness and base rather than density.
- **Bars**: tensile strength in PSI, maximum load in kilograms, and a warranty against bending. Cockatoo's ARES answers all three - 190,000 PSI, 680 kg, 28 mm shaft, needle bearings, one year plus a lifetime against bending - so that gate needed no softening, only a product on sale with a buyer record.

Two of my own notes were out of date and are corrected rather than deleted, with the date: "no bar prints its tensile strength" is false, and "no bench clears four stars on a real sample" is stale since Cult is 4.3 from 374 and Powermax 4.2 from 67.

The same test applies to the audio branches, which carry no gate at all: a branch with no gate cannot be judged, and the gate gets written after its first three reads like every other.

## Audio: four gates, and the measurement beats the crowd (30 Dec 2026)

Eleven products read across four branches, from maker specification pages, with live Flipkart figures for all eleven. The gates written from those reads:

- **Earbuds**: driver size, ANC depth with the state it was measured in, codec set, battery hours with ANC on.
- **Headphones**: driver size, battery hours with ANC on, and whether the maker prints a measured response.
- **Speakers**: driver configuration, printed power in watts and battery hours, with the maker's claim marked as a claim.
- **Soundbars**: driver configuration, printed power, channel count, and whether a measurement exists beyond the spec sheet.

**The rule the branch turns on**: in audio the crowd score and the measured performance disagree more often than they agree. The Sony WF-1000XM5 sits at 4.2 from 831 while the Samsung Buds3 Pro sits at 4.5 from 1,379, and the lab ANC measures go the other way - 8.7/10 for the Sony, 7.6 for the Samsung. Where they disagree, the measurement wins and the card says so; a gate that tested only the crowd score would recommend the weaker product at the thing earbuds are bought for. This is the opposite of the restaurant shelf, where the crowd is the only evidence there is.

**A printed claim is not a measurement**: SoundGuys measured the Marshall Emberton II's battery as falling short of its 30-hour claim, so a card that quotes the claim must say it is a claim.

## The standing bar: best quality, best ingredients, best parts (30 Dec 2026)

Harsh's words tonight, and they override the earlier bar: "every product on shelf must be high quality and best ingredients" and "or parts".

- **What it means.** A card must be the best-quality option in its branch on the thing that actually matters: the ingredients for anything that goes on the body or in it, the parts and materials for anything you own. Clearing a gate is no longer enough - the gate is the floor, not the bar.
- **Where nothing in a branch reaches it**, the branch stays empty with the reason, as now.
- **The 307 cards already up are re-audited against it.** Anything merely adequate comes off. The NIVEA Body Milk at Rs 359 in body-and-bath is the example he had in mind.
- **Not a purity spiral.** "Best ingredients" means the card can name what is in it and defend why it beats the alternative. A cheap product with a short, good ingredient list beats an expensive one with a long, mediocre list. Price is not a proxy for quality and neither is the brand.
- **Re-audit order:** body-and-bath and personal care, then electronics, then kitchen. Reported as cards reviewed, kept, pulled, with the reason for every pull.
- **Body lotions are with a separate deep-research task**: leave that branch alone, card nothing there, until it reports.

## The bar, restated: what may be on the shelf at all (30 Dec 2026)

**His words, 30 Dec 2026, verbatim:** "every product on shelf must be high quality and best ingredients" and "or parts". Then, when he asked what makes us put any product up: "but dont randomly put naything" and "take as much time you want".

**The four points below are mine, derived from his words, not his.** Written by the coordinating agent, 30 Dec 2026. Where they and his words differ, his words govern.

1. A card goes up only if it is the best option in its branch on what is actually inside it, or on its parts where the thing has no ingredient list. Clearing a gate is the floor, not the reason. Price is not a proxy for quality, and neither is brand: a cheap short good list beats an expensive long mediocre one.
2. Every claim on the card must be visible on the page it was read from. A rating needs a review count behind it that a person can see. A placeholder number is not a crowd. A struck-through list price is not evidence of value.
3. If a number cannot be read on a rendered page, the card either carries no number or says plainly that it is unverified. It never carries the number alone.
4. The card must state, in a line he can read, why this product and not the other one. If that line cannot be written honestly, the card should not exist.

**The test before anything ships:** would he trust it if he opened the page? That question catches a rating with no reviews behind it, a figure read off listing text rather than a rendered page, and a photo that contradicts the spec. All three happened tonight.

**In force now:** a full re-audit of every card at source, removals allowed and additions not, until he lifts the freeze.

## A page and a listing that disagree on a count: neither figure goes on the card (31 Dec 2026)

The Coirfit Biolife 7-Zone latex mattress printed 4.1 from 11 on its product page and 4.1 from 259 on the tile for the same product, in the same session. That is not a rounding difference and it is not a stale cache; it is two populations, and a card that picks one of them is claiming a crowd it cannot see.

- **When the page and the listing disagree on the count for the same product, the card carries neither figure until the disagreement is resolved.**
- **It never goes up on the higher of the two.** The larger number is the one that flatters the product and the one most likely to be a pooled or borrowed figure.
- **Resolving it means finding which population the page is counting** - a single variant, the whole family of sizes, or a rating count versus a review count - and saying so on the card, as the cards for the iO9 and the Minimalist shampoos do.
- **If it cannot be resolved, the card carries no count** and says what the page does, never what the market does.

## Makers that print no model or variant name are unmatchable by construction (31 Dec 2026)

A card has to be followable to a purchase: the maker's page has to print the model or variant, and the listing that carries the count has to print the same name. A maker that prints no model name anywhere cannot pass that test for any of its products, so the branch search should skip it rather than rediscovering it one product at a time.

Known so far, kept as a standing list:

- **SleepyCat.** Its product pages are headed by product family only ("Natural Latex Mattress Topper") and sell by size and thickness. Its Flipkart listings are titled by the family too, so nothing ties a listing to a variant. Read 31 Dec 2026.

## A listing whose spec table contradicts its own title cannot be carded (31 Dec 2026)

Kartona's cervical pillow is titled as a memory foam orthopaedic pillow and its own spec table lists the type as "Foot Support". Whatever the count, a listing that does not describe its own product cannot be followed to a purchase, so it cannot carry a card. Same list as the unmatchable makers, different failure: the listing is matchable but not truthful about what it is.

## A category is not a spec (31 Dec 2026)

Main's test, 31 Dec: a card that says "memory foam with a cool-gel layer" says nothing, because a thousand pillows on the same aisle would answer to the same sentence. What a card needs before it can be called best in its branch is a printed material fact: **foam type with a density, or a certification, or a named cover composition.** A crowd is evidence that the shape works; it is not evidence that the material is good, and for anything you lie on or put on your body the material is the product.

Neither latex nor a certification is required. A printed spec is.

## Text-burnt gallery: a named rejection class (31 Dec 2026)

A marketplace gallery where every frame carries headline text burnt into the image is unusable for a card photo. Cropping cannot remove text that sits across the product, and an image with a slogan on it is not a picture of the thing being sold.

- **Record it as the reason**, by this name, in the card's photo note and in this file. A card that quietly never got a photo is indistinguishable from a card nobody looked at.
- **The route out** is a maker's own press or product image, which is usually clean, or a photograph of the pack.
- **A card that stays photo-less past its named deadline comes off the shelf.** A card with no image on a shelf built to be looked at is an unfinished card.

## The photo floor has one named exception (31 Dec 2026)

A card may ship without an image **when the maker's own asset is below the 800 px floor and no compliant alternative exists.** Upscaling stays banned: an upscaled photograph misrepresents the resolution of the evidence, and that is not negotiable.

- **The card says so, in the evidence note, in the same terms as a fact the maker does not print:** "The maker's own product photography is 1080 x 781, below the shelf's floor; the card carries no image rather than an upscaled one."
- **It is not a placeholder and not a hole.** A sentence that names the pixel count, the floor and the choice is information; a blank image slot is not.
- **The exception does not cover a sourcing problem.** A text-burnt marketplace gallery, or a maker image nobody has found yet, keeps its deadline and comes off if no image arrives: those are sourcing failures with a route out. This exception covers the case where the maker photographs the product at a size that will never clear the floor.
- **The recommendation is worth more than the picture.** A card that is right on price, standard and materials, with the SKU confirmed at the maker, is useful without a photograph; a photograph would make it nicer, not truer.

## The maker's own gallery can be text-burnt too (31 Dec 2026)

The route out of a text-burnt marketplace gallery is the maker's own product image, on the assumption that a maker's photography is clean. Check that assumption instead of trusting it: Plum and Pilgrim both publish image sets where every frame is a headline or comparison card, so the named route out does not exist for those products.

- **Read the maker's whole image list before calling the route closed or open.** On a Shopify store the product's `.js` endpoint returns every image URL without a browser fight.
- **A retail pack shot is only a route when it shows the card's own variant.** Nykaa's Plum pack shot was the 30 ml bottle against a 20 ml card, with a burnt banner besides.
- **When the route out does not exist, the deadline is the answer.** The card comes off; it does not become a second photo-floor exception. The exception is for a maker photograph that is too small, not for a gallery nobody can source a clean frame from.

## Main's ruling on the photo exception: no compliant image at all, and a branch bound (31 Dec 2026)

The distinction that governs is between a card that has no compliant image and one whose image has not been found yet. Plum and Pilgrim turned out to be the first kind: the maker publishes only creative frames, so there is no asset to find and never will be. That is the HyFlex condition reached a different way, and pulling those two while keeping the glove would have been a rule about how the finding was reached rather than about what is true.

- **The exception reads:** a card may ship without an image when no compliant image exists from the maker, whether because the asset is below the floor or because the maker publishes only creative. **The card says which**, in the evidence note, in the same terms as a fact the maker does not print. HyFlex says its photography is 1080 x 781; Plum says the maker publishes only creative and the retailer's pack shot is a different size; Pilgrim says the same plus that the retailer frame is text-burnt.
- **The reason goes in the evidence note, never in a spec row.** The page already prints one plain line where a photograph would be. A "Photo" row in the spec table is an internal note sitting in the field a reader reads for facts about the product, which is the same leak as a "not printed" row.
- **The bound:** if photo-less cards in a branch reach five per cent, the branch stops taking the exception and the cards come off instead. Three of three hundred is a gap; fifteen would be a shelf that does not do its job.

## The headline price is the listed price; a deal is a fact with a date (31 Dec 2026)

Main's ruling, 31 Dec, after the Bosch GLM 400 card came up carrying neither number its page showed: where a listing shows a selling price and a promotional price beside it, the card carries the **listed selling price** and the proof names the deal and what it is conditional on.

- **Why:** a deal price is conditional and it expires. A card whose headline is a Wow Deal price becomes wrong the day the promotion ends, silently, with nobody editing it. A card whose headline is the listed price stays true, and the deal is a fact with a date on it.
- **No sweep is needed** for cards that already carry the listed price and name the deal.
- **What the proof must say:** the deal price and the condition, so a reader about to buy sees the better number where the evidence lives.
