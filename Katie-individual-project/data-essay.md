---
title: "The Story that Launched a Thousand Covers"
subtitle: "Investigations into the Covers of the Iliad and Odyssey"
author: "Katherine Hsieh"
date: "2026-12-18"
group: "B1"
format:
  html:
    toc: true
    code-fold: true[KH1.1]
---


## Introduction[KH2.1]

In this dataset I took the Iliad and the Odyssey and viewed how their interpretations have shifted in the way they present themselves: their covers. I wanted to ask questions regarding how those covers have changed and what may have influenced them. I also parsed through the Open Library dataset because I wanted to compare the copies that I was able to find to the copies that they have. I obtained a lot of my data through Amazon and an ISBN website and wanted to compare how the different versions popped up for both the search engines. As a Western society we put a lot of emphasis on the culture capital of the Greek and Roman empire. However, as we put more emphasis on its importance not only do we have to ask why we are so drawn to it, we must ask how we are interpreting it. This is why this dataset has cultural importance; it investigates how we are representing works that we put important culture meaning to. 

## Creating the Custom Dataset[KH3.1]

For my custom dataset I curated a list of Iliad and Odyssey editions that recorded various metadata. The data I collected shifted from raw data to a working representation as I started pulling out the specific data that I needed. From there, it started embodying the literature I was viewing and became my own based on my exclusion criteria of combination copies of the Iliad and Odyssey, graphic novels, or heavily illustrated editions. From there it became a structured record as I sorted datapoints into column regarding on book for later use and to make it easier to view per book.

For my structured data I have included the fields “title”,
Translator”, "cover_image, "publication_year”, "translation_publish_year”,
"publishing_company”, "isbn_13", "cover_type", "source", "theme", and "observations". The full detailing behind these choices can be found under the custom-dataset data-info.md file, though some can benefit from additional elaboration. I included the Translator field because they have the difficult job of converting ancient language into a modern one. Having multiple translations for a work like this is essential and hard work because “transmission of the ancient texts over the course of time can suffer from deterioration of the sources, miscopying, editing, etc.” (Vijunas, 11). Having a cover that draws people in could make tackling these translations less intimidating. The Translation Publication Year helps to contextualize how long the translation has been available and used leading to another layer of cultural importance and shifts over time. Translations from 1611 by Geroge Chapman were still used in 1998 and 2003 with distinctly changed covers. 

The Publishing Company was an important aspect because I wanted to see if there were any trends among publishing companies or consistencies between their covers. Especially since there have been trends among “publishing houses to create graphics, according to the different genres of books, which made them easier to identify and an advantage for reader” (Rolo, 88). Many of the Penguin Classic covers have consistencies between their Iliad and Odyssey covers evoking a sense of a series between the two. Covers have also evolved to be more aesthetically pleasing resulting in even newer Penguin editions.

There were a couple objects that I decided were better to exclude. Again, I wanted to look at the Iliad and Odyssey individually, so I excluded copies that combined the two. I also wanted to include any information about the Illustrator of the cover page, as some of the special edition form the Chicago University Press did specify this, but that proved a difficult field to fill and many more of the spaces would have been null for other publishing companies. Also, when it came to using other or older pieces of art then the category would need to shift to cover design.

The code was useful to help me view the data and structure it in a digestible way. Through using a Jupyter notebook, Pandas, and Altair I was also able to create graphs of the data that made it easier to see and identify patterns throughout. Though when inputting data, it could be hard to identify certain books. Without the utilization of the notebook, it would have been very difficult to view the covers. Some of my own uncertainties when it came to coding also made it difficult to view.

Here are some of the chief patterns that I found interesting when looking back on my dataset:

-	Yellow Covers: I did see a trend of yellow covers in the more recent years. The covers tended to have a strong yellow background with a symbol or depiction on top. I found this very interesting because there was another trend among Italian Crime novels in elevated use of yellow found by Antonioli (2025). So, I wonder if this color trend has to do with creating more eye catching and jarring covers to make consumers stop to view them
-	Basic Covers: Very old covers and very new covers seem to have a trend of less catchy artwork or a more simplified cover. I believe this trend might be related to the slow transition into eBooks because there is a less focus on the selling point of book covers.
-	Covers with Older Artwork: Many covers that depicted some sort of artwork (whether that be a fresco, vase, or other work of ancient art) most of the art was not necessarily related to the story. One cover of the Odyssey has a depiction of Heracles fighting Nereus which is not even relevant. There is also the much older Minoan art on the cover of Emily Wilson’s Translation of the Odyssey

Lastly, my sourcing for this work is documented throughout the project. For basic information concerning ISBN, translators, and release years were found on an ISBN website, Amazon, and Goodreads. All that information was documented under the ‘Source’ field. The only field that did not draw from this was the Translation Publication years that was all found on a Wikipedia page outlining the different translators. 

To view this over time, you can go look at the Covers Gallery HTML Page to see the Altair graphs depicting these shifts.

## Auditing Existing Culture as Data[KH4.1]

