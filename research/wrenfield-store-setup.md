# Wrenfield: where the store stands

Updated 17 Dec 2026 (evening). Dollars only.

## Decisions made

- **Brand name:** Wrenfield. Domain not bought yet. US trademark search not done.
- **Store:** new Shopify store, handle `d7kcqj-qh`, Basic plan, currency US dollars, USA market added. Shopify Payments set up as Retail, Beauty products. Claude's Shopify connection points at this store.
- **Hero product:** the electric horsehair toothbrush. The user chose electric over manual: few competitors and a high price.
- **Utensil set:** on the store mainly for trust and as an upsell, not as a main ad.
- **Supplier app:** DSers, linked to the store, prices shown for US.

## Products in DSers (from the user's screenshot)

| Product | Supplier cost | Store price | Left before ads | Mark-up |
|---|---|---|---|---|
| Horsehair Bristle Electric toothbrush | $28.95 to $29.18 | $144 | About $110 | 4.9 times |
| Horsehair Replacement Brush Heads (4-pack) | $14.99 to $21.02 | $59 (raised from $40 on 19 Dec) | About $36 to $42 | 2.8 to 3.9 times |
| Acacia Wood Utensil Set (7-piece) | $31.89 | $99 | About $64 | 3.1 times |

Left before ads = price minus supplier cost minus card fee (2.9% plus $0.30). Shipping not included: the AliExpress listings showed free shipping, not confirmed inside DSers.

## Supplier listings

- **Toothbrush and heads:** AliExpress seller "All-win Appliance Store" (a trader). Toothbrush listing had 6 sold and 1 review. Heads listing had 25 sold and 3 reviews. Head options are named by model: YT-10 HorseHair, BE5618Z HorseHair, plus castor oil, charcoal and S1808 options that are not natural bristle.
- **Utensils:** AliExpress seller "Galore Home Store", 7-piece acacia set. DSers showed stock of 6.

## Still open

1. **Head and handle match.** Not confirmed which horsehair head (YT-10 or BE5618Z) fits the toothbrush. Ask the seller.
2. **Sample.** None ordered yet. Needed to check bristle softness, shedding and build.
3. **Handle material.** The listing's auto-written overview says "bamboo head and ABS handle". ABS is plastic. Do not say "plastic-free" or "solid bamboo handle" until the seller confirms.
4. **Utensil stock is low** (6). Check it holds or find a second supplier.
5. **Utensil whisk material.** May be silicone or metal, not wood.
6. **Product photos.** The products have no images yet.
7. **Copper bottle.** Not added yet.
8. **Domain and trademark check** for Wrenfield.

## Next steps (user's order)

1. Website: draft theme, the user publishes it. Hero is the electric toothbrush, heads as the refill, utensils and bottle as add-ons, plus an advertorial page template.
2. Pricing and bundles.
3. New ad account linked to the pages.
4. Ads after that.

## Wording rules for the store

- Say: natural horsehair bristles, bamboo brush heads.
- Do not say: plastic-free, protects hormones, prevents cancer, anti-fluoride claims.
- Do not reuse competitor names, photos, numbers or wording.

---

## Product page draft built (19 Dec 2026)

Saved on the Horizon theme as a draft version. **Not published.** Built from `wrenfield-pdp-plan.md`, styled close to Primals (white page, bold condensed headings, bright green buttons).

**Changed in Shopify**

| What | Before | Now |
|---|---|---|
| Toothbrush title | Horsehair Bristle Electric Toothbrush | Wrenfield Horsehair Sonic Toothbrush |
| Toothbrush options | One default variant, $144 | "Bundle": 1 Brush $144 · Brush + 4 Extra Heads $193 (was $203) · 2 Brushes $268 (was $288) |
| Toothbrush page template | Default | `product.toothbrush` |
| Toothbrush status | Draft | Draft (switched to active for a few minutes to check the page, then back) |
| Theme look | Black on white, Inter font | Deep green text, Fjalla One headings, Archivo Narrow body, green buttons |

**Page order:** buy box with fold-out panels → research strip → problem (2.3 million) → eco trap → solution → comparison table → history → in the box → 60-night trial → FAQ (10) → "Complete the set".

**Theme files added:** `sections/wf-split.liquid`, `wf-cards.liquid`, `wf-compare.liquid`, `wf-faq.liquid`, `snippets/wf-head.liquid`, `wf-icon.liquid`, `wf-styles.liquid`, `templates/product.toothbrush.json`, `DESIGN.md`. One line added to `layout/theme.liquid`.

**Still to do**

1. Product photos: none on the product yet. Four photo slots on the page show a grey box with a note.
2. Map the two new bundle variants in DSers (brush + heads listing; brush x2).
3. Confirm on the sample: soft bristles, IPX7, 5 modes, which refill head fits.
4. Write the refund policy so it matches the 60-night trial.
5. Old product description still says "bamboo handle". The listing says the handle is ABS plastic. It is hidden on the new page but still in Shopify.
6. Left off the page until known: delivery time, warranty length, free shipping line, mode names, where the horsehair comes from.
7. Real reviews: none yet, so the page uses the research strip.

---

## All pages and photos built (19 Dec 2026)

The first product page draft was published to the Horizon theme on the user's say-so. This second round is saved as a draft version and waits for the user's yes before publishing.

**Pages**

| Page | Template | What is on it |
|---|---|---|
| Home | `templates/index.json` | Banner → research strip → the toothbrush → the problem (2.3 million) → video slot → range (3 products) → 60-night trial → FAQ |
| Toothbrush | `product.toothbrush` | As before, now with photos and a 4-slot video strip after the solution section |
| Brush heads | `product.heads` | Buy box → refill section → FAQ (4) → "Complete the set" |
| Utensil set | `product.utensils` | Buy box → kitchen section → care section → FAQ (3) → "Complete the set" |

**New theme files:** `sections/wf-hero.liquid` (banner), `sections/wf-videos.liquid` (video strip; upload a video per slot in the theme editor, never autoplays). `wf-cards` cards can now carry a link.

**Photos (Higgsfield, Nano Banana Pro, 2 credits each, 17 made, 14 kept)**

Reference photos came from the user's earlier listing screenshots. The three AliExpress links could not be read (login wall), and it was not bypassed.

| Product | Photos on the product |
|---|---|
| Toothbrush | hero, bristle close-up, shelf, in the box, rinse, woman brushing, counter (7) |
| Brush heads | four in a row, four in a dish (2) |
| Utensil set | flat lay, crock by the stove, cooking (3) |

Also in Shopify Files: `wrenfield-home-banner.png`, `wrenfield-plastic-bristles.png` (page sections only).

**Photo caveats**

- These are AI pictures made from supplier photos. Swap in real photos when the sample arrives.
- The hero shows mode names printed on the handle. The model guessed them. Check against the real brush.
- The counter photo has one extra brush head in the cup.

**Also changed in Shopify:** brush heads product now uses `product.heads`, utensil set uses `product.utensils`. All three products were switched to active for a few minutes to check the pages, then back to draft.

**Still to do (added)**

1. Videos: four empty slots on the home page and the toothbrush page.
2. Heads page says "Made for the Wrenfield Horsehair Sonic Toothbrush". Confirm the fit on the sample before going live.
3. Menu still has the default Home / Catalog / Contact links and the "Welcome to our store" bar.

---

## Toothbrush gallery swapped to the product set (19 Dec 2026)

On the user's yes, the seven first-batch photos were taken off the toothbrush product and six new ones put on. The old ones are still in Shopify Files and still used in the page sections.

| Order | File | What it is |
|---|---|---|
| 1 | `wrenfield-brush-studio.jpg` | Studio shot, brush and three spare heads |
| 2 | `wrenfield-brush-details.jpg` | Labeled details |
| 3 | `wrenfield-brush-horsehair.jpg` | Bristle close-up, "Natural horsehair. Not nylon." |
| 4 | `wrenfield-brush-vs-nylon.jpg` | Nylon head next to horsehair head |
| 5 | `wrenfield-brush-box.jpg` | What's in the box |
| 6 | `wrenfield-brush-in-hand.jpg` | In hand |

