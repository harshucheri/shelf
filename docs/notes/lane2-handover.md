# Lane 2 handover - electronics, furniture, tools and hardware

Author: the lane that owned data/groups/electronics.json, furniture.json, tools-and-hardware.json.
Branch head at expiry: 8d3f304, built on origin 7644bc2. Nothing was ever pushed: this environment has no git credential
(`fatal: could not read Username for 'https://github.com'`), so the work exists only in the attached bundle and the
attached JSON files.

## How to take this work
    git fetch /path/to/lane2-handover.bundle lane2-handover:lane2-handover
    git merge lane2-handover          # or cherry-pick, the files are self-contained

The bundle contains every commit below. The three group files are also attached separately as JSON, as are the eight
card images, so the work can be rebuilt from files alone if the bundle is awkward.

## Commits, oldest first
- sofa card (Wakefit Solatio), ladder card (Plantex, dimension drawing), maker-direct pass on ladders and sofas
- weakness paragraphs reordered to open on the product's own failings
- empty headings split into four states; MRP rows removed from seven cards
- desk card (Wakefit Shea), wardrobe card (Wakefit Twill), helmets split into riding (IS 4151) and site (IS 2925)
- safety cards: Studds Raider, Karam PN 581(T), Karam FT406 gloves, Karam FT161 goggles
- counts attributed and dated; Plantex ladder re-read (12,536 -> 12,556)
- countLabel carried on the three Wakefit cards; sofas blurb rewritten
- all 23 category blurbs rewritten with no scores, counts or answered-claims

## Card images (all 1200x1500 on white, in the bundle at these paths)
photos/p6/sofa-wakefit-solatio-1.jpg      Flipkart Solatio listing gallery
photos/p6/ladder-plantex-6step-1.jpg      Plantex dimension drawing, rival column and headline cropped, labelled as a diagram
photos/p6/desk-wakefit-shea-1.jpg         Flipkart Pumic Grey listing, matched on WSTSHEAPG
photos/p6/wardrobe-wakefit-twill-1.jpg    Flipkart Twill listing, matched on WWRB2DTWILLCW
photos/p6/helmet-studds-raider-1.jpg      Flipkart Raider listing, white ground
photos/p6/helmet-karam-pn581-1.jpg        karam.in own photograph
photos/p6/goggles-karam-ft161-1.jpg       karam.in own photograph
photos/p6/gloves-karam-ft406-1.jpg        karam.in own photograph

## The six lessons, so they are not redone
1. The maker's page carries the sample as well as the spec. Wakefit's Solatio reads 4.3 from 706 on Flipkart and 4.4
   from 1,892 on wakefit.co at the same Rs 19,265. Maker-first for anything sold direct.
2. Counts come at three levels: shop-wide, line-level, SKU. The Twill reads 8,902 / 8,907 / 8,899 across three
   variants - one counter, not three samples. Test: two variants of one line, compare counts.
3. No MRP survives. None of the seven removed could be shown to have been charged at that price. Replace with a range,
   a launch price, or a dated snapshot - never with a judgement of value.
4. Model codes decide images. WWRB2TWILLCW and WWRB2DTWILLCW are different SKUs (one has the drawer); a render of the
   wrong variant reached a card once. Match the code in the image filename, and look at the frame before shipping it -
   a Flipkart gallery strip carried a Vega helmet beside the Studds one.
5. The maker-image route is per maker, not per platform. LG publishes its gallery in the page markup
   (/content/dam/...); Samsung returns a JavaScript shell with no image URLs on both its product and buy pages; boAt's
   Shopify products.json returns 18 bytes. Try the markup, treat absence as the finding.
6. Safety gear is judged on the standard, not the count. Karam's PN 581(T) has IS 2925 and EN 397 and no reviews at
   all; Studds' Raider has IS 4151, three published plant licence numbers and 5,308 ratings. Both are carded, and the
   card with no reviews says so on its face.

## What is left
- Five branches held on a frame, each naming its product: phones/mid-range (Nord CE4 lite), phones/budget (Note 14 Pro
  5G), laptops/laptops-gaming (Lenovo LOQ), tablets/android (Tab A9+ 4/64 silver - needs a browser, Samsung's markup
  is empty), audio/soundbars (Aavante 1550 Plus).
- tvs/led is held on a listing rather than a picture: LG's own page gives spec and a clean front view of the
  43UT73006LA, but no listing found names that model with a price.
- About 40 furniture and tools branches have only had a marketplace read. The maker-first sweep is the biggest
  remaining value; it produced the sofa, the wardrobe, the desk and three safety cards.
- Three branches are not built (charging, gaming chairs, fittings) and three record that only the wrong kind of product
  exists (portable SSD, NAS, metal coffee tables).
