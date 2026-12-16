# GetHookd capture 3 (16 Dec 2026): ranked products

Money: US dollars first, pounds in brackets at $1 = £0.76.

## What was in the capture

- 94 pages, 1,675 ad cards, 496 different store links.
- Filters used: Winning / Optimized / Growing, still running, English, 4 ads per brand. No country, run-time or store-type filter.
- Store price lists read: 345 new stores (plus 4 seen before). 145 stores could not be read (not Shopify, or blocked).
- Most cards were clothing, jewellery, supplements, big brands or non-US stores. About 40 cards were worth a closer look; 14 products were costed.

## How to read the tables

- **Sells for**: read from the store's own price list (verified). Stores that price in pounds or Australian dollars are converted and marked "about".
- **Supplier cost**: read from Made-in-China listings on 16 Dec 2026. "Same look" means the listing photo matches the store product. "Similar" means same type of product, different shape.
- **Left per sale**: sells for, minus supplier cost, minus estimated shipping, minus card fee (2.9% + $0.30). Shipping is my estimate from weight.
- Target: left per sale $53 (£40) or more, mark-up 3 times or more, under 2 kg.

## Passes

| # | Product | Store | Sells for | Supplier cost | Left per sale | Ad running |
|---|---|---|---|---|---|---|
| 1 | Ultrasonic + UV cleaner for retainers, aligners, dentures | sonicdental.co | about $92 (£69.95) | $10.48–$20.88 (£8–£16), same look | $58–$69 (£44–£52) | 904 days |
| 2 | Plug-in scent diffuser with scent oils | scentifyhome.com | $99 (£75) | $10.88–$22 (£8–£17), similar | $64–$75 (£49–£57) | 314 days |
| 3 | Pocket nebuliser sold to singers | myvocalmist.com | $138 (£105) | $8–$15 (£6–£11), similar | $112–$119 (£85–£90) | 115 days |

Notes:

1. **Ultrasonic cleaner.** Store prices are in pounds (UK brand), so the dollar figure is a conversion. Supplier minimum order 100–200 pieces. Upsells on the same store: cleaning tablets £19–£69, 3-year warranty £15.95, travel cleaner £59.95, water flosser £49.95, bundles £114.95–£194.95. Shipping estimated at $10 (weight not listed).
2. **Scent diffuser.** The ad in the capture was for the larger $249 model, which weighs 3.6 kg and fails the weight rule. The $99 plug-in (680 g) is the one that fits. Scent oils sell at $30–$99 and are bought again. Not checked: whether scent oil can go by air freight without restrictions.
3. **Nebuliser.** Warning flag B. A nebuliser is a medical device in the US. I have not checked the exact FDA rules today, so treat this as blocked until that is confirmed. Upsells on the store: electrolyte powder, flask, gift bundle $158.

## Borderline (close to $53 left)

| # | Product | Store | Sells for | Supplier cost | Left per sale | Ad running |
|---|---|---|---|---|---|---|
| 4 | Heated neck stretcher pillow | artuvate.co | $89 (£68) | $19.99–$22.80 (£15–£17), same look | $49–$56 (£37–£43) | 611 days |
| 5 | Grounding bed sheet | groundingwell.com | $99.90 (£76) and up | $18.45–$34.58 (£14–£26), similar | $48–$68 (£36–£52) | 99 days |
| 6 | Baby white-noise night light | nodiee.com | about $80 (A$122.95) | $8.50–$10.99 (£6–£8), similar | about $56–$59 (£43–£45) | 1,073 days |
| 7 | Day clock with reminders (for memory loss) | simplybig.com.au | about $97 (A$149) | $28.50–$35 (£22–£27), same look | about $45–$55 (£34–£42) | 357 days |
| 8 | Heated lumbar back pillow | artuvate.co | $89 (£68) | $19.80–$25.80 (£15–£20), similar | $46–$56 (£35–£43) | not read |
| 9 | Translator earbuds | aviorra.com | $69.95 (£53) | $6.49–$13.50 (£5–£10), same look | $47–$54 (£36–£41) | 686 days |

Notes:

- 4 and 8: flag B (pain relief claims). The $19.99 neck pillow price needs 1,000 pieces; small orders are $22.80. The store sells bundles at $139–$229 and digital guides at $15–$29, which cost nothing to deliver.
- 5: flag B (health claims) and flag C (bed sizes). Larger sizes sell up to $199.90.
- 6 and 7: Australian stores. Dollar prices assume about 0.65 US dollars per Australian dollar, which I did not check today.
- 9: needs a phone app to work, which the supplier controls.

## Fails

| Product | Store | Sells for | Supplier cost | Left per sale | Why |
|---|---|---|---|---|---|
| Foldable rechargeable fan with lamp base | ventyfan.com | $79.99–$89.99 | $21.99, same look | $41–$51 | Under $53; 1.2 kg |
| CarPlay streaming adapter (top model) | theautolinkr.com | $219.99 | $97–$124, similar | $82–$109 | Mark-up only 1.8–2.3 times |
| CarPlay streaming adapter (mid model) | theautolinkr.com | $89.99 | $46–$49 | $27–$30 | Under $53 |
| Anti-snoring wedge pillow | hiquo.co | $85.99 | $13.60–$13.90 | $51 or less | Bulky foam, shipping likely above estimate |
| Wooden couch arm tray | shopmoderny.com | $69.99 | not costed | about $50 | Under $53 |

## Seen but not costed

- Under-eye micro-infusion kit, shopbotaniqueparis.com, $137–$160, ad 818 days. Skin needles plus serum: flag B.
- Garment duffel travel bag, jennibag.com, $128–$198, ad 575 days. Same type as the garment duffel already ranked from capture 2 (luhxe.com, $129, supplier $14).
- Squat machine, portable gym bar, foam floor rug, fire pit: over 2 kg.
- Lifting grips (liftonyx.com) and watches (kntc.com.au): prices are in Malaysian ringgit and Australian dollars, not US dollars.

## Files

- `cards.tsv`: all 1,675 cards (row, column, store link, days running, headline as read by machine; headlines are unreliable).
- `store-matches.tsv`: each card matched to a store product and price where the store could be read.
- `supplier-listings.json`: the Made-in-China listings read (title, price, minimum order, link).
- `shortlist-cards-1.jpg`, `shortlist-cards-2.jpg`, `store-photos.jpg`: the pictures checked.
