# Audit of existing folklore data

## Source and provenance
The comparison uses Yuri Berezkin and Eugene Duvakin's analytical catalogue of folklore and mythological motifs, specifically its public English motif list (https://www.ruthenia.ru/folklore/berezkin/eng.html). The separate Folklore Database interface (https://folkloredatabase.com/db_browse.php) credits Jonathan Fielder-White for English translation and additional metadata, and warns of possible translation errors. Individual narratives in that interface require login. This audit therefore compares public motif descriptions, not underlying narrative attestations. No bulk scraping was performed.

## Method
I selected a purposive sample of 15 events from the revised 60-event dataset to include ordinary actions, bargaining, mercy, supernatural encounters, deception and transformations. This is not a random or representative sample. Candidate entries were located through targeted searches of the public English list, including terms recorded in the CSV; these are topic/search cues, not an exhaustive query log. The candidate descriptions are short paraphrases, not original catalogue text. Each event was compared with a candidate motif and assigned a manual match label. Exact means the event or its immediate context fits a core motif element; partial means some structural overlap but a meaningful difference; ambiguous means the event does not establish enough context; absent means no defensible match was established among the entries reviewed. A rejected candidate may still have an ID. None of these labels establishes cultural equivalence.

## Findings
Four events fit elements of K36 (animal enchantment), five had partial matches, two were ambiguous and four had no defensible match in the bounded review. JN032 and JN049 illustrate how a transformation and its reversal become separate records in the custom dataset but relate to the same catalogue motif. JN051 adds punishment to that sequence. JN018 shares a release bargain with L94, but the merchant promises his own return rather than a child. JN029 uses a story to negotiate mercy, whereas the reviewed storytelling candidate M198A3 uses a story to identify guilt. This difference matters more than the shared presence of storytelling.

The custom dataset preserves sequence and local narrative function. The catalogue supports comparison across traditions, but a motif description alone cannot establish the meaning of a specific edition. The K73 page (https://www.folkloredatabase.com/motif/K73) lists both geographically defined traditions and literary traditions, including the Arabian Nights, demonstrating that a tradition label is not necessarily a country. It does not establish that Lang's specific adaptation was indexed. The public list and the enhanced interface may differ in wording or coverage; no Russian-to-English translation audit was completed.

## Limits and reuse
The custom event summaries have not been independently checked against Lang's original passages in this audit. Match labels are proposed research interpretations and should be reviewed against both sources. Four exact labels refer to one motif, not four independent stories or catalogue motifs. No absence claim applies to the full catalogue. The notebook validates links and summarizes manually assigned labels; it does not automatically discover motifs. Reuse the original comparison notes with attribution and retain catalogue IDs and links. Consult source rights before redistributing catalogue text or metadata; no bulk catalogue data is included. Review the sample and match decisions before submission.

## Reproduce
Keep both CSVs and audit.ipynb together. Open the notebook and run all cells with Python 3 and matplotlib installed. The notebook generates audit_comparison.png. The original custom analysis remains in the separate revision package.

## References
- Berezkin, Yuri, and Eugene Duvakin. Thematic classification and distribution of folklore and mythological motifs by area: Analytical catalogue. https://www.ruthenia.ru/folklore/berezkin/eng.html
- Fielder-White, Jonathan. 2026. The Folklore Database. https://folkloredatabase.com/
- Lang, Andrew, ed. 1898. The Arabian Nights Entertainments. Project Gutenberg, ebook 128. https://www.gutenberg.org/ebooks/128
