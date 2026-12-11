# Modern Fairy-Tale Book Retellings

## Project Overview

This project investigates how modern book adaptations reinterpret traditional fairy tales. I am interested in how adaptations change characters, settings, protagonist agency, themes, and the messages of their original stories.

My research question is:

**How do modern book retellings of highly visible and less visible fairy tales differ in themes, character changes, settings, and interpretations of their original stories?**

The project combines a custom dataset of 62 books with an audit of Fairytalez.com, a website that organizes and ranks traditional fairy tales.

## Book Discovery and Selection Process

I used the Fairytalez.com *Top 100 Most Popular Fairy Tales* as the starting point for selecting five tales to investigate. I chose tales with different ranking positions to include both highly visible and less visible stories:

- Rapunzel (rank 2)
- Cinderella (rank 3)
- Baba Yaga (rank 20)
- The Pied Piper of Hamelin (rank 79)
- The Wild Swans (rank 85)

I primarily used user-created lists on Goodreads to discover books associated with these fairy tales. These lists helped me identify potential retellings and adaptations that I could investigate further. I also used Goodreads book pages and other available book information sources to gather details such as titles, authors, publication years, and descriptions.

I included books that had a meaningful connection to one or more of the selected tales. This included direct retellings, loose retellings, folklore-inspired works, multi-tale adaptations, and continuations. I excluded unrelated books, superficial references to fairy tales, and reprints or editions that did not represent distinct adaptations.

The resulting dataset contains 62 books. It is a selected collection based on the books I could identify and evaluate, rather than a complete catalog of every modern adaptation.

## Dataset Description

The custom dataset is stored in:

`data/fairytale_dataset.csv`

It contains 62 book records and 15 fields:

| Field | Description |
|---|---|
| `adaptation_id` | Unique identifier for each book |
| `original_tale` | Fairy tale associated with the adaptation |
| `fairytalez_rank` | Tale's rank on Fairytalez.com |
| `book_title` | Title of the book |
| `author` | Book author |
| `publication_year` | Year the book was published |
| `medium` | Format or medium |
| `setting` | Setting of the adaptation |
| `character_changes` | Important changes to characters |
| `protagonist_agency` | How much control or decision-making power the protagonist has |
| `major_themes` | Main themes explored in the adaptation |
| `original_message` | Interpretation of the traditional tale's message |
| `adapted_message` | Message communicated by the modern adaptation |
| `source_url` | Link to the book information source |
| `retelling_type` | Classification of the adaptation |

### Dataset Breakdown

The 62 books are distributed across the five selected fairy tales:

| Fairy Tale | Number of Books |
|---|---:|
| Rapunzel | 15 |
| Cinderella | 15 |
| Baba Yaga | 12 |
| The Pied Piper of Hamelin | 10 |
| The Wild Swans | 10 |
| **Total** | **62** |

### Retelling Classifications

Each book was assigned one of six classifications:

- **Direct retelling:** Follows the main plot or recognizable structure of the traditional tale.
- **Loose retelling:** Uses recognizable elements of the tale but makes substantial changes to its plot, characters, or setting.
- **Folklore-inspired:** Draws on a fairy-tale figure, folklore tradition, or related motifs without directly retelling one specific story.
- **Multi-tale adaptation:** Combines elements from multiple fairy tales.
- **Continuation:** Continues or expands upon the events or characters of an existing fairy tale.
- **Uncertain:** Available information was insufficient to confidently determine the adaptation's relationship to the original tale.

These classifications involve interpretation. Book descriptions and other available information do not always provide enough detail to determine exactly how closely a work follows a traditional story.

## Fairytalez.com Audit

The project also examines Fairytalez.com as an existing cultural data source. The website organizes fairy tales, folktales, and fables and provides a *Top 100 Most Popular Fairy Tales* list.

The audit focuses on the five fairy tales used in the custom dataset. I examined their rankings, attributed authors, regions, reading levels, and related entries in the website's alphabetical index.

The audit is documented in:

- `fairytalez_audit.md` — written discussion of the audit, findings, and limitations.
- `data/fairytalez_audit_observations.csv` — structured observations collected from the website.

The audit found that the website's rankings and organization do not necessarily reflect the full range of traditional variants or modern adaptations. For example, Cinderella has numerous related entries representing different cultural traditions, while Baba Yaga appears both as a specific tale and as a recurring folklore figure.

