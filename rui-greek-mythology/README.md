# Greek Myths of Divine Punishment in Greek and Roman Sources

**Rui Yang · IS 310 Culture As Data · Fall 2026 · Group B1 (folklore and legends)**

**Final data essay:** [data-essay.md](data-essay.md)

## 0. What changed since Milestone 2

The Milestone 2 feedback asked for verification and interpretation rather than more myths, so the dataset still has 72 versions and 111 claims. What changed:

| Feedback | What I did | Where |
|---|---|---|
| Verify the medium-confidence loci and the claims central to the argument | A new script fetches every cited passage in Greek or Latin from the Perseus Scaife library and checks that it names the figure. 67 of the 68 loci it could fetch do; the other (Sophocles, *Ajax* 758–777) is the right passage but calls Ajax "that man". Four works are not in Perseus and are still unchecked. | `scripts/verify_loci.py`, `output/locus_check.csv` |
| Preserve enough evidence for readers to evaluate claims | 96 of the 103 claims based on the text now have a stable Scaife link and the opening words of the passage in the original language | `output/claim_evidence.csv` |
| Distinguish "Theoi omits it" from "I couldn't find or match it" | Every version now has a coverage category. I read each page that the automatic pass could not settle, and recorded what it shows. | `data/theoi_coverage_review.csv`, `output/theoi_coverage.csv` |
| Fix errors | V027 (Pentheus) pointed at the wrong Theoi page. Corrected to `Olympios/DionysosWrath2.html`, which quotes the *Bacchae*. | `data/myth_versions.csv` |
| Explain `transgression` for victims; give codebook examples | Section 4 | below |
| Make the Greek/Roman distinction prominent | Retitled, and section 2 explains the 16 Latin versions | below |
| Expand the AI statement | Section 12 | below |
| Gender as a field? | Not added. Following the feedback, the audit uses the existing `transgressor_status` field instead. | section 8 |

## 1. What this dataset is

Greek myths are usually collected as stories: who did what to whom. This dataset records **what a story was used to do**, and **where that interpretation comes from**.

Following the Milestone 1 feedback, I narrowed my topic from "the social functions of Greek myth" to one aspect: **myths of mortals (and a few immortals) who cross a line and are punished by the gods**. These are the stories most often described as teaching tools. I want to test that description against the sources.

**Research question:** When ancient authors tell a punishment myth, what do they use it to teach, and is it the same lesson each time the story is retold?

## 2. Unit of analysis and boundaries

- **One row = one version of a myth in one specific ancient source.** Niobe in Homer's *Iliad* and Niobe in Ovid's *Metamorphoses* are two rows. The same myth is often used for different purposes in different texts, and a myth-level row would hide that.
- **Interpretations are kept in a separate table** (`function_claims.csv`). One version can carry several claims, and claims can disagree.
- **Greek and Roman sources.** Greek sources run from Homer (c. 750–700 BCE) to the mythographers of the Roman Empire (1st–3rd c. CE). **Sixteen versions are Latin (Ovid and Virgil) and count as Roman reception, not as evidence of what an earlier Greek audience heard.** They are included because for some myths (Arachne, Baucis and Philemon) Ovid is the earliest full telling that survives. They can always be filtered out with `source_language`.
- **Size:** 72 versions of 50 myths, with 111 function claims.

## 3. Files

| File | What it is |
|---|---|
| `data-essay.md` | The final data essay |
| `data/myth_versions.csv` | The dataset: one row per version of a myth in a source |
| `data/function_claims.csv` | What each version is claimed to teach, and the evidence for each claim |
| `data/theoi_coverage_review.csv` | My hand review of every version the automatic Theoi check could not settle |
| `scripts/myth_audit.py` | Validates the data, summarises it, and audits it against Theoi.com |
| `scripts/verify_loci.py` | Checks each locus against the Greek or Latin text in Perseus and saves evidence links |
| `output/validation_report.txt` | Problems found in the data (currently none) |
| `output/theoi_audit.csv` | Does the linked Theoi page cite the same ancient source? |
| `output/theoi_coverage.csv` | One coverage category per version, automatic and reviewed |
| `output/locus_check.csv` | Does the cited passage name the figure? With a Scaife link |
| `output/claim_evidence.csv` | Scaife link and opening words of the evidence passage for each claim based on the text |

The `output/theoi_cache/` and `output/perseus_cache/` folders hold downloaded pages. They are not in the repository (`.gitignore`) and are rebuilt when the scripts run.

## 4. Fields

