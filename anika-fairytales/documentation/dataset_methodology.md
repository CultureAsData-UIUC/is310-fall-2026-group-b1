\# Custom Dataset Methodology and Documentation



\## 1. Dataset Overview



The `fairytale\_dataset.csv` file is a custom dataset of 62 published books connected to five fairy tales: Rapunzel, Cinderella, Baba Yaga, The Pied Piper of Hamelin, and The Wild Swans.



The purpose of the dataset is to examine how modern books reinterpret traditional fairy tales. Rather than only counting books, I collected descriptive information about their settings, character changes, protagonist agency, themes, and interpretations of the original stories.



Each row represents one book or book-length adaptation. Each record has a unique `adaptation\_id` so that individual books can be identified in the dataset and in later analysis.



The dataset was created using a Create Data from Scratch approach. I used existing websites and book records to discover books and collect information, but I made the final decisions about which records to include and how to classify and interpret them.



\## 2. Cultural Sources and Book Discovery



I used Fairytalez.com's "Top 100 Most Popular Fairy Tales" as the sampling frame for selecting the five traditional stories. The rankings recorded when I initially selected the stories were:



| Fairy tale | Initial Fairytalez rank | Number of books collected |

|---|---:|---:|

| Rapunzel | 2 | 15 |

| Cinderella | 3 | 15 |

| Baba Yaga | 20 | 12 |

| The Pied Piper of Hamelin | 79 | 10 |

| The Wild Swans | 85 | 10 |

| \*\*Total\*\* | | \*\*62\*\* |



These stories were selected to include tales with different levels of visibility within Fairytalez.com's ranking. Rapunzel and Cinderella represent highly ranked stories, Baba Yaga represents a middle-ranked story, and the Pied Piper and Wild Swans represent lower-ranked stories.



Goodreads was my primary source for discovering modern book adaptations. I mainly used Goodreads user-created lists related to fairy tales and retellings to identify potential books. I then used Goodreads book pages and other available book information to collect details such as titles, authors, publication years, and descriptions.



The `source\_url` field provides a link to the associated book record, usually its Goodreads page. These links allow readers to revisit the book information used during collection.



The original research process did not preserve a complete search log containing every Goodreads list title, search phrase, discovery date, or the order in which every book was found. Therefore, the dataset documents the selected books and their available source links, but it does not provide a complete record of every discovery step.



\## 3. Selection and Inclusion Criteria



I included published books when the available information indicated a substantial connection to one of the five selected fairy tales.



A book could qualify through its use of a recognizable plot, characters, major motifs, or a broader folklore tradition associated with the selected story. A book did not need to reproduce the original plot exactly.



I used the following general criteria:



\- The work had to be a published book.

\- It had to have a meaningful connection to one of the five selected fairy tales.

\- Its connection had to involve more than a passing reference or superficial similarity.

\- There had to be enough available information to identify the book and make a reasonable classification.



I excluded simple reprints or unchanged editions, works with only superficial references to a fairy tale, and books without a substantial connection to one of the selected stories.



The final dataset contains 62 books. The number collected for each tale reflects the scope of this research sample, not the total number of adaptations that exist.



\## 4. Dataset Fields and Definitions



The CSV contains 15 fields:



| Field | Description |

|---|---|

| `adaptation\_id` | Unique identifier assigned to each book record, such as A001. |

| `original\_tale` | The traditional fairy tale or folklore tradition associated with the book. |

| `fairytalez\_rank` | The initial Fairytalez.com Top 100 ranking associated with the selected tale. |

| `book\_title` | Title of the published book. |

| `author` | Author or authors credited for the book. |

| `publication\_year` | Year the book was published. |

| `medium` | Format of the adaptation. The records in this dataset are books. |

| `setting` | The location, time period, or fictional environment in which the adaptation takes place. |

| `character\_changes` | Description of important changes to characters compared with the traditional story or relevant folklore figure. |

| `protagonist\_agency` | Description of how the main character makes decisions, takes action, or influences events. |

| `major\_themes` | Important themes identified in the book, such as independence, identity, family, courage, or belonging. |

| `original\_message` | Interpretation of the message or themes associated with the traditional tale or folklore tradition. |

| `adapted\_message` | Interpretation of the message or themes emphasized by the modern book. |

| `source\_url` | Link to the online book record used during research. |

| `retelling\_type` | Classification describing the book's relationship to the selected fairy tale. |



\## 5. Retelling Categories



I used six categories to describe the relationship between each book and its traditional source.



| Category | Definition |

|---|---|

| Direct retelling | Retains a recognizable central plot, characters, or story structure from a specific fairy tale. |

| Loose retelling | Has an identifiable connection to a specific fairy tale but substantially changes its plot, characters, or setting. |

| Folklore-inspired | Uses a character, motif, or element from a broader folklore tradition without retelling one specific plot. |

| Multi-tale adaptation | Combines elements from multiple fairy tales or folklore traditions. |

| Continuation | Extends the events or world of an existing fairy tale rather than retelling its original story. |

