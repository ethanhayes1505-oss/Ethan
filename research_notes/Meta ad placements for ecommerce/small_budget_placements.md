# Placement choices for a small-budget Meta Sales campaign ($40–$50/day, one ad set, six static image ads, Purchase optimisation, US 25+, ~$144 product, new account)

Research date: 28 December 2026. Dollars only. Every finding carries one of these labels:
**[META]** Meta's own statement · **[DATA]** verified dataset or controlled test · **[OWN-DATA]** practitioner's own account data · **[OPINION]** practitioner opinion · **[VENDOR]** vendor/agency blog opinion (treated as practitioner opinion of lower authority; often selling a tool) · **[FORUM]** forum opinion.

Access notes (read first):
- jonloomer.com article pages returned HTTP 403 to the fetch tool, and one pubcast page returned 429. Jon Loomer findings marked "(search snippet)" come from search-result summaries of his pages, not from a full read; wording may be approximate. One Loomer pubcast page (15 Oct 2025) was read in full.
- Meta Business Help Center pages returned only a title (body is rendered behind script/login). Meta's help-page wording is therefore reported second-hand through sources that quote it; these are flagged. Meta's developer blog (8 Oct 2025) was read directly.
- No usable material was found from Ben Heath, Charley Tichenor, Andrew Foxwell / Foxwell Digital, Barry Hott, Curtis Howland, Depesh Mandalia, Nick Shackelford, Savannah Sanchez or Motion on this specific question. Searches surfaced nothing citable from them; nothing is attributed to them below. Reddit and X were not opened.

---

## 1. With few conversions per week, does restricting placements help or hurt the learning phase?

### Takeaway
Nothing found says restricting placements helps a low-volume ad set learn; Meta's stated position and most practitioner commentary say that narrowing delivery removes options from an ad set that is already short of conversion data. At $40–$50/day on a $144 product the ad set will be "Learning limited" regardless of placement choice, and the best-sourced practitioner view (Loomer) is that this label is not a reason to restructure.