### `myth_versions.csv`

| Field | Meaning |
|---|---|
| `version_id` | Unique ID (V001…) |
| `myth_id`, `myth` | Groups versions of the same myth (M01…) |
| `figures` | Main characters, separated by `;` |
| `transgression` | The offence **as this source frames it**. This is not my judgement that the figure did wrong (see below). |
| `transgressor_status` | mortal, hero, demigod, titan, giant, nymph, or satyr |
| `punisher`, `punishment` | Who punishes and how, according to this source |
| `source_author`, `source_work`, `source_locus` | Where the version is found. Square brackets, as in [Aeschylus], mean disputed authorship. |
| `source_language`, `approx_date`, `period` | Greek or Latin; approximate date; one of archaic, classical, hellenistic, roman_imperial |
| `genre` | The kind of text (epic, tragedy, epinician lyric, mythography…) |
| `narrative_frame` | **How the source uses the story** (see below) |
| `locus_confidence` | How sure I was of the line numbers when I entered them. See `output/locus_check.csv` for the later check. |
| `theoi_page` | The matching Theoi.com page, if one exists |
| `notes` | Anything that doesn't fit the columns |

**What `transgression` records.** The column name assumes a wrongdoer, and for several rows that assumption fails. I record the source's framing and mark the rest explicitly:
- **Not stated:** Homer shows Tantalus and Sisyphus being punished but gives no crime (V007, V009). Later sources supply different crimes.
- **Alleged or source-framed:** "Loses her virginity (to Zeus)" (Callisto, V064) is the offence as Apollodorus' punishing goddess sees it, not a wrong Callisto chose.
- **None:** the source says there was no offence: Io in *Prometheus Bound* (V062), and Ceyx and Alcyone in Ovid (V061), where the same couple who are punished in Apollodorus simply suffer.
- **No divine punisher:** Icarus (V032–V033) breaks his father's rule, not a god's, and the sea is the only punishment.

These boundary cases stay in the dataset deliberately. The essay uses them to show where "punishment myth" stops working as a category.

**`narrative_frame` values:**
- `poet_narration`: the poet tells the story directly.
- `character_narration`: a character tells it, with no clear persuasive aim.
- `exemplum_in_speech`: a character tells it **to make someone do or believe something**.
- `lyric_narration`: told inside a victory ode or other lyric poem.
- `choral_ode`: sung by a tragic chorus.
- `dramatic_plot`: the story is the plot of a play.
- `philosophical_argument`: used as part of an argument.
- `mythographic_summary`: a handbook summary.
- `local_tradition`: tied to a place, landmark, or cult.

### `function_claims.csv`

| Field | Meaning |
|---|---|
| `function_code` | What the story is claimed to teach or do (codebook below) |
| `claim` | The claim in one sentence |
| `evidence_type` | `explicit_in_text` (the source says it), `implied_in_text` (the plot clearly suggests it), `scholarly` (a published interpretation), or `compiler_inference` (my own reading) |
| `evidence_locus` | Where the evidence is |
| `interpreter` | Whose interpretation this is |
| `confidence` | high, medium, or low |
| `contested`, `alternative_reading` | Whether the claim can reasonably be read another way, and how |

**Function codebook, with an example of each from the data:**

| Code | Meaning | Example |
|---|---|---|
| `RESPECT_GODS` | Honour the gods; don't neglect or deny their worship | Dionysus punishes Thebes for denying he is a god (Pentheus, *Bacchae*, C045) |
| `MORTAL_LIMITS` | Don't compete with or claim equality with a god | Niobe compared herself to Leto (*Iliad* 24.607–609, C023) |
| `SELF_RESTRAINT` | Moderate appetite, greed or recklessness, whoever the rule comes from | Daedalus tells Icarus to fly the middle course (*Met.* 8.203–206, C052) |
| `XENIA` | Hospitality between guest and host | The Cyclops ignores Zeus, protector of guests (*Odyssey* 9, C035) |
| `JUSTICE` | Fair dealing, keeping agreements | Laomedon cheats Poseidon and Apollo of their wage (*Iliad* 21, C082) |
| `GRATITUDE` | Repay benefactors | Ixion on his wheel tells mortals to repay kindness (Pindar, *Pythian* 2.21–24, C019) |
| `SEXUAL_NORMS` | Sexual and marital conduct | Ixion desires Zeus' wife (*Pythian* 2, C020) |
| `KINSHIP` | Duties within the family | The Atreid family curse (*Agamemnon*, C111) |
| `GENDER_ROLES` | Claims about what women or men are | Women as a burden on men (Hesiod, *Theogony*, C011) |
| `WORK_ETHIC` | The need for labour | Prometheus framed as advice to Perses to work (*Works and Days*, C005) |
| `POLITICAL_ORDER` | How communities and rulers should work | Zeus gives *aidos* and *dike* to all (Plato, *Protagoras* 322c–d, C007) |
| `EXPLAIN_SUFFERING` | Why humans suffer | Zeus says mortals cause their own suffering (*Odyssey* 1, C087) |
| `ETIOLOGY` | Explains a rite, place, animal or natural feature | Why humans burn bones for the gods (*Theogony* 556–557, C001) |
| `CONSOLATION_PERSUASION` | Used to comfort or persuade a listener | Achilles uses Niobe to make Priam eat (*Iliad* 24.601–602, C022) |
| `DIVINE_ARBITRARINESS` | The story presents the gods as unfair | Ovid: Actaeon's fault was bad luck, not crime (*Met.* 3.141–142, C042) |