The audit also found that some rankings changed between the project's initial collection and the December 8, 2026 review. The Pied Piper moved from rank 79 to 84, and The Wild Swans moved from rank 85 to 89. Fairytalez.com does not clearly explain its ranking methodology, so the reasons for these changes cannot be determined.

## Computational Methods and Analysis

I used Python and pandas to organize, clean, and analyze the dataset. I also used matplotlib to create visualizations of the results.

The main analysis script is:

`scripts/fairytale_analysis.py`

To run the analysis from the project folder, use:

```powershell
py scripts/fairytale_analysis.py
```

The script generates summary tables and visualizations in:

`analysis/output/`

These outputs include:

- `book_counts_by_tale.csv` — number of books associated with each fairy tale.
- `overall_retelling_types.csv` — overall distribution of retelling classifications.
- `retelling_types_by_tale.csv` — comparison of retelling types across the five tales.
- `overall_theme_terms.csv` — summary of recurring theme terms.
- `theme_terms_by_tale.csv` — theme comparisons across tales.
- `publication_year_summary.csv` — publication-year summary.
- `books_by_fairy_tale.png` — visualization of book counts by tale.
- `retelling_types.png` — visualization of overall retelling classifications.
- `retelling_types_by_tale.png` — comparison of classifications across tales.

The analysis also creates a ranked dataset at:

`analysis/output/fairytale_dataset_with_ranks.csv`

The primary dataset is `data/fairytale_dataset.csv`. The analysis output is a derived file created by the analysis script.

## Initial Findings

Several patterns emerged from the dataset:

- Direct retellings make up 38 of the 62 books, or approximately 61% of the collection.
- Rapunzel has 13 direct retellings out of 15 books.
- Cinderella has 12 direct retellings out of 15 books.
- Baba Yaga has 9 folklore-inspired works out of 12 books.

These results suggest that the five tales are represented differently in modern adaptations. Rapunzel and Cinderella have a large number of books that directly retell their recognizable stories, while the Baba Yaga collection contains more works inspired by a broader folklore tradition.

The distinction is important because not every modern adaptation follows the same kind of relationship with its source material. Some retellings preserve a familiar plot, while others use a character, figure, or motif as the starting point for a substantially different story.

## Limitations and Interpretive Decisions

This dataset has several limitations.

First, Goodreads user-created lists were the primary source for discovering books. These lists are useful for finding potential adaptations, but they are not comprehensive or systematically organized. Books that do not appear on these lists may be missing from the dataset.

Second, the Fairytalez.com rankings represent one website's popularity system. They should not be treated as universal measures of how well-known or culturally important a fairy tale is.

Third, some fields involve subjective interpretation. Character changes, protagonist agency, themes, and story messages can be understood differently depending on the reader and the available descriptions. In some cases, the available information was not detailed enough to establish a definitive interpretation.

Finally, Baba Yaga presents a particular classification challenge because she is a recurring figure in Slavic folklore rather than the protagonist of only one fixed story. Books inspired by Baba Yaga may draw from a broader tradition instead of adapting one specific narrative.

For these reasons, the dataset should be understood as an interpretive sample rather than an exhaustive or completely objective representation of modern fairy-tale retellings.

## Project Deliverables

- [Final Data Essay](data-essay.md)
- [Dataset Methodology](documentation/dataset_methodology.md)
- [Custom Fairy-Tale Dataset](data/fairytale_dataset.csv)
- [Fairytalez Audit](fairytalez_audit.md)
- [Audit Observations](data/fairytalez_audit_observations.csv)
- [Analysis Notebook](analysis/fairytale_visualization.ipynb)
- [Executed Notebook (HTML)](analysis/output/fairytale_visualization.html)

## Project Structure

```text
anika-fairytales/
│
├── README.md
├── fairytalez_audit.md
│
├── data/
│   ├── fairytale_dataset.csv
│   ├── fairytale_retelling_counts.csv
│   ├── fairytalez_audit_observations.csv
│   └── fairytale_37_book_starter_list.csv
│
├── documentation/
│   ├── ai-chat-log.md
│   └── instructor_feedback_milestone2.md
│
├── scripts/
│   ├── fairytale_analysis.py
│   ├── fairytale_dataset.py
│   ├── add_all_new_books.py
│   └── ...
│
└── analysis/
    └── output/
        ├── summary CSV files
        └── visualization PNG files
```

Additional archived dataset backups are stored in `archive/dataset_backups/`.