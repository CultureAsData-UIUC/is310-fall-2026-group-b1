
# German Folklore and National Identity

**Author:** Erin Chon  
**Course:** IS 310: Culture as Data  
**Group:** B1  
**Semester:** Fall 2026

## Research Question

How did the Brothers Grimm's collection and classification of folktales contribute to the perception of these stories as German, despite their connections to other cultural traditions?

## Project Overview

This project examines the relationship between folklore, cultural representation, and German national identity through two approaches: constructing a custom dataset and auditing an existing dataset from Kaggle.

My goal is to investigate how historical, editorial, and computational decisions preserve or obscure the cultural complexity of folktales.

[Read my final data essay](data-essay.qmd).

## Dataset Overview

My final custom dataset contains 50 records and 26 fields. I selected KHM 1–50 from the Brothers Grimm's Children's and Household Tales to establish a consistent and reproducible sample.

Each row represents one KHM entry, although some entries contain multiple narratives.

The original dataset contained 10 fields and was expanded through computational extraction, classification, historical research, and revisions based on instructor feedback.

- [Original Dataset](grimm_folklore_dataset.csv)
- [Final Dataset](grimm_folklore_final.csv)
- [Historical Comparison](historical_comparison.csv)

## Data Dictionary

| Field | Description |
|---|---|
| khm_number | Unique identifier in the Grimm collection |
| title | English title of the tale |
| atu_type | Recorded folktale classification codes |
| tale_type | Computationally assigned narrative category |
| documented_source | Recorded storyteller or written source |
| source_region | Geographic association of the source |
| cross_cultural_connection | Connections to other cultural or literary traditions |
| source_evidence_status | Documented, probable, or unknown source attribution |
| origin_notes | Historical context and uncertainties |
| source_citation | Reference for historical information |
| source_url | URL used for computational extraction |
| scraped_title | Title extracted from the source website |
| mentioned_years | Four-digit numeric references extracted from source notes |
| language_mentions | Language-related keywords detected in source notes |
| geographic_mentions | Geographic keywords detected in source notes |
| extraction_status | Outcome of computational extraction |
| source_type | Medium of historical transmission |
| source_language | Recorded language of the historical source |
| earlier_related_work | Earlier documented or related literary work |
| related_cultural_traditions | Cultural traditions identified through historical coding |
| review_citation | Citation supporting focused historical coding |
| research_status | Level of historical research completed |
| source_region_original | Geographic or linguistic value before restructuring |
| region_association_type | Nature of the recorded geographic or linguistic association |
| atu_type_original | Classification codes before restructuring |
| migratory_legend_type | Separately recorded migratory legend identifiers |

## Cultural Sources

My primary digital resource was D. L. Ashliman's Grimm folktale collection at the University of Pittsburgh.