**Where the three most common codes overlap.** `MORTAL_LIMITS` is for rivalry with a god: boasting, competing, claiming equality. `RESPECT_GODS` is for neglect or denial of worship. `SELF_RESTRAINT` is for excess that need not involve a god at all, which is why it is the only one of the three that fits Icarus. A version can carry more than one code (Arachne both competes with Athena and refuses to honour her), and when a reading could go either way it is marked `contested`. The feedback suggested treating this overlap as evidence rather than noise. The essay does this: the same story moves between codes depending on who tells it.

## 5. From cultural material to data

**Step 1: from stories to a working representation.** Each version was drafted by recording its plot, who tells the story, to whom, and why. Already at this stage I was making choices:
- what counts as "the" transgression when a source gives none (Homer's Tantalus and Sisyphus)
- whether a victim like Io belongs in a "punishment" dataset at all
- how to treat a source that gives two competing versions (Apollodorus on Actaeon)

**Step 2: from that representation to structured data.**
- **Free-text columns** keep the story's own terms: transgression, punishment, figures.
- **Controlled vocabularies** make the data comparable: `narrative_frame`, `period`, `function_code`. Every controlled value is defined above and checked by the script.
- **Interpretations go in their own table**, each with its evidence type and an alternative reading where one exists.

**Step 3: checking the representation against the sources (final stage).** See section 7.

## 6. Inclusion and exclusion decisions

- **Included:** stories where a figure is punished, or is harmed in a way the source frames as punishment, by a god or by divine order.
- **Included as boundary cases:** Icarus (no god punishes him), Io and Callisto (victims rather than wrongdoers), and Ovid's Ceyx and Alcyone (the same couple with no crime).
- **Included as a philosophical use:** Plato's Myth of Er and Protagoras' Prometheus story.
- **Excluded:**
  - historical anecdotes, such as Croesus in Herodotus
  - punishments of gods by gods, such as the Titans, because they are about cosmic order rather than human conduct
  - versions known only from brief allusions
  - fragmentary plays, such as Sophocles' *Tereus* and Euripides' *Phaethon*: there isn't enough text to judge how the story was used
- **Numbering:** line numbers follow the standard numbering of the Greek and Latin texts, as used by the Perseus editions linked in `output/locus_check.csv`.

## 7. Computational process

Both scripts use only the Python standard library (`rich` is optional, for nicer tables).

```bash
python scripts/myth_audit.py            # validate + summarise + Theoi audit and coverage
python scripts/myth_audit.py --offline  # validate + summarise only
python scripts/verify_loci.py           # check loci and claims against Perseus texts
```

### `myth_audit.py`

1. **Validates** both files: required fields, allowed values, unique IDs, every claim links to a real version, every `explicit_in_text` claim gives a locus, and every `contested` claim gives an alternative reading.
2. **Summarises** the data: versions by period and language, narrative frames, functions by kind of evidence, and myths told in more than one source.
3. **Audits Theoi.com.** For each version with a linked page, it checks whether Theoi cites the same author and work near the same lines.
4. **Gives every version a coverage category** (new). For versions with no page of their own, it searches 43 other Theoi pages: the Olympians' main, "Wrath", "Myths" and "Loves" pages, and the Underworld pages. A version counts as "told on another page" only if that page cites the same passage; a name alone is not enough. It then merges in my hand review (`data/theoi_coverage_review.csv`) and reports both the automatic and the reviewed result.

### `verify_loci.py` (new)

1. Turns each author, work and locus into a CTS reference and downloads that passage in Greek or Latin from the Perseus Scaife library (cached, one request per second).
2. Checks whether the passage names the myth's figure, ignoring accents. Where a passage doesn't name the figure, a key word stands in: Ovid never names Callisto, so `nonacrin-` ("the girl from Nonacris") is used. The stems are listed in the script.
3. For each claim marked `explicit_in_text` or `implied_in_text`, it saves a stable link and the opening words of the evidence passage.

### Limitations

- A Theoi "no" means "check by hand", not "Theoi is wrong". The hand review proved this: **the automatic reading was wrong for 11 of the 24 versions I reviewed.** Common failures:
  - Theoi quotes the Tantalus and Sisyphus passages under the heading "Odyssey Book 11 (the Nekyia)", with no line numbers to match.
  - Name searches catch other figures: "Alkyone" inside the Giant *Alkyoneus*, the island Ikaros, the Giant Eurytos, Seneca's *Oedipus*.
  - Apollodorus' three-level numbering (1.9.3) gives false line matches.
- Finding a name in a passage confirms the locus points to the right place, not that every line in a long range is right.
- Plato is checked by Stephanus page without the letter, so the Plato passages are slightly wider than cited.
- Four works are not in Perseus under the identifiers I used: Apollodorus' *Epitome*, Callimachus' *Hymn* 6, Antoninus Liberalis and Bacchylides. Those versions (V033, V049, V067, V068) remain unchecked.

### Results

- **Validation:** no problems.
- **Periods:** 21 versions are archaic, 19 classical, 1 hellenistic, and 31 Roman imperial (15 in Greek, 16 in Latin).
- **Evidence:** Of 111 claims, 84 are stated outright in the source, 19 are implied by the plot, 1 is scholarly, and 7 rest only on my own inference. 16 are marked contested.
- **Loci:** all 40 high-confidence loci and 27 of the 32 medium-confidence loci point to a passage naming the figure. One medium locus was checked by hand (*Ajax*), and four are not available in Perseus.
- **Most common lessons:** respect the gods (19 claims) and know your mortal limits (23). But 12 claims record a source presenting the gods as unfair.
- **Same myth, different jobs:**
  - Niobe is a warning in Ovid but a **consolation** in the *Iliad*.
  - Actaeon is a warning in Euripides, but Ovid calls his fault **bad luck, not crime**.
  - Prometheus is about sacrifice in Hesiod, tyranny in *Prometheus Bound*, and civic virtue in Plato.

## 8. Theoi audit

**What I audited: Theoi Greek Mythology (theoi.com).** Theoi is a large, widely used, volunteer-run site that organises mythology by gods and other beings and quotes ancient sources in translation under each entry. Britannica, proposed in Milestone 1, was dropped after the feedback because it is not data at scale.

**How the datasets connect:** both cite the same ancient passages, so I can line my rows up against Theoi's citations passage by passage.

**Coverage after review (72 versions):**

| Category | Versions |
|---|---|
| Has its own page, which cites this source | 49 |
| Has its own page, which tells the story from other sources | 3 |
| No page of its own; this source is quoted under another figure or god | 4 |
| No page of its own; figure appears elsewhere, but not this version | 8 |
| Not found on any searched page | 8 |

**By status:** 19 of 50 mortal versions (38%) and 1 of 5 hero versions have no Theoi page of their own. All 17 versions about titans, giants, demigods, nymphs and satyrs do. Seven of the eight versions not found at all are about mortals.

**What this shows about Theoi's categories.** Theoi files punishment stories under the god who punishes ("Wrath of Artemis", "Wrath of Hermes"). But the gods who punish most in my data have no such page: **Theoi has "Wrath" pages for Artemis, Athena, Hera, Aphrodite, Dionysus and Hermes, and none for Zeus, Poseidon or Apollo.** Six of the 20 versions with no page of their own are punished by Zeus (Zeus, Jupiter, or Zeus Xenios). Stories with no divine punisher at all have nowhere to go: Icarus (none), the Myth of Er (judges of the dead), Oedipus (an oracle), Atreus and Thyestes (a family curse). When Theoi does tell such a story, it files it by the god's role: Baucis and Philemon appear as a "Wrath of Hermes" story, and Zeus' speech about Aegisthus appears as one of Hermes' errands.

**What remains uncertain:** I searched 43 god and Underworld pages plus the linked pages. Theoi has thousands of pages, so "not found" means "not found where a site organised by gods would put it", not "absent from Theoi".

## 9. Reflection

When I started this project, I wanted to explore the social functions of Greek myths in general, but after the feedback from Milestone 1, I decided to focus on myths involving punishment by the gods. I think this made the project more focused and easier to analyze. One thing I found interesting was that the same myth could have different meanings depending on the source. For example, Niobe is a warning in Ovid, but her story in the Iliad is more about consolation. This made me realize that myths do not always teach one specific lesson, and their meaning can change depending on the context. I also think the one-row-per-version approach worked well because it allowed me to compare different versions without treating them as having the same meaning. However, deciding how to classify some myths was difficult, especially when the characters were victims rather than people who had done something wrong.
For the next stage, I would consider adjusting the function codebook because some stories can fit into multiple categories, and their meanings are not always clear. I would keep the Latin sources because they provide useful comparisons, but I would make sure to distinguish Roman reception from Greek traditions. I also think Theoi is a useful starting point for checking sources, although it does not cover every version in my dataset. The most important thing I learned is that turning cultural material into data requires making decisions about what to include and how to interpret it. The script can check the structure and identify problems, but it cannot fully decide what a myth means. That still requires reading the sources and understanding their context.

## 10. Scholarly sources

1. **"V. Mythology." *New Surveys in the Classics* 46 (2016): 64–78.** Treats myth as part of Greek culture rather than as entertainment, which supports my focus on what myths did for communities, including the `RESPECT_GODS` and `ETIOLOGY` codes.
2. **Detienne, Marcel, and Jean-Pierre Vernant, eds. *The Cuisine of Sacrifice among the Greeks*. Trans. Paula Wissing. University of Chicago Press, 1989.** Argues that myth does something for a community beyond teaching a moral; the source of claim C002, on Prometheus and sacrifice.
3. **Buxton, Richard. *Imaginary Greece: The Contexts of Mythology*. Cambridge University Press, 1994.** Myths must be understood through the settings in which they were told (household, festival, theatre), which is why the dataset has a `narrative_frame` field and one row per version.

## 11. Reuse

- **License:** see the group repository's LICENSE. The ancient texts quoted in `output/` are public domain (Perseus editions). Theoi pages are © Theoi Project and are not redistributed; the cache stays local.
- **Please don't reuse the function claims as facts about "what a myth means".** Each is one reading with its evidence type, and 16 are contested.
- **Suggested citation:** Yang, Rui. *Greek Myths of Divine Punishment in Greek and Roman Sources* (dataset). IS 310, University of Illinois, Fall 2026. https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b1/tree/main/rui-greek-mythology

## 12. AI use statement

I used Claude (Anthropic) throughout this project. Because AI shaped the dataset itself, not just the writing, here is what it did and how I checked it.

**What Claude proposed or produced**
- After the Milestone 1 feedback, the narrowed scope (divine punishment), the one-row-per-version unit, and the split between `myth_versions.csv` and `function_claims.csv`.
- The first draft of the codebooks (`narrative_frame`, `function_code`, `evidence_type`), including `DIVINE_ARBITRARINESS`.
- **The first draft of all 72 version rows and 111 claims, written from its own knowledge of the ancient texts rather than from texts it had in front of it.** This is the main reason verification became the priority of the final stage.
- `myth_audit.py`, `verify_loci.py`, and drafts of most of this README and the data essay.

**How the AI output was checked**
- **Loci and claims:** `verify_loci.py` checks every locus against the Greek and Latin texts in Perseus rather than trusting the generated line numbers. 67 of 68 checkable loci hold; four could not be checked.
- **Theoi audit:** I did not accept the automatic coverage categories. Each unsettled version was checked by reading the page, and 11 of the 24 automatic results were wrong (section 7).
- **Errors found:** a wrong Theoi link for Pentheus (V027), and a fault in the first version of the coverage rule, which counted the island Ikaros as evidence for Icarus. Both are fixed.
- **Code:** I ran both scripts and compared their output with the pages and passages they claimed to match.

**Decisions that were mine** *(Rui: fill in from your own work. For example: which boundary cases to keep, whether to keep the Latin sources, choosing Theoi over Britannica, any classifications you changed or rejected.)*
- [ ]
- [ ]

**What I rejected or revised** *(Rui: list any suggested rows, codes or claims you changed or removed, or write "none" honestly.)*
- [ ]

**What remains unchecked:** the medium- and low-confidence claims that are not central to the essay, the four works not in Perseus, and my descriptions of the three scholarly sources in section 10, which I still need to confirm against the books themselves.