| Uncertain | Available information does not provide enough evidence to confidently determine the book's relationship to the traditional story. |



These categories are interpretive rather than automatically determined by a computer program. I considered the available descriptions and the nature of the connection to the traditional tale when assigning a category.



One important distinction is that a book featuring a folklore character is not necessarily a retelling of a particular story. This distinction was especially important when classifying books connected to Baba Yaga.



\## 6. Interpretive Decisions



Several dataset fields required interpretation rather than simply copying factual information from a source.



\*\*Character changes:\*\* I described how the characters or their roles differ from the traditional tale. These descriptions focus on changes in personality, background, relationships, abilities, or narrative roles.



\*\*Protagonist agency:\*\* I considered whether the protagonist actively makes decisions and influences the events of the story or whether events mainly happen to the character. The field uses descriptive prose rather than a consistently applied numerical measurement. Words such as "High" and "Moderate" appear in some records, but these should not be treated as a fully standardized scale.



\*\*Major themes:\*\* I identified themes based on the available descriptions and my interpretation of the book's central conflicts and character development. Theme labels are descriptive text rather than a fixed controlled vocabulary. Similar ideas may therefore appear under different wording.



\*\*Original and adapted messages:\*\* I compared the lessons or ideas associated with the traditional tale and the interpretation emphasized by the modern book. These fields represent my interpretations, not definitive statements about what every version of a tale means.



These decisions involve subjectivity. Different researchers could interpret the same book differently, particularly when deciding whether a work is a direct retelling, loose retelling, or folklore-inspired adaptation.



The dataset does not contain a separate evidence-excerpt field for every interpretive decision. The `source\_url` field provides a path back to the associated book record, but it does not preserve every description, quotation, or piece of evidence used during annotation. This limits how precisely another researcher can reconstruct each individual coding decision.



\## 7. Special Consideration: Baba Yaga



Baba Yaga presents a different classification challenge from stories such as Cinderella and Rapunzel.



Baba Yaga is a recurring figure in Slavic folklore rather than a character associated with only one fixed plot. Stories involving Baba Yaga can use her as an antagonist, a powerful supernatural figure, a helper, or a character who tests other people.



For this reason, a modern book featuring Baba Yaga does not necessarily retell one specific Baba Yaga story. Several books in the dataset are classified as folklore-inspired because they draw on the character or broader folklore tradition while creating a different narrative.



This distinction is important when comparing Baba Yaga with fairy tales that have more recognizable individual plots.



\## 8. Computational Methods



I used Python and pandas to organize, inspect, and analyze the CSV dataset. I used matplotlib to produce visualizations.



The computational work includes:



\- Counting the number of books associated with each fairy tale.

\- Grouping books by retelling type.

\- Comparing retelling categories across the five tales.

\- Summarizing available publication years.

\- Identifying recurring theme terms.

\- Producing tables and visualizations.



The analysis script also uses text processing to separate theme phrases at commas, semicolons, and vertical bars. This is a basic descriptive method, not an automated interpretation of what a book means. Similar themes written with different words may be counted separately.



The scripts and generated outputs are stored in the project repository. The main dataset is `data/fairytale\_dataset.csv`, and the analysis code is located in `scripts/`.



\## 9. Limitations



This dataset has several limitations.



First, the sample is based on five stories selected from Fairytalez.com's Top 100 ranking. The ranking represents the website's audience and should not be treated as a complete measurement of worldwide popularity or cultural significance.



Second, Goodreads was the main discovery source. Goodreads lists and book records reflect the books and information available on that platform. Books that were difficult to discover through these sources may be underrepresented.



Third, the 62 books are a selected sample rather than an exhaustive collection of all published adaptations. The number of records for each tale should not be interpreted as the total number of adaptations available.



Fourth, available book descriptions do not always provide enough information to determine exactly how a book changes its source material. Some classifications are therefore uncertain.



Fifth, the interpretive fields are subjective. Another researcher might identify different themes, evaluate protagonist agency differently, or assign a different retelling category.



Finally, Baba Yaga and other folklore traditions do not always have one stable original version. Treating a broad folklore tradition as if it had one definitive source text can oversimplify its history.



These limitations mean that the dataset is best understood as a documented sample for comparing selected modern adaptations, not as a complete representation of fairy-tale publishing or cultural transmission.



\## 10. Reuse Conditions



Other researchers may use this dataset as a starting point for studying modern fairy-tale adaptations, comparing retelling categories, or examining how stories change across different books.



For responsible reuse:



\- Preserve the `adaptation\_id` values when referring to existing records.

\- Cite this project and the original source links when using the book information.

\- Do not treat the sample as a complete list of all adaptations.

\- Do not interpret Fairytalez rankings as universal measures of popularity.

\- Treat interpretive fields as qualitative annotations rather than objective facts.

\- Verify book information and classifications before extending or republishing the dataset.

\- Document any new records, corrections, or changes to the classification system.



The dataset can be expanded by adding more tales, books, source information, and evidence notes. Future versions would benefit from recording the exact discovery list or search route for each book and preserving concise evidence for interpretive decisions.





