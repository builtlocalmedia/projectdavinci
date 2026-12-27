# Project Da Vinci export audit

The source is published version 3, Git commit e7e0bbd4042647ded4bfce93778f67279c1ee243. A fresh checkout matched the saved version. The migration was built outside the checkout. No changes were published.

| Inventory | Source | Export |
|---|---:|---:|
| Disciplines with teaching guides | 17 | 17 |
| Named curriculum topics mapped to subjects | 333 | 333 |
| Four-part short courses | 333 | 333 |
| Separate multi-chapter course | 1 | 1 |
| Courses in total | 334 | 334 |
| Additional standalone briefings | 2 | 2 |
| Catalog packages | 336 | 336 |
| Explicit chapters | 8 | 8 |
| Original reading units | 343 | 343 |
| Connected lesson appearances | 999 | 999 |
| Lesson appearances including reuse | 1,342 | 1,342 |
| Guided reading paths | 19 | 19 |
| Distinct bundled image files | 5 | 5 |
| Fleet calculator | 1 | 1 |
| Authored quizzes, knowledge checks and answer explanations | 0 | 0 |

**Word counts.** Lesson Markdown contains 38,308 words including repeated readings and headings, or 11,715 counting each primary reading once. The count uses the validator’s word expression. Guides, path captions, interactive UI, URLs and metadata are excluded. There are 1,342 lesson-source records pointing to 342 distinct normalized URLs. The same reference can serve multiple readings.

## Reconciliation and limitations

- catalog.js matched curriculum.json inside the original PDV.zip. All 333 primary texts and each of their three selected connections were compared with the site's Markdown copies. library.js yielded eight chapters and two independent readings, cross-checked against the ten legacy Markdown files. campus.js supplied the ordered paths and related-reading algorithm. app.js supplied the chapter grouping, legacy links, thumbnails and shipping widget. The site ZIP mirrored the content and was not imported as an extra library.
- Source subjects had no separate IDs. Each named topic became a subject. The legacy course uses the geography subject. The two briefings use Renaissance and Assyrian Empire. Original chapter categories remain on the lessons. Short-course parts have not been promoted to chapters. The two geography entries and the two Renaissance entries have distinct IDs and folders.
- All 333 short courses consist of a brief original idea and case or implication plus three reused topics. They remain introductory and incomplete as long-form courses. The Geography of Power contains all eight published chapters in compact form. No completion certification, independent review or mastery is implied. The briefings are standalone texts. No empty or outline-only course records were found. No missing source readings were identified.
- Examples, concepts and cases remain in their original prose. No standalone glossary, formal learning objectives, question bank, answer explanations or separately structured key-concept collection existed. Empty quiz arrays preserve absence. Versions, reading estimates, IDs, normalized subject assignments and completeness labels are migration metadata. Descriptions reuse source text.
- All five WebP files matched the original archive byte for byte. earth.webp is the hero. 0.webp through 3.webp are the original thumbnails. They are project artwork with no separate third-party license notices in the checkout. The site supplied no individual short-course covers, additional maps, diagrams or downloadable illustrations. No substitute images were generated. No missing referenced local media or separately restricted local assets were found. Formal redistribution rights documentation was absent for the five images. Confirm rights before public relicensing. Linked external readings, graphics and PDF files have unverified redistribution rights and are retained only as citations. Link availability and factual accuracy were not audited.
- The shipping interaction is preserved as data and an implementation contract. The website shell, decorative icons, private storage and personalization were excluded. Nonessential referral and tracking parameters were removed from cited URLs. External URLs are optional for further reading. No authenticated media or runtime service is required.