The data that I chose to Audit was from the Open Library APIs. The Open Library was made to collect all books ever published and list their metadata for users. It can also be edited by any users so they could add books that they do not see mentioned. Software developers can volunteer to help clean the metadata that is offered by those who are adding things in. It is maintained by the Internet Archive as a non-profit organization and a team of developers. They receive money and grants from the California State Library as well.

By querying this dataset, I was hoping to get results structured like the way of my own dataset. I wanted to see the cover images in comparison to the date that they were published. This involved using python to go through the Open Library APIs and specifically querying for those about the Iliad and the Odyssey. From there the data was dumped into a JSON file that was passed through a Jupyter notebook and Altair to get the resulting graph. A lot of the methods and API structure were thought through by me; however, a lot of the resulting code was constructed by my professor Zoe LeBlanc. 

The data revealed many interesting aspects. In the earlier copies lot of the ‘covers’ I could see were more akin to title pages instead and did not have. Many ranging from the L’Odyssee d’Homere from 1756 to the Ilias 1853 used similar fonts even if they were in vastly different languages. I also was able to see a lot more of the older editions without much artwork on the cover because people were able to submit editions that might not even be in print anymore. The dataset also had many tangential books, fragment books, or comic/illustrated versions. Many of the more modern covers I found in my own research I could not find in this one.

A reason for some of the nulls could be that these entries are made by very many people. This dataset is unlikely to have been cleaned, and it can be hard for all the developers to sort through. This system also prides itself on having books both in and out of print which could result in some fields just being missing. Overall, while this data is interesting, it was much harder to query to get the information that I wanted. 

## What the Datasets Reveal Together[KH5.1]

Since my dataset is specifically geared to the Iliad and Odyssey, I have several fields that provide more clarity to the dataset. My ‘Translator’ and ‘Translation Publish Year’ let me do a lot more work with timing versus covers. The data audit I completed does not have this same flexibility as many of their titles were inputted by different parties who gave different information. In that respect, my dataset is a more accurate cultural representation. However, the Open Library dataset has so many more covers than I could hope to have because they have the resources of all their users. 

The audit did not drastically change my own, though it made me thankful for my own documentation of specific details such as ISBN number, many books on Open Library did not have this. I think you can compare these for some trends, but they should not necessarily be combined since a lot of the metadata varies between the two especially when it comes to translations. However, it was still fun to look at them side by side because I was able to see older cover trends and when the emphasis switched from main title page to cover of the book.

## Limits, Ethics, and Uncertainty[KH6.1]

There still is a degree of uncertainty from both my data set and the one that has been audited. Again, in the audit a lot of data remains ambiguous and inaccessible since it is difficult to tell the accuracy of their data or where it came from. My own data has its own faults due to where I got the information from and whether it is completely accurate. With the classifications in the themes and observation categories, there could be some things that I have deemed important that another digital humanist may not think. I could have also missed the relevance of some covers to the story or even some general publishing information. 
No AI tools were used by me during this project. 

## Conclusion[KH7.1]
This dataset, while made with a question in mind, was mostly built out of curiosity on how data might change over time. I’m sure the longer I spend looking at this data the more details and small shifts I could find. However, I think the most important things to take away are that the covers have shifted. As you get more modern there is a shocking trend to more basic covers, as well as the art used on the covers is not entirely relevant to the book itself. It is also fun to track the motifs such as use of boats in the Odyssey or the use of soldier on the Iliad covers. From this I hope readers can find not only a cover or two they enjoy but start to think about how the way we present our interpretations on covers and novels says what we think as a society. Whether that be a trend to basic, less expensive covers or art we don’t fully understand other than the fact that it looks old. I hope the next time viewers pick up an edition of the Iliad or Odyssey they think about why they were drawn to the cover.  

## Reproducibility and Reuse

- **Group repository:** [is310-fall-2026-group-b1](https://github.com/)
- **Custom dataset:** [custom-dataset](https://github.com/)
- **Notebook and code:** [eda-thousand-covers.ipynb] (https://github.com/)
- **Documentation:** [data-info.md](https://github.com/)
- **License and reuse conditions:** Reuse of this repository is specified in the main part of the GitHub. Look to the Open Library API for reproduction and use of their work
- **Suggested citation:** Hsieh, Katherine. “The Story that Launched a Thousand Covers: Looking at the Iliad and Odyssey Through time by using their Covers.” IS 310: Culture as Data, University of Illinois Urbana-Champaign, 2026.

## Works Cited[KH8.1]
Antonioli, Julia Emma Maria. "Judging books by their covers: predicting success through visual analysis of book covers on Goodreads: predicting genre-specific book popularity through cover and review sentiments." (2025).

Rolo, Elisabete. "Book Covers as Gateways to Literature." International Conference on Applied Human Factors and Ergonomics. Cham: Springer International Publishing, 2021.

Vijūnas, Aurelijus. "Translating Ancient Texts into Modern Standardized Languages: Some Considerations." The National Library of Latvia. Riga (2015).