Text on the photos was added with a script in the store fonts (source images and script are not kept in the repo). Prompts are in `wrenfield-photo-prompt.md`. Seven phone-style photos were also made and not used yet.

Claims on the photos to confirm on the sample: waterproof handle, 5 sonic modes, USB-C charging.

---

## Brush heads, utensils and page photos redone (19 Dec 2026)

Same treatment as the toothbrush: studio product shots with labels added by script.

| Product | Gallery order |
|---|---|
| Brush heads | studio row, labeled details, "A fresh head every 3 months", nylon comparison (shared with the toothbrush), in hand, dish |
| Utensil set | crock studio shot, 7 pieces named, grain close-up, plastic vs wood, care, in hand, crock by the stove, cooking |

Page sections now use: `wrenfield-home-banner-3.jpg` (home banner, 21:9; the banner now keeps the photo's shape on wide screens), `wrenfield-brush-glass.jpg` (the toothbrush / the fix), `wrenfield-plastic-brush-worn.jpg` (the problem), `wrenfield-brush-flatlay.jpg` (in the box), `wrenfield-brush-evening.jpg` (60-night trial), and the three studio shots on the home page range cards.

First-batch photos are no longer on any product. They are still in Shopify Files.

## Top of the site redone (Dec 19)

Saved as a draft on the Horizon theme. Not live until published.

| Part | Before | Now |
|---|---|---|
| Top bar | "Welcome to our store", white | Dark green bar, 3 rotating lines: "60-night trial on every toothbrush" (links to the toothbrush), "Natural horsehair bristles. Not nylon.", "4 brush heads in the box. About a year of brushing." |
| Logo | Plain text | WRENFIELD wordmark image (`wrenfield-logo.png`, white version `wrenfield-logo-white.png`) |
| Menu | Home, Catalog, Contact | Home, Toothbrush, Brush Heads, Utensil Set, Shop All, Contact. Centered, uppercase heading font |
| Header | No line | Thin line under the header |
| Under the banner | Nothing | Trust strip (`sections/wf-strip.liquid`): Horsehair bristles, not nylon / Bamboo brush heads / 4 heads in the box / 60-night trial |

Notes:
- The menu is store data, so the new menu links are already live. Nothing was removed, "Catalog" was renamed "Shop All".
- No free shipping, delivery time or review claims were added.
- This draft also still holds the earlier unpublished page photos and banner fix.

Published to the live Horizon theme on Dec 19 (top of site, page photos and banner fix).

## Cart upsells and Shipping Protection (Dec 19)

Saved as a draft on the Horizon theme. Not live until published.

| Part | What it does |
|---|---|
| Upsell cards ("Add to your order") | Up to 2 products not already in the cart, each with an Add button. Order: Brush Heads $59, Utensil Set $99, Toothbrush $144. Heads are skipped if the "Brush + 4 Extra Heads" pack is in the cart |
| Shipping Protection switch | Off by default. Customer turns it on, $4.95 is added. Turn it off, it is removed. Removed by itself if it is the only thing left in the cart |
| Where | Cart drawer and the cart page |

Shipping Protection product: `gid://shopify/Product/11472739238226`, handle `shipping-protection`, variant `56041414230354`, $4.95, status Unlisted (not shown in Shop All or search), no shipping needed, not a DSers product.

Theme files: `snippets/wf-cart-extras.liquid`, `assets/wf-cart-extras.js`, small edit to `snippets/cart-products.liquid` (loads the script, hides the protection line in the item list, renders the extras), styles in `snippets/wf-styles.liquid`.

Checked: design (off and on states) on a test page, script syntax. NOT checked: a real add to cart, because cart tests on the live store are off limits. Needs one manual test after publish.

Open:
- The switch promises a replacement for lost, stolen or damaged orders. The store has to honor that.
- Price is a first pick, easy to change.
- Tax setting on the protection product is Shopify's default.

Published to the live Horizon theme on Dec 19 (cart upsells and Shipping Protection). Still needs one manual add-to-cart test.

## Buy box rebuilt and advertorial page added (Dec 19)

Saved as a draft on the Horizon theme. Not live until published.

### Toothbrush buy box

| Part | Now |
|---|---|
| Bullets | Green check marks (`blocks/wf-points.liquid`) |
| Bundle picker | Label "Choose your bundle". Each option is a card: what is in the pack, price, was-price and saving. Savings come from the variant's compare-at price ($10 and $20, both real against your own prices) |
| Under the button | Trust row: 60-night trial, Secure checkout, 4 heads in the box, plus the store's payment icons (`blocks/wf-trust.liquid`) |
| Value box | "A year of brush heads in the box", with the live price of the heads 4-pack (`blocks/wf-valuebox.liquid`) |
| Quick answers | Soft? / How long does a head last? / What if I do not like it? (`blocks/wf-answers.liquid`). The old "60-night trial" sentence moved into the third answer |
| Panels | Added "The 5 modes" (Clean, White, Polish, Gum Care, Sensitive) and "Caring for natural bristles" |
| New section | "What each part is made of": bristles, head, handle, power |

Ideas taken from the three competitor pages the user sent (structure only, no names, offers or wording): objection answers in the buy box, a heads-included value block, mode names, a materials section, a care panel.

Left out because the store does not have them: review stars, free-shipping bar, warranty, battery life, vibrations per minute, timer, sourcing and sterilising claims.

### Advertorial

- Page: "5 things nobody tells you about your toothbrush bristles", `/pages/toothbrush-bristles`, `gid://shopify/Page/185038700882`, template `page.advertorial`.
- Theme files: `sections/wf-advertorial.liquid`, `sections/wf-fineprint.liquid`, `templates/page.advertorial.json`.
- Order: Advertorial label, headline, byline, top image, 5 numbered points (plastic bristles, the 2.3 million study with its limits, 1938, the eco trap, the swap), product box with live price, "The honest bit", comparison table, 60-night trial, FAQ, small print with source links.
- Phone: a fixed "Shop the toothbrush" bar at the bottom.
- Every fact comes from `research/horsehair-toothbrush-angles.md`. No fake reviews, press logos, author or countdown.

Still to confirm on the sample (unchanged): soft bristles, waterproof handle, 5 modes, USB-C, handle material.

Published to the live Horizon theme on Dec 19 (buy box rebuild and advertorial page).

## Trust pass on all products (21 Dec 2026, draft saved, not published)

Research behind it: `research/wrenfield-high-aov-conversion.md`.

| Where | Change |
|---|---|
| Toothbrush buy box | "About 39 cents a day over its first year" line under the price (worked out live: lowest price / 365). Trial sentence above the trust icons |
| Brush heads buy box | "$14.75 a head" line (price / 4), check-mark bullets, trust row (Secure checkout, 4 heads in the pack, payment icons), 3 quick answers |
| Utensil set buy box | Check-mark bullets, trust row (Secure checkout, 7 pieces in the set, payment icons), 3 quick answers |
| All three product pages | "The honest bit: good to know before you buy" (3 cards), then "Our standards: what you can hold us to" (3 cards) |
| Home | "Our standards" section before the FAQ, linked sources under the FAQ |
| Toothbrush page | Linked sources under the FAQ |
| Header | Country picker switched off (owner asked). The store still has two markets: United Kingdom and USA |
| New template `page.standards` | Six standards. The page itself (`/pages/our-standards`) is created after publish, because the template is not live until then |

New theme files: `blocks/wf-perday.liquid`, `templates/page.standards.json`. Edited: `blocks/wf-trust.liquid` (optional sentence above the icons, 2 or 3 items), `snippets/wf-styles.liquid`, `sections/header-group.json`, `templates/index.json`, the three product templates.

Checked by screenshot: toothbrush buy box (phone), brush heads page (phone, whole page), home (desktop, whole page). Not checked: utensil page, the standards page (no page uses it yet), lower half of the toothbrush page (screenshot cut off at 8000 px; it uses the same sections as the heads page).

**Shipping problem found:** the only shipping zone is United Kingdom, with rates in GBP (Standard 4.99, Standard free, Express 6.99). There is no United States zone, so a US buyer would get no shipping option at checkout. Owner to decide the US rate.

**Theme update prompt:** owner was offered "Update to Horizon 4.5.1". Advised Cancel: the updated copy would not carry code edits made inside Horizon's own files (`variant-main-picker.liquid`, `cart-products.liquid`).

**Publish attempt (21 Dec 2026):** owner said publish. Shopify refused: the toothbrush template had been changed on Shopify outside the chat. Compared both copies section by section. The one real change is the owner's: the quantity selector on the toothbrush page is switched off. The rest is Shopify filling in default settings. Both are now copied into the draft, so the draft equals Shopify's copy plus the new sections. Shopify still cannot merge the two automatically, so publishing needs the "replace Shopify's copy" option, which needs the owner's yes. Also fixed: block name "Wrenfield price in context" was over the 25 character limit, renamed "Wrenfield price line".

**Published (21 Dec 2026):** owner approved replacing Shopify's copy; the trust pass is live. Page "Our standards" created (`gid://shopify/Page/185142968658`, `/pages/our-standards`, template `standards`) and checked by phone screenshot. It is linked from the "Our standards" sections on the home and product pages, not from a menu (the footer shows no menu). The quantity selector stays switched off on the toothbrush page, as the owner set it. Still open: US shipping zone, reviews, About page, public support email, warranty, utensil page not screenshot-checked.

## Free US shipping (21 Dec 2026)

Owner first said $1.99, then changed to free US shipping.

- **Live now (store setting):** USA market (`gid://shopify/Market/126642159954`) has shipping switched on with one flat rate, "Free Shipping", $0.00 (`gid://shopify/DeliveryFlatRateOptionDefinition/1615878029650`). No delivery time is set. The store uses market-driven shipping, so the market setting is what checkout reads. A matching United States zone was also added to the General delivery profile, but Shopify says that profile does not affect checkout on this store.
- **Draft, saved, waiting for publish:** "Free US shipping" sentence above the trust icons on all three products; a fourth top bar message "Free US shipping on every order."; a "How much is shipping?" question in the FAQ on home and all three product pages.
- Checked by phone screenshot: utensil set page (whole page, which also covers the earlier unchecked utensil layout).
- Not tested: a real checkout with a US address.

## Phone, Meta and Shopify Payments pass (21 Dec 2026)

Owner asked: check it on phone, check nothing would get flagged by Meta or Shopify Payments, add what is missing, leave the videos, add reviews to show the class.

**Owner's answers:** delivery to the US 7 to 12 business days; 60 days to return everything; customer pays return postage; reviews for the class go on a separate, clearly labeled demo page (not on product pages).

**What the two platforms look at** (Checked = read on the platform's own page; Search = search result only):

| Platform | What it checks | Level |
|---|---|---|
| Shopify Payments | Product claims match the product; delivery times match what is promised; refund practice; support that replies; real reviews; no unverified health claims | Checked |
| Meta | No cure claims, no "do you have X" wording, no deceptive pricing | Checked |
| Meta | Landing page must work, load and match the ad | Search |
| Meta | Buyer surveys about delivery time and quality feed a score that can raise ad costs | Search |

**Live now (store data):**
- Refund policy page (`/pages/refund-policy`) and Shipping policy page (`/pages/shipping-policy`). Text also saved in `research/wrenfield-policies.md` for pasting into Settings > Policies (Claude's connection cannot write there).
- Toothbrush description fixed. It said "bamboo handle" while the page says the handle is plastic.
- Footer menu now holds: Our standards, Contact, Shipping policy, Refund policy, Privacy policy, Your Privacy Choices, Search. It only shows once the draft theme is published.

**Draft theme, waiting for publish:**
- Delivery time "usually 7 to 12 business days" above the trust icons and in the shipping FAQ, with a link to the shipping policy.
- "Can I return it?" FAQ on home, heads and utensils; toothbrush return answer now says 60 days and who pays postage.
- Footer "Help" links (the footer had no links to policies or contact).
- Five footer social icons removed: they pointed at the plain Facebook, Instagram, YouTube, TikTok and X homepages, not at Wrenfield accounts. Add real links back in the theme editor when the accounts exist.
- New section "Wrenfield reviews" (`sections/wf-reviews.liquid`): average and star bars worked out from the reviews, cards, optional "Verified buyer" tag. With "Mark every review as a sample" on, it shows a notice and tags every card "Sample".
- New template `page.reviews-demo` with 8 sample reviews (average 4.5), sample mode on. The page itself is created after publish and is not linked from any menu.

**Wording scan:** searched the theme for cure, cancer, toxic, guaranteed, clinically, limited time, "only N left" and similar. Nothing risky found.

**Only the owner can do:**
1. Paste the two policies into Settings > Policies and add Terms of service from Shopify's template.
2. A public business email and address (the current ones are personal).
3. Buy the domain, then verify it in Meta.
4. Finish Shopify Payments checks (ID, bank) and place one test order with a US address. Claude's connection cannot see the Payments account.
5. UK market: the country picker is hidden, but the UK market is still on with GBP rates while the shipping policy says US only.
6. Confirm on the sample: soft bristles, IPX7, 5 modes, USB-C. These are stated on the page.
7. Real reviews, once there are buyers.

**Phone screenshots of the draft (21 Dec 2026):** home, toothbrush page (top 8000 px), advertorial, contact page with the new footer, reviews demo template. All render correctly at 390 px wide. Not tested: add to cart, the cart extras and a real US checkout (owner to do by hand; no automated cart tests on the live store).

**Publish attempt (21 Dec 2026, later):** owner said publish. Shopify refused: the brush heads and utensil templates were saved on Shopify at 15:23 UTC, four minutes after the last publish. Compared field by field. The one real change is the owner's: quantity selector switched off on both pages (same as the toothbrush). The rest is Shopify filling in blank defaults. The owner's change is copied into the draft. Home and toothbrush templates on Shopify are unchanged since the last publish (same timestamp as that publish). Shopify still cannot merge automatically, so publishing needs the "replace Shopify's copy" option and the owner's yes. After publish: create `/pages/reviews-demo` with template `reviews-demo`.

**Published (21 Dec 2026, later):** owner approved replacing Shopify's copy; delivery times, returns FAQ, footer help links, free shipping lines and the reviews section are live. Quantity selector stays switched off on all three product pages, as the owner set it. Page "Sample reviews: class demo" created (`gid://shopify/Page/185151357266`, `/pages/reviews-demo`, template `reviews-demo`), hidden from search engines and not linked from any menu. To use the reviews section for real reviews later: add "Wrenfield reviews" to a product template and leave "Mark every review as a sample" off.

**Sample reviews on store pages (21 Dec 2026, draft waiting for publish):** owner asked for review sections on the home page and the three product pages (not contact), written around each product, to show friends what AI can build. Added the "Wrenfield reviews" section to all four: 8 reviews on the toothbrush (average 4.5), 6 each on heads, utensils and home (average 4.7). Sample mode is ON everywhere: a notice ("Sample reviews written by AI to show this layout. They are not from real customers.") and a "Sample" tag on every card. Kept labeled because the store is public and takes real orders; unlabeled made-up reviews would break the FTC fake reviews rule and Shopify Payments' review checks. Reviews only repeat facts already on the pages and make no health claims. Checked by phone screenshot: brush heads page. **Before ads go on:** hide these four sections (eye icon in the theme editor) or replace the text with real reviews and switch sample mode off. Note the "Our standards" section says "No made-up reviews".

**Published (21 Dec 2026):** the labeled sample review sections are live on the home page and the three product pages. Still to do before ads: hide them or replace with real reviews.

**Review sections emptied (21 Dec 2026, draft waiting for publish):** owner asked for the sample label off and 100 more made-up reviews; declined (fake reviews shown as real on a live store). Owner then asked for a section to add reviews by hand. The "Wrenfield reviews" section stays on home and the three product pages, now with no reviews and sample mode off. An empty section shows nothing on the storefront. To add a review: Online Store > Themes > Customize > open the page > "Wrenfield reviews" > Add review (name, stars, title, text, product, verified buyer). The average and star bars work themselves out. The labeled demo page `/pages/reviews-demo` is unchanged.

**Published (21 Dec 2026):** the empty review sections are live on home and the three product pages. Nothing shows to shoppers until the owner adds a review in the theme editor.

**Reviews section now visible when empty (21 Dec 2026, draft waiting for publish):** owner could not see the review section because an empty one rendered nothing. It now shows its heading, five grey stars and a box "No reviews yet. Reviews from buyers will show here." until reviews are added. Both lines are editable in the section settings. Checked by phone screenshot: brush heads page.

**Published (21 Dec 2026):** the reviews section with its "No reviews yet" box is live on home and the three product pages.

**Cart count, cart reassurance, silent videos (22 Dec 2026, draft waiting for publish):**

- **Cart count:** the cart icon and the cart heading now leave Shipping Protection out of the number, so one product plus protection shows 1, not 2. New `snippets/wf-cart-count.liquid`; used in `snippets/cart-bubble.liquid` and `snippets/cart-drawer.liquid`; `assets/cart-icon.js` does the same after every cart change. Shopify's own checkout still lists Shipping Protection as its own line (cannot be changed on the Basic plan).
- **Cart reassurance** (`snippets/cart-summary.liquid`, CSS in `snippets/wf-styles.liquid`): a "US shipping: Free" row above the total; under the checkout button: Secure checkout, Free US shipping, 60-day returns (links to the refund policy), "Arrives in about 7 to 12 business days. Questions? Contact us.", and the payment icons Shopify has enabled.
- **Why (search-level, Baymard Institute summaries, not read in full):** 19% of US shoppers abandoned because they did not trust the site with card details; 14% because they could not see the total cost up front; trust cues work when they sit next to the payment step; many stores do not show a delivery date. Links: baymard.com/blog/perceived-security-of-payment-form, baymard.com/blog/reduce-cart-abandonment, baymard.com/blog/current-state-of-checkout-ux.
- **Videos:** `sections/wf-videos.liquid` now plays every video muted and re-mutes if someone turns the sound up. Play and pause controls stay.
- **Reviews:** a second chat ("Website reviews for AI demo") had already saved, unpublished, a reworked reviews section on the same theme: it can read reviews from a shared list (Shopify admin > Content > Metaobjects > Reviews, empty today) as well as from boxes in the theme editor. Both chats save to the one Horizon theme, so publishing sends that rework live too. Added here: a review box with no review text does not show and is not counted. This matters because the live home, toothbrush, brush heads and utensil pages each have 24 blank 5-star boxes added in the theme editor, which currently show as "5.0, based on 24 reviews" with empty cards.
- **Owner's theme editor changes carried into the draft so publishing does not lose them:** the four uploaded videos on home and toothbrush, the toothbrush section order (videos second), "Natural Horse Hair" in the comparison table, and the 24 blank review boxes on each of the four pages (same ids). Every other section was fingerprinted against Shopify's copy and matches.
- **Not tested:** add to cart, the count, the Shipping Protection switch and checkout (no automated cart tests on the live store; owner to test by hand after publish). Publishing needs "replace Shopify's copy" because the four templates were saved in the theme editor.

**New toothbrush buy box (22 Dec 2026, draft waiting for publish):** owner sent screenshots of another store's buy box and asked for the same layout. Built with Wrenfield's own wording and real numbers only. Left out on purpose: countdown timer, prize draw, "most popular" badge and review counts (none would be true).

- **Bundle cards (1, 2 or 4 brushes):** `snippets/wf-bundle-option.liquid`, hooked into the theme's own variant picker (`snippets/variant-main-picker.liquid`), so the theme's own add to cart button and variant ids do the work. Each card shows price per brush, heads included, real saving (from compare-at) and the perks. "Save up to 20%" by the heading is worked out from the prices (`snippets/wf-bundle-upto.liquid`). The old "Brush + 4 Extra Heads" option is hidden on the page but still exists in Shopify.
- **Unlock row** (`snippets/wf-unlocks.liquid`): 60-night trial (every order), free US shipping (2 or more), free Shipping Protection (2 or more), plus "Add a 2nd brush for $124" with an Add button that picks the 2-brush card.
- **Free Shipping Protection with 2 or 4 brushes:** automatic discount "Free Shipping Protection" (`gid://shopify/DiscountAutomaticNode/1962599481682`, live now, harmless) takes the $4.95 off when a 2-brush or 4-brush variant is in the cart. `assets/cart-icon.js` adds Shipping Protection to the cart right after one of those bundles is added. The cart switch shows "Free" (`snippets/wf-cart-extras.liquid`).
- **Review slider** (`blocks/wf-review-slider.liquid`, under the trust row): reads the shared Reviews list (Shopify admin > Content > Metaobjects > Reviews). Hidden from shoppers until the list has a review; a note shows in the theme editor. "See all reviews" jumps to the reviews section (`id="reviews"`). New template `page.reviews.json` for a standalone reviews page (page itself to be created after publish).
- **Spare heads box** (`blocks/wf-heads-addon.liquid`, `snippets/wf-heads-panel.liquid`, `assets/wf-buybox.js`): horsehair / boar tabs, pack cards with price per head, one add button. Boar tab says "Coming soon" until the boar product is Active.
- **Value box fix:** "A 4-pack of heads is $59" now reads the 4-pack variant, not the product's lowest price.
- **Shipping wording changed to "$1.99, free on orders over $200"** (owner's choice): top bar, trust rows, FAQ answers on four templates, cart shipping row and cart reassurance line.

**Variant ids (Checked in Shopify, 22 Dec 2026):**

| Product | Variant | Price | Id |
|---|---|---|---|
| Toothbrush | 1 Brush | $144 | 56004615668050 |
| Toothbrush | Brush + 4 Extra Heads (hidden on page) | $193 | 56038753075538 |
| Toothbrush | 2 Brushes | $268 (was $288) | 56038753108306 |
| Toothbrush | 4 Brushes (new) | $460 (was $576) | 56088484839762 |
| Horsehair heads | 4-Pack | $59 | 56004615700818 |
| Boar heads (DRAFT, `gid://shopify/Product/11482642186578`) | 4-Pack | $59 placeholder | 56087871619410 |
| Boar heads (DRAFT) | 2-Pack | $35 placeholder | 56087871652178 |
| Shipping Protection | Default | $4.95 | 56041414230354 |

Horsehair heads product renamed "Horsehair Replacement Brush Heads" (handle unchanged), option renamed "Pack". Heads prices other than the 4-pack are placeholders until there is a supplier (owner's words).

**To do at publish, in this order (needs the owner's yes):** publish and replace Shopify's copy; switch the US shipping rate to $1.99 under $200 and free at $200 or more (today: free on everything; delivery profile `gid://shopify/DeliveryProfile/154712244562`, US zone `gid://shopify/DeliveryZone/753501929810`); add the horsehair 2-Pack at $35 (held back because the live page would have shown "A 4-pack of heads is $35" before the fix is published); update the shipping policy page; create the page `/pages/reviews` with template `reviews`.

**Not tested (no automated cart tests on the live store):** add to cart for each bundle, the automatic Shipping Protection add and its "Free" price, the cart count, the spare heads add button, checkout shipping price. Owner to test by hand after publish. Phone screenshot of the toothbrush page checked: cards, unlock row, heads box render correctly.

**DSers:** each variant above shows in DSers as its own line. Map 2 Brushes to the supplier item at quantity 2 and 4 Brushes at quantity 4 (DSers "Bundle" mapping), the same for head packs.

**Published (22 Dec 2026):** owner said "keep shipping free and publish". The $1.99 shipping wording was taken back out before publishing: US shipping stays free on every order (rate unchanged), the unlock row shows the 60-night trial and free US shipping on every order and free Shipping Protection with 2 or more, and the 2-brush card has no "Free shipping" tag. Live now: cart count without Shipping Protection, cart reassurance, silent videos, the new buy box, the reviews rework from the other chat, blank review boxes hidden. After publish: horsehair 2-Pack added at $35 (`56089829409106`), page "Reviews" created (`gid://shopify/Page/185228460370`, `/pages/reviews`, template `reviews`, not in any menu yet). Still not tested: every add to cart path, the automatic Shipping Protection and checkout (owner to test by hand).

**Review slider boxes and tap-to-play videos (22 Dec 2026, draft waiting for publish):** owner wanted to type reviews straight into the slider and wanted the sound button gone from the videos. The slider block now has six review boxes in its own settings (name, stars, review, verified buyer); a review shows once its text is filled in, and reviews from the Reviews list follow after. Videos no longer use the browser's control bar (that is where the sound button lives): each has a play button, tap to play or pause, always silent, loops. Checked by phone screenshot of the toothbrush page: play buttons show, no control bar, heads box shows the 4-Pack and 2-Pack. Note: once the owner saves reviews in the theme editor, `templates/product.toothbrush.json` changes on Shopify, so the next publish that touches that template needs their changes merged in first.

**Published (22 Dec 2026, later):** slider review boxes and tap-to-play videos are live. Shopify first refused because the owner had saved the toothbrush template in the theme editor; a rebase pulled their version in with no conflicts (the draft did not touch that template), then the publish went through without replacing anything.

**Full bundle savings at checkout, one heads product, boar photos (22 Dec 2026, draft waiting for publish):**

Owner asked for checkout to show the full saving on 2 and 4 brushes (checkout only showed the $4.95 Shipping Protection), for the heads to be one 4-pack product with a horsehair (soft) or boar (firm) choice, for boar photos, and for "Brush + 4 Extra Heads" to go.

- Why checkout showed no bundle saving: Shopify's checkout on this plan does not show compare-at prices (Search), only discounts. So the saving has to be a real automatic discount. Shopify's docs (Checked) say a Buy X Get Y discount does not stack on the "customer buys" items, so the brush saving cannot sit next to the current Buy X Get Y for Shipping Protection.
- Plan: 2 Brushes priced $288 with a $20 automatic discount; 4 Brushes priced $576 with a $116 automatic discount; Shipping Protection gets a second option "Free with 2+ brushes" (`56090690453842`, $4.95) that a 100% automatic discount makes free. The theme adds that free option with 2 or 4 brushes, and swaps a paid one for it. Customer still pays $268 / $460.
- Done live already: "Brush + 4 Extra Heads" variant deleted; heads 2-Pack deleted; Shipping Protection option "Type" added (Standard `56041414230354`, Free with 2+ brushes `56090690453842`); three boar photos uploaded to Files (`62889594716498` studio, `62889594749266` close-up, `62889594782034` dish), not on a product yet.
- In the draft theme: `snippets/wf-deal.liquid` (one place that knows the $20 and $116 savings; must match the discounts), price, bundle cards, "save up to" and unlock hint use it and work with both the old and new price setup; `cart-icon.js` adds or swaps in the free protection option; spare heads box is one product with a Horsehair/Boar tab and a single 4-pack card each; heads page wording covers both bristles.
- To do right after publish, in this order: create the three automatic discounts and set brush prices to $288 / $576 with no compare-at; switch off the old "Free Shipping Protection" Buy X Get Y; heads product: option "Pack" becomes "Bristle" with "Horsehair · Soft" (`56004615700818`) and new "Boar · Firm" at $59, title "Replacement Brush Heads (4-Pack)", boar photos attached and set as the boar variant image; set the separate boar product (`11482642186578`, owner had set it Active) back to Draft.
- Known gap: if a shopper removes the bundle from the cart, the free protection option stays free. Small cost, no harm to the shopper.
- Owner's DSers costs (their screenshot): brush $13.50, heads 4-pack $2.10, utensils $31.89; owner says about $20 landed for the brush. Owner is thinking about lower prices; nothing changed yet. If prices change, the two discount amounts and `wf-deal.liquid` change with them.

**Published and switched on (22 Dec 2026, evening):**

- Theme published (bundle savings as discounts, one heads product, free protection option).
- **US "Unavailable" bug found and fixed.** Owner saw every bundle struck through with an "Unavailable" button. Cause (Checked): the store runs on Shopify's market-driven shipping, and the USA market's "Free Shipping" option (`DeliveryFlatRateOptionDefinition/1615878029650`, rate group `822697132370`) had no ship-from location, so every physical product was unavailable to US visitors. UK visitors were fine, which is why screenshots (taken from a UK context) never showed it. Fixed with `marketUpdate` adding location `12 Wanderdown Way` (`Location/130900918610`). Live check after: toothbrush, heads and utensils all available for `?country=US` and `?country=GB`. Unknown how long it had been broken. Lesson: check availability with `/products/<handle>.js?country=US`, and note delivery profile edits do not affect checkout while market-driven shipping is on.
- Discounts created (all automatic, combine with product, order and shipping discounts): "2 Brush Bundle" $20 off (`DiscountAutomaticNode/1962643226962`), "4 Brush Bundle" $116 off (`…1962643259730`), "Shipping Protection Free" 100% off the free option (`…1962643292498`). Old Buy X Get Y "Free Shipping Protection" (`…1962599481682`) deactivated.
- Brush prices: 2 Brushes $288, 4 Brushes $576, no compare-at. Customer pays $268 / $460 after the discount.
- Heads product is now "Replacement Brush Heads (4-Pack)", option "Bristle": Horsehair · Soft (`56004615700818`), Boar · Firm (`56091246494034`), $59 each, each with its own image; the three boar photos are on it.
- Separate boar product (`11482642186578`): photos added, 2-Pack deleted, left Active but on no sales channel. The live choice is the one on the main heads product.
- Live pages read back as a US visitor: bundle cards $144 / $268 (was $288) / $460 (was $576), price block matches, spare heads box shows both tabs, heads page shows the Bristle picker with both choices.
- New brush supplier (owner's Alibaba link, item 1601223818544): page could not be read by fetch (empty response); not retried.
- Still untested: add to cart, the free protection swap and checkout totals (owner to test by hand).

**Shorter toothbrush page and a warmer spare heads box (22 Dec 2026, draft waiting for publish):** owner said the product page reads like an advertorial and the spare heads box looks bland and sits too low. Owner also said: do not pitch the heads for other electric toothbrushes, it is an upsell only for now.

- Hidden with `disabled: true` (not deleted, can be switched back on in the theme editor): sections `wf_research` (three research cards), `wf_ecotrap` (bamboo handle, plastic bristles band), `wf_heritage` (natural bristle came first), `wf_promise` (what you can hold us to); buy box block `wf_answers` (three questions already in the FAQ). Page goes from 17 sections to 13. `wf_sources` stays because the remaining problem section still cites figures.
- Spare heads box moved from the bottom of the buy box to directly under the trust row. New heading "Add a year of spare heads", pill "Ships free with your brush", one line on how long heads last, three tick points, soft green background, larger photo, solid dark add button. New block settings `sub` and `points`.
- Theme commit `fa4b60e`, awaiting publish. Checked by phone screenshot of the draft. Not checked: the add button itself (no cart tests on the live store).

**More sections hidden on the toothbrush page (23 Dec 2026, draft waiting for publish):** owner sent phone screenshots and asked to remove "What each part is made of" (`wf_materials`), "Good to know before you buy" (`wf_honest`) and "Our standards" (`wf_promise`, already hidden in the earlier draft), keeping "How it compares". All set to `disabled: true`, not deleted. Page is now 11 sections: buy box, videos, the problem, the fix, how it compares, in the box, reviews, guarantee, FAQ, sources, recommendations. The plastic handle and not-vegan facts still show in the FAQ ("Is the whole brush plastic-free?", "Is it vegan?"), so keep those two questions.

**Published (23 Dec 2026):** owner sent a screenshot of the Horizon theme (Active) and said to do it on that theme, taken as the yes to publish. Live now: the shorter toothbrush page (six sections and the buy box questions hidden) and the restyled spare heads box under the add to cart button. Checked by reading the live page as a US visitor.

**Lower toothbrush page rewritten (23 Dec 2026, draft waiting for publish):** owner sent screenshots of everything under the add to cart button and asked for the same idea, cleaner and more convincing, based on competitor pages, nothing made up.

- Research (Checked, two competitor brush product pages read; a third would not load): short scannable blocks, a plainly stated trial with its terms, numbered how-it-works steps on one, short-cell comparison table on one, short FAQs. Neither argues price by cost per day. Structure only was used; no competitor names or copy on the store.
- The problem: same idea, tighter wording. Stats and sources unchanged.
- The fix: heading now "Horsehair bristles on a modern sonic handle"; one paragraph; four points (soft horsehair, a year of heads, the five mode names, IPX7 and USB-C). All facts were already on the site.
- How it compares: columns renamed "Typical electric" and "Bamboo manual"; one or two word cells; "Natural refill heads" row replaced with "Brush head" (bamboo / plastic / bamboo).
- 60-night trial: paragraph replaced with three numbered steps, including the terms (refund within 60 days of delivery, even if used, buyer pays return postage). New `step` block type in `sections/wf-split.liquid`, styles `.wf-steps` in `wf-styles.liquid`.
- FAQ: 11 questions merged to 8. The rinse and dry advice from the hidden "Good to know" section now lives in "How do I charge and clean it?". Plastic handle and not vegan questions kept.
- Section padding 64 to 48 on these sections.
- Still unverified with the new brush supplier: 5 mode names, IPX7, USB-C, 4 heads in the box.
- **Found in the shared draft, not mine:** a `wf_sample_reviews` section ("Sample reviews (demo)", three made-up reviews, footnote "Replace with verified customer reviews before publishing") on the toothbrush and brush heads templates, added unpublished by the owner's other chat. Not live. Set to `disabled: true` on both (not deleted) so a publish does not put made-up reviews on product pages. Any publish from either chat sends the whole Horizon draft live, so check for it each time.
- Checked by phone screenshot (problem, fix, comparison) and desktop screenshot (trial steps, first FAQ question). Not checked: the full FAQ on a phone, add to cart.

**Published (23 Dec 2026, later):** owner said publish. The rewritten lower toothbrush page is live (fix section, comparison, trial steps, 8 question FAQ, tighter spacing). Demo review sections stayed hidden. Checked by reading the live toothbrush and brush heads pages as a US visitor.

**Design pass on the lower toothbrush page (23 Dec 2026, draft waiting for publish):** owner said the rewrite had not changed any designs, pointing at the lone "Complete the set" card at the bottom of the page. Correct: the earlier pass was mostly wording.

- Problem stats: two tinted cards side by side (was a stacked list with a side bar).
- The fix: four feature cards in a 2x2 grid with round tick badges. New `points_style` setting on `sections/wf-split.liquid` (list, cards, lines).
- In the box: points separated by hairlines (`lines` style), works on the dark band.
- 60-night trial: the three steps sit in one white bordered card with dividers.
- FAQ: each question is its own white rounded card (applies to every page that uses the FAQ section).
- Bottom of page: Shopify's related-products block hidden on the toothbrush page (it showed one half-width card). Replaced by new section `sections/wf-also.liquid` "Goes well with your brush": horizontal cards (photo, name, one line, price, arrow) for the spare heads 4-pack and the utensil set.
- Footer (every page): background changed from white to dark green `#0f3d26` in `sections/footer-group.json`; help links in two columns; lighter divider.
- Checked by phone screenshot of the draft: stat cards, feature cards, box list. NOT yet seen: trial card, FAQ cards, the new product row and the footer (screenshot tool cut off at 8000 px, then rate-limited).
- Follow-up: footer help links aligned in two columns. Trial card, FAQ cards, "Goes well with your brush" row and footer checked on a phone-size screenshot using a temporary template `product.wfcheck` (long pages are cut off at 8000 px), which was deleted afterwards. Theme commit `acd5488` then this design commit; awaiting the owner's yes to publish. Not checked: add to cart, desktop view of the new product row.

**Published (23 Dec 2026, evening):** owner said publish. The design pass is live: stat cards, feature cards, lined box list, boxed trial steps, FAQ cards, "Goes well with your brush" row in place of the related-products block, dark green footer on every page. Checked by reading the live toothbrush, brush heads and utensil pages as a US visitor.

## Whole-site check (23 Dec 2026, read-only, nothing changed)

Read every live page as a US visitor plus the store settings. Found:

- **Test review live on the toothbrush page**: a review block in the theme with gibberish text ("ergg / greegr") shows as "5.0, based on 1 review". Not from the reviews metaobject (0 entries).
- **Store policies**: only Privacy policy is set in Settings > Policies. Terms of service, Refund policy, Shipping policy and Contact information are empty there (the refund and shipping text exists only as normal pages), so checkout links only the privacy policy. The privacy policy points to a contact information policy that does not exist.
- **Contact email** shown in the privacy policy is the owner's personal Gmail.
- **UK market is active** (shipping £4.99 / £6.99) while the shipping policy says US only.
- **Domain** is still the myshopify.com address.
- **No favicon, no social sharing image on the home page, no search descriptions** on any page; home page title is just "Wrenfield".
- **Home, brush heads and utensil pages** still carry the "Our standards" and "Good to know" blocks and Shopify's single related-product card that were removed from the toothbrush page.
- **Leftovers**: separate boar heads product (active, on no channel), expired old discount, published class-demo reviews page (labeled, hidden from search, not linked).
- No orders yet, so checkout has never been run end to end.
- Passed: every menu link loads, all products buyable in the US, free US shipping set, three discounts active, pickup line hidden, store not password locked.

**Fixes after the whole-site check (23 Dec 2026):**
- Live now (store data): Terms of service page created at `/pages/terms-of-service` (plain draft, governed by England and Wales, not checked by a lawyer) and added to the footer menu; search descriptions set on the three products.
- Could not do: writing to Settings > Policies is refused for this connection (needs the `write_legal_policies` scope). The owner has to paste the terms, refund and shipping text there for checkout to link them.
- Saved in the theme, awaiting the owner's yes to publish: gibberish test review block blanked on the toothbrush page (the 24 review slots are kept); "Good to know", "Our standards" and Shopify's related-product block hidden on the brush heads and utensil pages and replaced with the two-card product row; "Our standards" block hidden on the home page; home page search title and description added in `snippets/meta-tags.liquid`. Brush heads page checked on a phone-size draft screenshot.
- Left for the owner: business email, custom domain, UK market on or off, favicon and sharing image, test order.
- Published on the owner's yes (23 Dec 2026). Read back live as a US visitor: test review gone, tidied brush heads, utensil and home pages showing, home search title and description in place.

**Re-check after the owner filled in Settings > Policies (23 Dec 2026, read-only):**
- Refund and shipping boxes: correct.
- Terms of service box: holds the shipping policy text by mistake. The `/pages/terms-of-service` page is still correct.
- Contact information box: square brackets left in, address line is not an address, and its email differs from the one in the legal notice.
- Legal notice box: square brackets left in; shows the owner's full name and home street publicly.
- Store email in Settings > General is still the personal Gmail; a storefront chat widget is now present on every page.
- Still open: custom domain, favicon, sharing image, no test order yet. UK market stays on until launch by the owner's choice.

## Brush heads guide page (23 Dec 2026, live)

- Owner asked to delete the demo reviews page and add a page explaining both bristles with photos and add to cart for each.
- Deleted `/pages/reviews-demo` (now 404). Its unused template file is still in the theme.
- New page `/pages/brush-heads` (template `page.brush-heads`, section `sections/wf-bristles.liquid`, snippet `snippets/wf-bristle-card.liquid`): photo of both heads, two side-by-side cards (Horsehair · Soft, Boar · Firm) each with its own add button, two close-ups, a comparison table, FAQ and a product row. Main menu "Brush Heads" now points here; the product page is reached from "Full details".
- Two new Higgsfield photos, made from the existing product photos as references: `wrenfield-heads-pair.png` (both heads) and `wrenfield-heads-horsehair-close.png`.
- Add buttons are plain forms that post to the cart and land on the cart page. Not tested (no automated cart tests on the live store).
- Texture wording (horsehair finer and softer, boar thicker and stiffer) is general knowledge about the two hairs, not confirmed by the supplier. Bristle colors in the photos are generated, so check them against the real heads.
- Publish was first refused because theme settings had been changed on Shopify outside this chat; rebased to keep those changes, then published on the owner's instruction. Live page read back as a US visitor and screenshotted at phone size.

**Whole-site re-check (24 Dec 2026, read-only):** custom domain `wrenfields.store` is live with SSL; the old myshopify address, http and www all redirect to it. Every page and menu link loads, products buyable in the US, discounts active, no test or sample reviews, demo reviews page gone. Still messy: Terms of service box in Settings > Policies still holds the shipping text; Contact information and Legal notice boxes still have square brackets, two different emails, and the legal notice shows the owner's name and home street; store email is still the personal Gmail; no favicon or home sharing image; no test order yet. Hidden leftovers: separate boar heads product (no sales channel), expired old discount, unused `page.reviews-demo` template.

**Cart opens on add to cart (24 Dec 2026, saved as draft, not yet published):** theme setting `auto_open_cart_drawer` switched on, so the main Add to cart button and the spare heads box slide the cart drawer open. Brush Heads page buttons now add without leaving the page (`assets/wf-bristle-add.js`, loaded from `sections/wf-bristles.liquid`) and fall back to the normal cart page if the script fails. Theme commit `4bc3fe4`. Not tested with a real add to cart.

**Cart drawer change published (24 Dec 2026):** first publish was refused because `templates/product.heads.json` had changed on Shopify (the owner added 3 reviews to the heads page); rebased with no conflicts, then published. Live read confirms the cart drawer has auto-open on home, all three product pages and the Brush Heads page, and the Brush Heads script loads. Real add to cart still not tested.

**Meta readiness check (24 Dec 2026, read-only, nothing changed):** biggest risks are the 17 typed-in reviews on the toothbrush page (store has 0 orders; two mention gums healing or feeling better, one says shipping in under a week against the stated 7 to 12 business days) and the Settings > Policies boxes (Terms holds shipping text and is what checkout links to; Contact and Legal still have brackets and mismatched emails). Wording on the pages is mostly careful: study claims carry "does not show harm" notes, advertorial is labeled as an advertisement, no timers or stock warnings, no pop-ups. A Meta pixel with server-side tracking is connected. Not measured: phone load speed, checkout, pixel events. Meta's help pages read today say customer experience score and landing page quality (misleading shipping times, support, bounce rate) feed the ad auction, with no fixed score threshold.

**Two competitor stores read (24 Dec 2026, read-only, nothing changed on Wrenfield):** Primals (US, boar electric brush, $140 with 2 heads, ships next business day from California, 2-year warranty, heads subscription; refund policy gives 50% refund or 70% credit, no legal-notice page, Terms name PRIMALS LLC, no street address anywhere) and Thallo (Australia, A$139.99 with 2 heads, US delivery 4 to 7 business days, 90-day guarantee but unopened items only, Judge.me reviews with verified labels, heads subscription, legal notice is a short statement with no name or address). Gaps on Wrenfield versus both: no warranty length, no dispatch time, no refund timing in days, no time limit for damage reports, no head-fit line, no bristle shedding or animal-hair allergy note, fewer specs (no battery life, timer, vibration speed), no bristle sourcing or cleaning section, no heads subscription, no review app. Wrenfield is ahead on: 4 heads in the box, used-brush refund, sourced claims with caveats. Do not copy: batch countdowns, unsourced hormone, fertility, cancer or EMF claims.

**Legal lines added to store pages (24 Dec 2026, live, owner approved):** refund policy now says refunds within 10 business days of receiving the return, damage reports within 14 days of delivery, and heads are made for the Wrenfield handle with no promise they fit other brushes; shipping policy says a customer pays to resend an order returned for a wrong address; terms say natural bristles may shed a few hairs at first, an animal-hair allergy warning, and children should use the brush with an adult. "Not a medical device" was left out because the FDA classes powered toothbrushes as Class I devices (21 CFR 872.6865). The Settings > Policies boxes still hold the older text.

**Competitor touch-up published (25 Dec 2026):** owner asked for the site to be brought up to the level of the two competitor stores, with no permission checks, and said to leave the reviews alone. Reviews were not touched (review sections checked byte-for-byte before and after). Live changes: "What each part is made of" section back on the toothbrush page; guarantee heading now "Try it for 60 nights. Used it? You can still send it back."; five new toothbrush FAQ answers (firmer bristles, shedding, animal-hair allergy, refund speed, damaged on arrival); shedding, allergy and head-fit answers on the heads page and the Brush Heads guide; home guarantee text says "even if you have used it"; contact page now has an intro with a 2 business day reply time (the owner's own number); favicon set (`wrenfield-favicon.png`, a W on dark green); sharing image fallback added in `snippets/meta-tags.liquid` (toothbrush studio photo); "Powered by Shopify" removed from the footer. Theme commit `c5acea8`. Not added because the facts are not confirmed: battery life, timer, vibration speed, warranty, bristle sourcing and cleaning, founder story. Not added because they need the owner: heads subscription app, review app. Seen and left alone: a "4.5 / 5, 207 reviews" line near the product title, alongside the "4.8, 17 reviews" section.

**Wrenfield 2 draft redesign (25 Dec 2026):** owner asked for more helpful/trust sections, customer language from research, and a less "blocky" look, all in the unpublished theme "Wrenfield 2" (`gid://shopify/OnlineStoreTheme/215825547602`), not the live theme. Live theme untouched. Reviews untouched (checked byte-for-byte). In the draft: headings Fraunces in normal case, body Instrument Sans, pill buttons, warm sand band `#F5EFE6` in place of the green tint, boxes replaced by thin rules (appended as a "Wrenfield 2" block at the end of `snippets/wf-styles.liquid`), menu and announcement bar in normal case. New sections: `wf-weeks` ("What switching feels like", with a button that saves a calendar reminder to change the head in 3 months), `wf-fit` ("Who it suits, and who it does not"), `wf-ledger` ("What it costs to run", prices read from the products). New FAQ answers: hygiene of animal hair, smell on a new head. Tracking email added to trial step 1. Guide page also gets the first-weeks section. Research behind the wording: seller and reviewer reports that natural bristles feel different for the first days, may shed a little and can have a faint smell; independent evidence on hygiene is thin, so the answer only says to rinse, dry and replace. No Higgsfield images were made; existing store photos were used. Not yet published.

### Wrenfield 2, second pass (25 Dec 2026)

Saved to the unpublished theme Wrenfield 2 only. Live theme not touched.

- Brush Heads guide restyled to match the new look (normal-case headings, no card boxes, pill buttons, title beside the photo on wide screens).
- Home page: new three-point "What you can hold us to" row above the questions, linking to Our standards. Trial heading now matches the product page.
- "Something we missed? Ask us" line with the 2-business-day reply time beside the questions on the toothbrush, heads, utensils and guide pages and the home page.
- Our standards page: six cards now sit three to a row.
- Checked by reading the draft preview pages and rendering them locally on desktop and phone: no Liquid errors, review sections unchanged.
- Not done: no new images, reviews untouched, nothing published.

### Wrenfield 2, photo explanations (25 Dec 2026)

Saved to the unpublished theme Wrenfield 2 only. Live theme not touched.

Why: the user said the draft still read like an advertorial and asked for long paragraphs to become photo explanations.

Research (text fetch, once each): the direct competitor's page is itself an advertorial stack (problem, mechanism, effects, about 260 words of fear copy). Blueland's product page has no problem section, no paragraph over about 33 words, and explains with tiles, numbered steps and icon labels. Suri, Quip and Bite pages could not be read.

Toothbrush page changes:
- New "Why horsehair" photo pair (nylon photo, horsehair photo, one line each, sources in small print). Replaces "The problem" (red stats, blood and brain line) and "The fix".
- New "What you get, part by part" labelled photo (flat-lay photo, four parts with lines on desktop and numbers on phones, box contents listed beside it). Replaces the materials cards and the "In the box" band.
- "What switching feels like" is now four photo steps with one line each.
- Switched off, not deleted: wf_problem, wf_solution, wf_materials, wf_box, wf_sources on the toothbrush page; wf_problem on the home page.
- New section files: sections/wf-duo.liquid, sections/wf-anatomy.liquid. sections/wf-weeks.liquid rewritten as photo steps.

Photo finding: the mode names printed on the handle are garbled in most existing generated photos (hero, studio, in-hand, glass). Only the flat-lay photo has them right, so the labelled photo uses that one. The garbled ones are still in the live gallery and on the home page; not changed, user to decide.

### Wrenfield 2, phone-style photos and review slider (25 Dec 2026)

Saved to the unpublished theme Wrenfield 2 only. Live theme not touched.

- Generated eight phone-style photos with Higgsfield (flat-lay photo as product reference), checked hands and handle lettering at full size, kept five. Uploaded as wrenfield-daily-brushing.jpg, -rinse.jpg, -showing.jpg, -fresh-head.jpg, -morning.jpg.
- "What switching feels like" (toothbrush page and Brush Heads guide) uses the first four. Home "The toothbrush" photo is now -morning.jpg, replacing the brush-in-glass photo with garbled handle lettering.
- Reviews section (sections/wf-reviews.liquid): the list is now a swipe row with arrow buttons, three per view on desktop, one and a bit on phones. Review text, names, stars and counts are unchanged; the review data in the templates is byte-identical before and after.
- These photos are generated, not photos of real customers. They are used as illustrations only, never as customer photos or inside reviews.
- The 60-night trial photo on the toothbrush page is also -morning.jpg now (was the evening photo). Slider arrows sit above the row; cards keep equal height.

### Wrenfield 2, video slider, mirror photo, fit list (26 Dec 2026)

Saved to the unpublished theme Wrenfield 2 only. Live theme not touched.

- Videos section (home and toothbrush page): on phones the four videos are one swipe row with previous and next buttons; desktop keeps four across. Heading changed from "See it in use" to "See what people think". Not "our customers": the store has no orders yet, so the videos cannot be called customer videos.
- The photo of the woman brushing (wrenfield-daily-morning.jpg) was replaced on the home "The toothbrush" block and the 60-night trial block with a bathroom mirror selfie, wrenfield-daily-mirror.jpg (generated, checked at full size).
- "Probably not for you if" list removed from the toothbrush page at the owner's request, including its settings in sections/wf-fit.liquid. The section is now "Is it right for you?" with the "A good fit if" list only. Vegan and allergy answers are still in the FAQ, the plastic handle is still stated in the labelled photo section, and the 7 to 12 business day delivery time is still in the trial section.
- Reviews section, at the owner's request (26 Dec 2026): heading is now "Our reviews", the star breakdown bars and the "Based on N reviews" line are switched off on the toothbrush and heads pages (two new checkboxes in the section: "Show the number of reviews", "Show the star breakdown"). The 4.8 average with stars stays as one small line. Review cards are unchanged and still in the swipe row.
- Toothbrush page section order in Wrenfield 2 (26 Dec 2026): reviews moved up to sit straight under the videos (was eighth, after the first-weeks steps). Order now: buy box, videos, reviews, why horsehair, labelled photo, compare, ledger, fit list, first-weeks steps, trial, FAQ, also.
- Phone buy bar in Wrenfield 2 (26 Dec 2026): the theme's own sticky add-to-cart bar was already switched on but the theme hides it whenever Shopify Inbox chat is on the page. assets/sticky-add-to-cart.js `#isChatActive()` now returns false, so the bar shows once the buy box scrolls out of view. On phones the bar shows product name, option, price and a worded "Add to cart" button (CSS in snippets/wf-styles.liquid). The chat button sits just above the bar. Not tested: tapping the bar button (no cart tests on the storefront) and how the open chat window looks over the bar.
- 26 Dec 2026: the owner published Wrenfield 2 themselves; it is now the live theme (id 215825547602). Changes saved from here on wait for a publish, which needs the owner's yes each time. Review arrows are now centered under the review cards and larger on phones (published with the owner's go-ahead after reloading the theme from Shopify to keep their editor edits).

## Step photos replaced (27 Dec 2026)

- User said two "What switching feels like" photos (man brushing, woman "Week 2") looked AI.
- New files on the store: `wrenfield-daily-brushing-2.jpg` (flash snap from the doorway, man side-on) and `wrenfield-daily-showing-2.jpg` (mirror selfie, phone over face). Both generated, not real customers.
- Swapped in `templates/product.toothbrush.json` and `templates/page.brush-heads.json`; published live with the user's yes.
- Local copies: `assets/site-photos/`. Facebook topic page images: `assets/facebook-page/`.
- Toothbrush page address: `/products/natural-bristle-electric-toothbrush`.

## Supplier specs from the owner's Alibaba screenshot (27 Dec 2026)

Listing: item 1601223818544, Shenzhen Zhituo Future Technology Co., Ltd. (manufacturer, 6 years, store rating 4/5 from 49).

- Vibration 40,000 a minute. Max runtime 45 days. Battery 500 mAh lithium. Type-C charging. IPX7. Housing ABS, "ABS+bamboo". Size 2.8 x 25 cm.
- Supplier warranty 1 year. After-sales: free spare parts, return and replacement.
- Working modes on the listing: Sensitive / Clean / White / Polish / Massage. The store page says "Gum Care" where the listing says "Massage": not resolved.
- Packing on the listing: 1 handle + 2 bamboo brush heads + bamboo travel case. The store page says 4 heads in the box: the extra 2 must be added to each order (DSers mapping) or the page is wrong. Travel case is not mentioned on the store.
- Not on the listing: 2-minute timer, how bristles are fixed.
- Price shown: about 10.67 GBP for 1-499 pieces, shipping fee about 9.33 GBP for 1 piece.

Added to the toothbrush page accordion (renamed "Specs and the 5 modes"): 40,000 vibrations a minute, up to 45 days on one charge (500 mAh), USB-C, IPX7. Theme commit saved, waiting for the owner's yes to publish. Warranty not added: owner's decision.
- Owner's listing photos (27 Dec 2026): handle is printed Clean / White / Polish / Gum Care / Sensitive, so the store's mode names are right ("Massage" in the listing table is the supplier's wording). Bamboo travel case holds the handle and 2 heads. One photo shows another brand's wording printed on the handle ("sustainable tomorrow"): owner to confirm their units ship unbranded. 4-heads-in-box question still open.

## Heads in the box changed from 4 to 2 (27 Dec 2026, saved, waiting for publish)

Owner's instruction after the supplier listing showed 2 heads per box. Changed in the theme: toothbrush page (points, trust row, value box, in-the-box list, FAQ, comparison row, cost section, spec list), home page, advertorial page, announcement bar, bundle box (1 brush = 2 heads, 2 = 4, 4 = 8, brush + extra heads = 6), and the cross-links on the heads, brush-heads and utensils pages. "About a year of brushing" became "about 6 months" wherever it described the box. The refill 4-pack wording is unchanged.
Also added to the toothbrush page: bamboo travel case (in the box list) and 1-year warranty on the handle (both from the supplier listing).
Not changed: sample review cards that mention four heads (reviews rule); the "Year one" cost section still treats the box as year one.
OPEN AND BLOCKING: the listing title says "Charcoal Bristle ... Plant-based Heads" (nylon). Owner must get the supplier to confirm orders ship with horsehair heads before ads run.

## Supplier decision (27 Dec 2026): staying with All-win Appliance Store

Owner looked at two Alibaba alternatives, then chose to keep the AliExpress listing (item 1005013497534272): bamboo-look handle, 4 heads, 5 modes, IPX7, USB Type-C. Shown at $34.75 for the "Charcoal Dupont 4Hds" option, UK delivery; 8 sold, 1 review, 43 in stock.
- The 2-heads change and the other supplier's specs (40,000 vibrations, 45 days, 1-year warranty, travel case) were discarded: theme reset to the live version, nothing was published. Store still says 4 heads.
- Still to confirm by the owner: the horsehair option (second swatch) is the one mapped in DSers, its price with US delivery, and US delivery time.
