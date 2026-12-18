---
title: "The Story that Launched a Thousand Covers"
subtitle: "Investigations into the Covers of the Iliad and Odyssey"
author: "Katherine Hsieh"
date: "2026-12-11"
group: "B1"
format:
  html:
    toc: true
    code-fold: true[KH1.1]
---


## Introduction[KH2.1]

Oral tradition has shaped the stories passed down from generations. As they get passed down, interpretations and the way they are perceived shift too. In this dataset I took the Iliad and the Odyssey and viewed how their interpretations have shifted. Namely, in the way they present themselves: their covers. I wanted to ask questions regarding how those covers have changed and what may have influenced them. I also parsed through the Open Library dataset because I wanted to compare the copies that I was able to find to the copies that they have. I obtained a lot of my data through Amazon and an ISBN website and wanted to compare how the different versions popped up for both the search engines. As a Western society we put a lot of emphasis on Western culture inevitably dating back to the culture capital of the Greek and Roman empire. However, as we put more emphasis on its importance not only do we have to ask why we are so drawn to it, we must ask how we are interpreting it. This is why this dataset has cultural importance; it investigates how we are representing works that we put important culture meaning to.

## Creating the Custom Dataset[KH3.1]

For my custom dataset I curated a list of Iliad and Odyssey editions that recorded the title, translator, cover image, publication year, translation publication year, publishing company, ISBN 13, source, theme, and observations. The majority of these records came from Amazon or an ISBN website that reported all this information. Translation publication came from a Wikipedia page listing the first times these translations were published. 

The data I collected shifted from raw data to a working representation as I started pulling out the specific data that I needed. From their it started embodying the literature I was viewing and became my own based on my exclusion criteria of combination copies of the Iliad and odyssey, graphic novels, or heavily illustrated editions. From there it became a structured record as I sorted datapoints into column regarding on book for later use and to make it easier to view per book.

For the organization of my structured data, I have decided to include a variety of quantitative and qualitative fields. First is the Title because it is important to specify whether I am going through the Iliad or the Odyssey at a glance. Next is the Translator which I've included this because there are tons of translators of both these texts. Some of them have that translations last far longer than the translator. One of the most important data points is the Cover Image which is the whole point of my project to see how these have changed over time. To go along with that, the Publication Year shows when this visualization was important. The Translation Publication Year helps to contextualize how long the translation has been available and used leading to another layer of cultural importance and shifts over time. The Publishing Company was an important aspect because I wanted to see if there were any trends among publishing companies or consistencies between their covers. Next, to make the book easier to identify I added an ISBN 13 field. The Cover Type data column was added a little bit later, as I was going through covers, I realized the same author could have different covers based between Paperback and Hardcover books. As documentation for my information, I added a Source column to show where I got the books, the covers, and basic information about each.

Later I decided that not only was looking at the basic information important but also my interpretation of it. So, then I decided to add a theme column in which I had a list of three words that I though best described the cover, to be sorted through later to create a list of 'hit words' that can be used to help classify the cover. The first word is the color that I immediately noticed, the second the most prominent image displayed, and the third whether the cover is simple or complex (whether my eyes roamed around when viewing the cover). I also included the Observations column to summarize my overall impression of each book that might not as accurately be presented in the limited number of theme words.

There were a couple objects that I decided were better to exclude. Again, I wanted to look at the Iliad and Odyssey individually, so I excluded copies that combined the two. I also wanted to include any information about the Illustrator of the cover page, but that proved a difficult field to fill and many more of the spaces would have been null.

The code was useful to help me view the data and structure it in a digestible way. Through using a Jupyter notebook, Pandas, and Altair I was also able to create graphs of the data that made it easier to see and identify patterns throughout. Though when inputting data, it could be hard to identify certain books. Without the utilization of the notebook, it would have been very difficult to view the covers. Some of my own uncertainties when it came to coding also made it difficult to view.

Here are some of the chief patterns that I found interesting when looking back on my dataset:

-	Lombardo Cover: The cover that inspired this project was based on a Stanley Lombardo cover of the Iliad which depicted soldiers storming the shores of Normandy. I thought this was an interesting depiction meant to evoke an odd sense of nationalism through the cover. 
-	Yellow Covers: I did see a trend of yellow covers in the more recent years. The covers tended to have a strong yellow background with a symbol or depiction on top.
-	Basic Covers: Very old covers and very new covers seem to have a trend of less catchy artwork or a more simplified cover. I believe this trend might be related to the slow transition into eBooks because there is a less focus on the selling point of book covers.
-	Covers with Older Artwork: Many covers that depicted some sort of artwork (whether that be a fresco, vase, or other work of ancient art) most of the art was not necessarily related to the story. One cover of the Odyssey has a depiction of Heracles fighting Nereus which is not even relevant. There is also the much older Minoan art on the cover of Emily Wilson’s Translation of the Odyssey

## Auditing Existing Culture as Data[KH4.1]



## What the Datasets Reveal Together[KH5.1]



## Limits, Ethics, and Uncertainty[KH6.1]



## Conclusion[KH7.1]


## Reproducibility and Reuse

- **Group repository:** [Repository name](https://github.com/)
- **Custom dataset:** [Dataset filename or folder](https://github.com/)
- **Notebook and code:** [Notebook or code folder](https://github.com/)
- **Documentation:** [README or data dictionary](https://github.com/)
- **License and reuse conditions:** Replace this text with the relevant license and any ethical or practical limits on reuse.
- **Suggested citation:** Replace this text with a citation for your dataset and essay.

## Works Cited[K