### Cited Findings
- **[META, second-hand]** Meta's "learning limited" page says the status appears when an ad set is unlikely to reach about 50 optimisation events within a week of its last significant edit, and says it is not a penalty. Reported by a third-party summary, not read directly. — [Hightouch, undated](https://hightouch.com/blog/the-learning-phase); [Madgicx glossary](https://madgicx.com/glossary/learning-phase)
- **[OPINION]** Jon Loomer, 15 Oct 2025 (read in full): the 50-events-in-7-days rule was "originally… a hard rule"; now "the learning phase is more of a guide than a hard and fast rule." "There may be times when it's simply not reasonable to get 50 or 25 or whatever number of conversions in a week to satisfy the algorithm," and "the inability to exit learning isn't a death sentence for your ad set either." "Don't constantly tinker, but don't avoid important changes either." — [Jon Loomer pubcast, 15 Oct 2025](https://pubcast.jonloomer.com/the-learning-phase-is-just-a-label/)
- **[OPINION, search snippet, unconfirmed]** Loomer also reported seeing learning progress tracked to 10 conversions over up to three days in some accounts, while noting Meta's documentation still says 50 conversions and seven days. Treat as unconfirmed. — [Jon Loomer, "Is the Learning Phase Changing?"](https://www.jonloomer.com/qvt/is-the-learning-phase-changing/)
- **[META, second-hand]** Meta's help page states that in budget-controlled experiments on 147,000 campaigns run 30 Aug–7 Sep 2025, ad sets using Advantage+ placements "delivered an 11.7% lower cost per action on average." A newer Meta page ("What's new in placement settings") says "an 10% lower cost per result on average" with no experiment details. Self-reported by Meta; no breakdown by budget size, objective or account age. — [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/); [Relevant Audience, 13 Oct 2026, updated 24 Dec 2026](https://www.relevantaudience.com/meta/meta-placement-controls-alternatives-documented/); [ppc.land, Aug 2026](https://ppc.land/some-meta-advertisers-lose-placement-controls-with-bid-cuts-capped-at-90/)
- **[VENDOR]** "Adding or removing placements at the ad set level counts as a significant edit and can reset the learning phase." — [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)
- **[VENDOR]** Small budgets should keep placements in one ad set, because splitting into manual-placement ad sets means each needs its own learning volume; another vendor blog says campaigns exit learning sooner with Advantage+ placements, especially at lower budgets. Opinion with no data shown. — [AdNabu, 2026](https://blog.adnabu.com/facebook/meta-advantage-plus-placements/); [Hightouch](https://hightouch.com/blog/the-learning-phase)
- **[VENDOR]** Rule of thumb in circulation: daily budget needed to exit learning = (average CPA × 50) ÷ 7. — [Hightouch](https://hightouch.com/blog/the-learning-phase)
- **[OPINION]** Common Thread Collective, 24 Aug 2026: "Brands with rich Conversions API pipelines and large transaction volumes will likely see Meta's system adapt well"; brands with thinner data may see more variance. Recommends consolidating small-budget campaigns into fewer, larger ones. No data given. — [Common Thread Collective, 24 Aug 2026](https://commonthreadco.com/blogs/coachs-corner/meta-is-removing-ad-placement-controls-what-ecommerce-brands-must-do-before-q4)

### Inferences
- Applying the (CPA × 50) ÷ 7 rule of thumb: if cost per purchase on a $144 product were $70, exiting learning would need about $500/day. At $45/day (~$315/week) the ad set would get roughly 2–6 purchases a week at a $50–$150 cost per purchase. It cannot exit learning under any placement setting, so "restrict placements to help learning" has no mechanism to work.
- Since a placement change is reported to count as a significant edit, the placement decision should be made once at launch, not adjusted mid-flight.
- The CTC remark cuts the other way for this account: a new account with thin data is the case where Meta's automation is least proven. That is a reason for caution about cheap placements (see question 2), not evidence that restricting helps learning.

### Gaps
- No controlled test found comparing all placements against restricted placements specifically for low-budget, low-conversion, new-pixel ad sets. Meta's 11.7% figure is an all-advertiser average.
- Meta's own learning-phase page text could not be read directly.

---

## 2. Does Purchase optimisation already steer budget away from non-converting placements, even with little data? Evidence of over-spend on cheap placements on a new pixel?

### Takeaway
The best practitioner evidence (Loomer's own tests) is that Audience Network takes almost no spend under conversion optimisation and takes most of the spend only under link-click or landing-page-view optimisation, so the well-known Audience Network problem is mainly an optimisation-goal problem. No controlled evidence was found either way for a brand-new pixel with zero purchases; that specific risk is asserted by agencies but not demonstrated.

### Cited Findings
- **[OWN-DATA, search snippet]** Jon Loomer: when optimising for conversions, "almost none of my budget is spent within Audience Network"; when optimising for link clicks or landing page views, the majority may be spent there. — [Jon Loomer pubcast, "Should you use Advantage+ Placements…"](https://pubcast.jonloomer.com/videos/should-you-use-advantage-placements/)
- **[OWN-DATA, search snippet]** Loomer test: nearly all budget went to Audience Network when optimising for Link Clicks or Landing Page Views, but none when he optimised for a custom "Quality Visitor" event. — [Jon Loomer, "Should Meta Advertisers Ever Use the Audience Network Placement?"](https://www.jonloomer.com/should-meta-advertisers-ever-use-the-audience-network-placement/)
- **[OPINION, search snippet]** Loomer: for conversion campaigns leave Advantage+ placements on with Audience Network enabled, because if conversions don't come from Audience Network the algorithm will adjust. He also calls Audience Network the most notorious placement for low-quality actions (accidental clicks, bots before detection, click fraud) and says refunds from Meta are almost always for detected Audience Network click fraud. — [Jon Loomer, Audience Network post](https://www.jonloomer.com/should-meta-advertisers-ever-use-the-audience-network-placement/); [Jon Loomer, "Always Remove These Placements (or Not?)"](https://www.jonloomer.com/qvt/always-remove-these-placements/)
- **[OPINION, search snippet]** Loomer's "master brief" lists placements among the things advertisers fixate on that don't matter, alongside detailed targeting and micromanaging which ad gets budget; he prefers value rules to hard restrictions. — [Jon Loomer, "The Master Brief"](https://www.jonloomer.com/meta-ads-master-brief/)
- **[META, second-hand]** Meta "does not recommend removing a placement just because it has shown higher costs to date." — quoted in [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/)
- **[VENDOR]** An agency says that when it audits accounts, Audience Network "sits near the top of the placement breakdown" and is usually left on from campaign build. No figures, and no statement of which optimisation goal those accounts used. — [Machina, 2026](https://wearemachina.com/insights/meta-ads-mistakes)
- **[VENDOR]** A new account has no purchase history, so Meta pays high prices while it learns who should see the ads; Meta can also cap a new account's daily spend regardless of budget. — [Odylic Media](https://www.odylicmedia.com/research/meta-new-ad-account-setup); [sprites.ai](https://www.sprites.ai/fix/meta-ads/new-account-not-spending)
- **[VENDOR]** Bach.ai: do not turn Audience Network off by default; "Leave it on until your own numbers say otherwise." Exclude only when "weeks of your own placement data show spend without purchases." Judge on "purchases and cost per purchase, not on CPM or CTR." — [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/)

### Inferences
- With Purchase as the optimisation event, the system bids on predicted purchase probability, so placements with low predicted conversion rates lose auctions even when their impressions are cheap. This is consistent with Loomer's data but his accounts have conversion history; a zero-history pixel has weaker predictions. The claim "it over-spends on junk placements before it has purchase data" is plausible but unproven in the sources found.
- At $45/day the downside of a misallocation is bounded and visible: a week of spend is about $315, and the placement breakdown will show where it went.

### Gaps
- No source found with data on placement spend distribution in the first days of a new pixel optimising for Purchase.
- No source found addressing Reels or right column over-spend for static image ads on new accounts.
- Loomer's full articles could not be read; dates of the two Audience Network posts are not confirmed (they may predate 2024).

---

## 3. What do practitioners recommend for low-spend accounts: all placements, feeds only, or all minus Audience Network?

### Takeaway
The sources found split into two camps, with no one found arguing for "Facebook and Instagram feeds only" on a purchase-optimised campaign: (a) leave everything on (Meta, Loomer for conversion goals, Bach.ai, Flighted); (b) exclude Audience Network as a cheap precaution, often at account level (several agency blogs). The disagreement is about Audience Network only, and camp (b) offers assertions rather than data.

### Cited Findings
- **[META, second-hand]** Meta recommends Advantage+ placements "for optimal performance and cost efficiency" and cites 11.7% lower cost per action (147,000 campaigns, 30 Aug–7 Sep 2025). — [Meta for Developers blog, 8 Oct 2025](https://developers.facebook.com/blog/post/2025/10/08/introducing-limited-spend-on-excluded-placements-in-marketing-api/); [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/)
- **[OPINION, search snippet]** Loomer: remove Audience Network only when the optimisation goal can be satisfied by low-quality actions (link clicks, landing page views). For conversions, keep Advantage+ placements. Even for click goals, removing it "just makes it a little better" because other placements also supply cheap low-quality actions. His later suggestion is a value rule lowering the Audience Network bid by 50% or 90% rather than a hard exclusion. — [Jon Loomer, "When Should You Edit Placements?"](https://www.jonloomer.com/qvt/when-should-you-edit-placements/); [Jon Loomer, "Stop Micromanaging Placements"](https://www.jonloomer.com/qvt/stop-micromanaging-placements/)
- **[VENDOR]** Flighted (byline 6 Jul 2026): "Do not restructure campaigns based on breakdown data" unless you have deep buying experience and a specific hypothesis; "Trust the algorithm's distribution. Fix the inputs it works with." — [Flighted, 6 Jul 2026](https://www.flighted.co/blog/the-meta-ads-breakdown-effect-explained)
- **[VENDOR]** ClickFortify advises excluding all three Audience Network placements, not just one; TheOptimizer says manual placement selection is "often better" for top-of-funnel objectives (link clicks, landing page views), i.e. not for Purchase. — [ClickFortify](https://clickfortify.com/blog/meta-ads-exclude-audience-network); [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)
- **[OPINION]** Common Thread Collective, 24 Aug 2026: use value rules to lower bids on placements previously excluded (it names Audience Network and Facebook Search); account-wide blocks on Audience Network remain available. Gives no placement performance data. — [Common Thread Collective, 24 Aug 2026](https://commonthreadco.com/blogs/coachs-corner/meta-is-removing-ad-placement-controls-what-ecommerce-brands-must-do-before-q4)
- **[VENDOR]** One guide notes retargeting campaigns with warm audiences may warrant high-visibility placements only. Not relevant to a single cold prospecting ad set. — [AdNabu, 2026](https://blog.adnabu.com/facebook/meta-advantage-plus-placements/)

### Inferences
- The three options rank by evidential support for this exact setup: all placements (supported by Meta's test and Loomer's own data) ≥ all minus Audience Network (low cost, unsupported by data, costs almost nothing if Loomer is right that Audience Network gets almost no purchase-optimised spend anyway) > feeds only (no support found; removes Stories, Reels, Marketplace and Search inventory and may no longer be possible at ad set level, see question 7).
- If Loomer's data holds, excluding Audience Network is close to a no-op for Purchase campaigns: little spend goes there, so little is saved and little is lost. The choice is then a matter of risk preference on a new pixel, not of expected performance.

### Gaps
- No named practitioner from the suggested list other than Loomer and Common Thread Collective produced citable guidance on low-spend placement choice in 2024–2026.
- No practitioner account data comparing feeds-only against all placements at under $100/day was found.

---

## 4. For a $100–$200 product bought by adults 25–65, which placements carry buyers and which skew young or low-intent?

### Takeaway
No dataset was found that measures purchases by placement and age together, or by placement for higher-priced products. Vendor benchmarks agree only directionally that Feed converts better than Reels and Stories and that Facebook reaches older users than Instagram; their numbers conflict with each other and should not be quoted as fact.

### Cited Findings
- **[DATA, vendor dataset, methodology not checked]** Strike Social Q2 2025 benchmark: Facebook Feed took the largest share of spend, generated 44% of all clicks and posted a 4.03% click-through rate; Facebook Reels Overlay took 26% of spend. Its Q1 2025 data conflicts (Feed 19.1% of spend, Reels Overlay 31%). Managed-service data, not ecommerce-specific. — [Strike Social, 2025](https://strikesocial.com/blog/facebook-feed-ads-meta-placements-efficiency/)
- **[DATA, second-hand]** Tinuiti Q4 2025 analysis as reported by search summary: Reels' share of impressions (29%) exceeded main Feed's (27%) for the first time. Source page not opened; attribution not verified. — reported via [cpa.rip, Q4 2025 analysis](https://cpa.rip/en/facebook/analysing-ads-q4-2025/)
- **[VENDOR]** "Reels and Stories are the cheapest reach and the weakest converters"; another says Stories and Reels cost per thousand impressions is 30–45% lower than feed "but conversion rates drop proportionally"; another says successful advertisers see 60–70% of "efficient spend" in Feed, 20–30% in Reels, 10–20% in Stories ("efficient" undefined). — [Conner Crowe, Q3 2026](https://connercrowe.com/benchmarks/meta-ads-cpm-by-placement/); [benly.ai, 2026](https://benly.ai/learn/meta-ads/meta-ads-feed-vs-stories-vs-reels)
- **[VENDOR]** Conversion-rate tables conflict: one lists Facebook Feed 1.95% and Instagram Stories 1.68%; another Facebook Feed 2.8% and Instagram Stories 1.9%. — [benly.ai](https://benly.ai/learn/meta-ads/meta-ads-feed-vs-stories-vs-reels); [stackmatix](https://www.stackmatix.com/blog/instagram-vs-facebook-ads-performance)
- **[VENDOR]** Age skew claims without conversion data: Facebook Feed 25–55, Instagram Reels 16–34; Facebook Stories "typically reaching older demographics" than Instagram Stories; "Instagram skews younger and more visual; Facebook reaches a broader age range." — [affmaven, 2026](https://affmaven.com/meta-ad-placements/); [conversion.studio, 2026](https://conversion.studio/blog/facebook-ad-placements)
- **[VENDOR]** Ads Manager lets you view placement and age together, and Meta labels platform and placement breakdown values as "estimated." — [Clarigital](https://www.clarigital.com/codex/paid-advertising/facebook-instagram/meta-ads-reporting/); [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/how-to-use-breakdowns-in-facebook-ads-manager/)

### Inferences
- With a 25+ age floor already set and Purchase optimisation on, the age skew of a placement matters less than it appears: the system is choosing people, not placements, and a 50-year-old on Reels is the same buyer as on Feed. The placement mainly changes how the ad is displayed (question 5).
- The directional agreement (Feed strongest, Reels/Stories cheap but weaker) plus static-image, caption-led creative suggests Facebook Feed and Instagram Feed will carry most purchases here. This is an inference; the account's own placement breakdown is the only reliable test.

### Gaps
- No public data on purchases by placement for 45+ buyers, or for $100–$200 products.
- Vendor conversion-rate benchmarks are unsourced and contradictory.

---

## 5. Static image ads with long captions: which placements show the caption and which hide or truncate it?

### Takeaway
Only the feeds give a long caption a real chance: roughly the first 125 characters show, with the rest behind "See more." Reels show about 40–72 characters, the right column is effectively headline-only, and Stories show little or none of the primary text (sources conflict). For caption-led "native" image ads this means non-feed placements deliver a different, weaker ad, though under Purchase optimisation that should show up as fewer conversions and less spend there.

### Cited Findings
- **[VENDOR, compiled from Meta's Ads Guide]** Facebook Feed: recommended primary text 50–150 characters, headline 27; text beyond about 125 characters is hidden behind "See More" (threshold varies by device). Instagram Feed: primary text 125, headline 40, same threshold. — [AdsUploader, updated 22 Dec 2026](https://adsuploader.com/blog/meta-ad-copy-specs)
- **[VENDOR, compiled from Meta's Ads Guide]** Reels: Facebook Reels primary text 40, headline 55; Instagram Reels primary text 44–72; Reels overlay primary text 60, headline 10. "Your copy either fits or it doesn't." — [AdsUploader, updated 22 Dec 2026](https://adsuploader.com/blog/meta-ad-copy-specs)
- **[VENDOR]** "Right Column is headline-only, don't rely on primary text or description being visible there." (A preview tool claims about 90 characters show; unverified.) — [AdsUploader](https://adsuploader.com/blog/meta-ad-copy-specs); conflicting figure from [Noble Growth previewer](https://noble-growth.pages.dev/tools/meta-ad-previewer/)
- **[VENDOR, conflicting]** Stories: one source lists a 125-character primary-text recommendation; another says that in Stories placements primary text and headline are not displayed. — [AdsUploader](https://adsuploader.com/blog/meta-ad-copy-specs); contradicted by [Madgicx](https://madgicx.com/answers/why-is-my-facebook-ad-text-cut-off)
- **[VENDOR, compiled from Meta's Ads Guide]** Marketplace, Audience Network and Facebook Search results: primary text 125, headline 40, description 30; these are among the few placements where the description field is reliably shown. — [AdsUploader, updated 22 Dec 2026](https://adsuploader.com/blog/meta-ad-copy-specs)
- **[META, second-hand]** Meta's help language says text "may be further truncated across various placements and devices"; the character counts are recommendations, not hard limits. — reported in [AdsUploader](https://adsuploader.com/blog/meta-ad-copy-specs)
- **[META, second-hand]** Meta's replacement for placement exclusions includes per-placement creative: up to ten images or videos per ad, with customisable aspect ratio and text per placement; "ads won't deliver in placements where the media assets aren't supported." — [Relevant Audience, 13 Oct 2026](https://www.relevantaudience.com/meta/meta-placement-controls-alternatives-documented/)

### Inferences
- A caption-led ad depends on the first ~125 characters everywhere; the hook must sit there, since even in Feed the rest needs a tap.
- In Stories and Reels a square or 4:5 static image with no on-image message and no visible caption is close to a blank ad. Two options follow: put the core claim and price on the image itself, or supply a 9:16 version with the message on it. Either is a creative fix rather than a placement exclusion.
- If per-placement text customisation is available in the account, a short Reels-length line can be set without touching the Feed caption.

### Gaps
- Meta's Ads Guide was not read directly; all specs are via a vendor compilation dated 22 Dec 2026.
- Whether Stories show any primary text for single-image ads in late 2026 is unresolved (sources conflict). The Ads Manager preview for each placement is the way to settle it.
- No test found measuring caption-led static ads by placement.

---

## 6. How should results by placement be read? How much spend or how many purchases before a breakdown means anything, and what is the "breakdown effect"?

### Takeaway
Meta's "breakdown effect" warns that a placement's average cost per result does not show what the next dollar there would have bought, so the placement that looks worse on average may be where the system rightly put most of the budget. No source gives a statistical minimum, but the practical guidance found is at least four weeks of data, and at this budget a placement will rarely have more than a handful of purchases, which is too few to rank placements by cost per purchase.

### Cited Findings
- **[META, second-hand]** Meta's worked example (as reported): a $500 budget across Facebook Stories and Instagram Stories. Facebook Stories started at $0.35 per result on day 1 and rose to $5.30 by day 10; Instagram Stories started at $0.72 and rose to $2.70. The system put $450 into Instagram Stories (average $1.46) and $50 into Facebook Stories (average $1.10). On averages alone it looks as if the dearer placement got the budget. — [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/how-to-use-breakdowns-in-facebook-ads-manager/); concept also at [Jon Loomer, "Meta's Breakdown Effect"](https://www.jonloomer.com/breakdown-effect/) (search snippet)
- **[OPINION, search snippet]** Loomer: misreading the breakdown this way leads advertisers to take manual actions that override Meta's automation, "which typically makes performance less efficient." — [Jon Loomer, "Meta's Breakdown Effect"](https://www.jonloomer.com/breakdown-effect/)
- **[VENDOR]** Flighted: "The base-rate ROAS you see is an average of all impressions… It does not tell you what the next dollar in that placement will return." "Breakdowns tell you how the system distributed its work, which is a description, not a prescription." Gives no spend threshold; recommends a four-week minimum evaluation window for value rules because conversion data lags. — [Flighted, 6 Jul 2026](https://www.flighted.co/blog/the-meta-ads-breakdown-effect-explained)
- **[VENDOR]** Critics note Meta publishes the concept without per-segment marginal figures, so the decision cannot be audited from the report. — [marxx.ai glossary](https://marxx.ai/glossary/breakdown-effect)
- **[VENDOR]** Bach.ai: read at least four weeks (last 28 days) of placement data; Meta gives no guidance on a test period; a small share of spend with few purchases is "Too little data to judge"; "small gaps between placements are not reliable enough to act on without a test"; the article says its thresholds are judgment calls, not Meta rules. The exclusion trigger it suggests is a large share of spend with no purchases and low landing page views. — [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/); [Bach.ai breakdowns guide, 2 Oct 2026](https://www.wittelsbach.ai/blog/how-to-use-breakdowns-in-facebook-ads-manager/)
- **[META, second-hand]** Meta labels platform, placement and device breakdown values as estimated. — [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/how-to-use-breakdowns-in-facebook-ads-manager/)

### Inferences
- Arithmetic for this account: $45/day is about $1,260 over 28 days. At a $50–$150 cost per purchase that is roughly 8–25 purchases in total, spread over 15-plus placements. Most placements will show zero or one purchase. Cost per purchase by placement will be noise; one sale moves a placement from "terrible" to "best."
- What the breakdown can show at this budget is spend share. A usable rule from the sources: act only if a non-feed placement takes a large share of spend over about four weeks (for scale, several multiples of the product's target cost per purchase, i.e. a few hundred dollars) with zero purchases and weak landing-page-view numbers. Small spend with no purchases is not evidence.
- The breakdown effect applies to marginal cost within a working system; it does not excuse a placement that takes a large share of spend with no purchases at all. The two rules do not conflict.

### Gaps
- No source gives a statistically grounded minimum number of purchases per placement. The "four weeks" figure is vendor judgment.
- Meta's breakdown-effect help page could not be read directly; the example numbers come through one vendor's summary.

---

## 7. Practical: excluding a placement in the 2026 Ads Manager with Advantage+ on, and the effect on Advantage+ status or score

### Takeaway
During 2026 Meta has been removing ad set placement selection for Sales, Leads and App promotion campaigns (gradual rollout, not universal as of late 2026), so the dependable route is account-level Placement Controls, which can block only Audience Network, Facebook Marketplace and Facebook right column. Where the ad set control still exists, excluding a placement turns Advantage+ placements off, counts as a significant edit, and by default still lets up to 5% of budget per excluded placement through unless a checkbox is unticked.

### Cited Findings
- **[META, second-hand]** Meta's help page "What's new in placement settings in Meta Ads Manager" (undated; flagged 12 Oct 2026) says manual ad set placements are removed for Leads, App promotion and Sales; "Awareness, traffic and engagement campaigns still support the option to make placement selections." The feature "is being rolled out gradually and may not be available to you yet." Replacements listed: per-placement creative, placement value rules, account controls. — [Relevant Audience, 13 Oct 2026, corrected 24 Dec 2026](https://www.relevantaudience.com/meta/meta-placement-controls-alternatives-documented/); Meta page: [facebook.com/business/help/1546753450586085](https://www.facebook.com/business/help/1546753450586085/) (body not readable)
- **[OPINION]** Common Thread Collective dates the announcement to 21 Aug 2026 and says "the ad-set-level exclusion option is gone," with no universal rollout date; Messenger Stories was removed as a placement on 27 Aug 2026. — [Common Thread Collective, 24 Aug 2026](https://commonthreadco.com/blogs/coachs-corner/meta-is-removing-ad-placement-controls-what-ecommerce-brands-must-do-before-q4). Advertisers began reporting missing controls on 25 Aug 2026, while Meta had made no wider announcement at that point. — [ppc.land, Aug 2026](https://ppc.land/some-meta-advertisers-lose-placement-controls-with-bid-cuts-capped-at-90/)
- **[META, second-hand] Account-level route.** Account controls exclude Audience Network (native, banner and interstitial), Audience Network rewarded video, Facebook Marketplace and Facebook right column; they "affect all campaigns in your account," and exclusions can now be set per objective (including Sales). — [Relevant Audience, 13 Oct 2026](https://www.relevantaudience.com/meta/meta-placement-controls-alternatives-documented/)
- **[VENDOR] Steps, account level:** Ads Manager → Advertising settings (gear) → Placement Controls → turn on "My business can only advertise on specific placements" → untick placements → Review changes → Apply. Changes can take up to 48 hours to reach existing campaigns. Account settings override ad set settings, including ad sets using Advantage+ placements. Other placements such as Facebook Reels cannot be blocked here. — [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)
- **[VENDOR] Steps, ad set level (only where still offered):** ad set → Placements → Show more settings → Placement controls → untick placements → then untick "Allow limited spending to excluded placements" (appears only after an exclusion) → publish. — [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)
- **[META]** Limited spend on excluded placements "allows up to 5% of your spend to be allocated for each excluded placement—when it's likely to improve performance." Available for Sales and Leads objectives. In the Marketing API advertisers "are not defaulted into limited spend." Placements fully opted out "will not receive any spend." — [Meta for Developers blog, 8 Oct 2025](https://developers.facebook.com/blog/post/2025/10/08/introducing-limited-spend-on-excluded-placements-in-marketing-api/)
- **[VENDOR, conflicts with the above on default]** In Ads Manager the checkbox is "turned on by default"; the 5% is per placement, so four exclusions could send up to 20% of budget to excluded placements. — [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore); [ppc.land](https://ppc.land/meta-pushes-spending-5-on-excluded-placements-for-sales-and-leads-campaigns/)
- **[VENDOR]** Value rules can lower a placement's bid by at most 90% and do not exclude it; not all placements are available as value-rule criteria. — [ppc.land, Aug 2026](https://ppc.land/some-meta-advertisers-lose-placement-controls-with-bid-cuts-capped-at-90/); [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)
- **[META, second-hand] Advantage+ status.** An ad set that excludes no placements and opts out of neither mobile nor desktop has the same configuration as Advantage+ placements and shows the Advantage+ marker as on; excluding any placement switches it to off. — [ppc.land, Aug 2026](https://ppc.land/some-meta-advertisers-lose-placement-controls-with-bid-cuts-capped-at-90/); [Bach.ai, 2 Oct 2026](https://www.wittelsbach.ai/blog/should-you-turn-off-audience-network/)
- **[META, second-hand] Opportunity score.** A 0–100 account score based on how many of Meta's recommendations are implemented; Meta says "Opportunity score (including a high score) itself does not reflect your actual or future performance." — [ppc.land, Aug 2026](https://ppc.land/some-meta-advertisers-lose-placement-controls-with-bid-cuts-capped-at-90/); [Social Media Today](https://www.socialmediatoday.com/news/meta-launches-opportunity-score-all-advertisers/750231/)
- **[VENDOR]** Changing placements at ad set level counts as a significant edit and can reset learning. — [TheOptimizer, 6 Jun 2026](https://theoptimizer.io/blog/meta-ads-placement-control-in-2026-how-to-actually-block-placements-its-not-as-simple-anymore)

### Inferences
- For this account the realistic options in late 2026 are: (1) leave Advantage+ placements untouched; (2) block Audience Network (and optionally right column and Marketplace) in account-level Placement Controls for the Sales objective, which keeps the ad set's Advantage+ placements setting intact while preventing delivery there; (3) a value rule bidding Audience Network down by up to 90%. A "feeds only" setup is not reachable through account controls, and may not be reachable at all if the account has lost ad set placement selection.
- 5% of $45/day is about $2.25/day per excluded placement, so the limited-spend leak is small in dollars; it matters only if a complete block is wanted.
- An ad set-level exclusion will likely lower the opportunity score or trigger a "turn on Advantage+ placements" recommendation, since the score counts recommendations adopted. Meta itself says the score does not reflect performance, so this is cosmetic. Whether an account-level block affects the score was not found.
- "Campaign score" in the question most likely refers to the opportunity score and the Advantage+ on/off indicator; no separate metric called "campaign score" appeared in the sources.

### Gaps
- Meta's help pages on placement settings, account controls and opportunity score could not be read directly; details rest on vendor summaries dated Jun–Dec 2026. The live Ads Manager for this account should be checked for which controls it still shows.
- Sources disagree on whether limited spend is on by default (Meta's API post: not defaulted; vendor reports of Ads Manager: on by default). These describe different interfaces and may both be true.
- No source states what an account-level placement block does to the opportunity score.
- Rollout status of the ad set placement removal for any given account in late December 2026 is unknown.