- [Ashliman's Grimm Collection](https://sites.pitt.edu/~dash/grimmtales.html)
- [ATU Classification Reference](https://guides.library.harvard.edu/folk_and_myth/indices)
- [Kaggle Dataset](https://www.kaggle.com/datasets/tschomacker/grimms-fairy-tales)
- [Project Gutenberg eBook #2591](https://www.gutenberg.org/ebooks/2591)

Individual historical source citations are preserved within the dataset.

## Computational Methods

I used Python, pandas, requests, BeautifulSoup, regular expressions, and Matplotlib to construct and analyze my dataset.

The computational process included:

1. Constructing and validating the original 50-record dataset.
2. Categorizing tales using existing folktale classification codes.
3. Extracting historical metadata from Ashliman's website.
4. Identifying linguistic, geographic, and numeric mentions.
5. Merging the extracted information using KHM identifiers.
6. Conducting focused historical coding on five tales.
7. Refining geographic and classification fields.
8. Validating and exporting the final dataset.

Computational extraction was successful for 40 of the 50 tales. Unsuccessful extractions were retained and documented.

## Historical Research and Interpretive Decisions

Historical-source information was recorded for 11 tales, including five selected for more detailed historical coding:

- Rapunzel
- Little Red Cap
- The Elves
- The Juniper Tree
- Little Brier-Rose

I avoided assigning definitive national origins because earlier literary versions, publication locations, and storyteller associations do not necessarily establish where a folktale originated.

I distinguished between geographic associations and linguistic traditions and preserved unknown values rather than making unsupported assumptions.

## Key Findings

- 31 of the 50 tales were categorized as Tales of Magic.
- Historical metadata extraction succeeded for 80% of the records.
- Automated keyword matching overlooked some documented French and Italian literary connections.
- Historical interpretation remained necessary even when computational extraction was successful.

![Language mentions](language_mentions.png)

![Geographic mentions](geographic_mentions.png)

## Existing Dataset Audit

I audited the Grimms' Fairy Tales dataset published on Kaggle by tschomacker.

The dataset originally contained 63 records and three columns: index, title, and text.

I identified Project Gutenberg eBook #2591 as its likely textual source, although the uploader's exact transformation process remains unknown.

Using normalized titles and alternative title mappings, I identified corresponding records for 26 of my 50 custom entries, including partial and segmentation-related matches.

### Segmentation Error

The second episode of Little Red Cap was incorrectly represented as a separate record in the Kaggle dataset.

After comparing the story boundaries with Project Gutenberg, I used Python to reconstruct the episode and merge the two records.

| Measurement | Before | After |
|---|---:|---:|
| Dataset records | 63 | 62 |
| Little Red Cap word count | 1,086 | 1,378 |

The correction recovered 292 words and increased the story's word count by 26.89%.

This demonstrates how computational transformations can alter the boundaries of cultural objects.

## Limitations

- Only 11 tales received historical-source research, with five receiving more detailed coding.
- Computational extraction was unsuccessful for 10 entries.
- Keyword matching cannot distinguish historical origins from translations or other contextual references.
- Extracted four-digit numbers may include classification identifiers rather than years.
- English titles vary across translations.
- Unmatched tales are not necessarily absent from the Kaggle dataset.
- Computational validation cannot independently establish historical accuracy.
- Neither dataset fully represents the historical and cultural complexity of folklore.

## Reproducibility

To reproduce the computational work:

1. Download the original custom dataset from this repository.
2. Open Grimm_Folklore_Dataset.ipynb in Google Colab or Jupyter.
3. Upload grimm_folklore_dataset.csv.
4. Run the notebook cells in order.
5. Download grimms_fairytales.csv from the original Kaggle dataset.
6. Open Grimm_Folklore_Audit.ipynb.
7. Upload the Kaggle CSV and grimm_folklore_final.csv.
8. Run the audit notebook cells in order.

Required Python libraries:

- pandas
- requests
- beautifulsoup4
- matplotlib

Web scraping results may change if the source website is modified. Researchers should respect automated access restrictions and source reuse conditions.

## Ethics and Reuse

This project prioritizes transparency, historical uncertainty, and responsible cultural representation.

Users should consult the group repository's license before reusing original project data and code. Third-party sources remain subject to their own copyright and reuse conditions.

Full copyrighted translations and historical source notes are not redistributed as part of the custom dataset.

The original Kaggle dataset should be obtained from its publisher and used according to its applicable license.

Historical attributions should be interpreted alongside their citations and evidence status.

## AI Use and Human Verification

I used OpenAI's ChatGPT throughout this project to assist with:

- Developing and restructuring dataset fields.
- Revising Python code.
- Debugging computational errors.
- Developing title-matching and segmentation-correction methods.
- Editing portions of the data essay.

My personal contributions included selecting the research question, determining the scope of the project, executing code in Google Colab, inspecting computational outputs, making interpretive decisions, and developing the project's argument.

AI tool: OpenAI, ChatGPT, Fall 2026.

## Scholarly Context

- Norberg, Jakob. The Brothers Grimm and the Making of German Nationalism. Cambridge University Press, 2022.
- Zipes, Jack. The Brothers Grimm: From Enchanted Forests to the Modern World. 2nd ed., Palgrave Macmillan, 2002.
- Bottigheimer, Ruth B. Grimms' Bad Girls and Bold Boys: The Moral and Social Vision of the Tales. Yale University Press, 1987.

## Project Files

- [Final Data Essay](data-essay.qmd)
- [Final Custom Dataset](grimm_folklore_final.csv)
- [Original Custom Dataset](grimm_folklore_dataset.csv)
- [Dataset Construction Notebook](Grimm_Folklore_Dataset.ipynb)
- [Audit Notebook](Grimm_Folklore_Audit.ipynb)
- [Historical Comparison](historical_comparison.csv)
- [Dataset Creation Script](create_grimm_dataset.py)
- [Original Validation Script](validate_dataset.py)
- [Original Audit Plan](audit_plan.md)
- [Milestone 2 Reflection](reflection.md)

## Suggested Citation

Chon, Erin. "Constructing German Folklore: Cultural Identity and the Limitations of Cultural Data." IS 310: Culture as Data, University of Illinois Urbana-Champaign, 2026.
