# Lab notes
## A diary of changes and project progress.
---
### Thursday 17/12
**Goal**: Refining the argument and setting up my repository. 

**Result**: 
1) **Argument**: With the digital edition, i want to show the collection of Paviljoen Welgelegen as a unit, and as a legitimate predecessor of the collection in the Rijksmuseum in Amsterdam. What can one still find from this collection of Contemporary 19th century Art in the collection today? Thanks to the thoroughly documented open-data from the Rijksmuseum, the 1880 museum catalogue can be enriched with known data. This will also highlight the things that are no longer visible - either phisically in the museum's collection, or in the data from the Rijksmuseum. 

    The edition will display the catalogue, transcribed descriptions of certain artworks (SELECTION TO BE REFINED) and links to the metadata in the Rijksmuseum site.

   ***Why the transcriptions*?** First, they describe the artworks extensively. Making them searchable (transcribed etc?) will allow for studying the eye of a 19tht century institute of arts. Second, they can be an addition to the visual information the Rijksmuseum site provides of paintings with missing images online - a textual way of "seeing" the paintings.

2) **Repository and files**: The repository "welgelegen-1880" was created with the Just-the-Docs template. I followed the tutorial for that (see class 3). The Edition and all it's files will be stored under documents/github/welgelegen-1880 (the exact path is: **/Users/ellenderidder/Documents/github/welgelegen-1880** ). In welgelegen-1880, the folders "assets", "data" and "edition" were added. In "data", i added the source i will be editing (the catalogue), a file called "beschrijvingen.pdf" and another file "catalog.xlsx" that contains metadata from the catalog, without the descriptions. Git pushing worked normally, everything is updated. 

> ***NEEDS ATTENTION:***
> - SELECTION: Which paintings' descriptions will be transcribed and annotated? Why?
> - SELECTION: Will I be linking ALL the paintings in the catalogue? (183) -> one might argue 'yes', since i want to reconstruct a collection...
------
### Saturday 19/12
- **Goal**: Cleaning the catalog data (fixing mistakes), getting Rijksmuseum data on the paintings to see what survives from the catalog today. 
    - Is the painting present, 
    - where is it stored (URL)
    - what do we know about it, and has this changed?

    This will steer the selection process for which descriptions i will be transcribing. This is because I am thinking of mainly transcribing the artworks that are not as "visible" in the current collection anymore - wether they are no longer included in it, contain no image on the website, or have different metadata.
    
- **Result**:
    1) **Environment**: I first used the environment "edition" (Python 3.12) we started in the last class, and placed generally necessary packages in requirements.txt (based on packages we used throughout the class, summarized by AI). 

    2) **Cleaning**: I exported catalog.xlsx to catalog.csv. Corrections are made in the notebook, so catalog.csv itself stays unchanged: a missing link (CID 10), two wrong links (CID 50, 62) and an extra note (CID 128).

    3) **Matching**: I compared my URLs with the Rijksmuseum collection dataset of 2020. 137 of the 183 works matched and had corresponding URLs, and therefore exist in both the Catalog and the current Collection. 37 have a newer type of link that is not in that export, and 9 have no link. A match only proves that the link exists, not that it is the right painting (CID 50 first matched a wrong work). I checked these manually later on and corrected the URLs where needed.

    4) **Fetching**: Using AI, I wrote a script that retreives the museum's current data for the 174 works with a link (19/12/2026). 132 have an image, 42 do not.

    5) **Checking**: Checked 10 works by hand (5 that I was doubtful about, 5 random). Result: the fetching worked as hoped and has correctly combined current data with the data from the 1880 catalogue.

    6) **Comparing 1880 and today**: I closely looked at the full csv and compared the information. Many of the artworks' metadata differ between the 1880 and 2020 collections. With the help of AI, I noted a small number of artworks of which the new information made a significant difference. These are 8 works where the museum contradicts the catalogue: a different place (CID's 18, 42, 47, 169), subject (78) or maker (9, 17, 77) were noted.

    7) **Selection**: not found (9) + no image (42) + changed (8) = 56 works, because 3 are in two groups. This should be a workeable amount of artworks for the edition, in which the descriptions will substitute for a lack of (visual) information in the Rijksmuseum collection.

    **AI use**: Claude supported many elements in the code writing where I was unsure how to implement filterings, create new dataframes etc... It also wrote the matching and fetching scripts, checked links and files and proposed the list of 8 changed works, based on my own highlights. I read and checked all of the output with the original files, no problems were noted. 


> ***NEEDS ATTENTION:***
> - SELECTION: I should organize the 56 works by priority. Maybe capping off to 50 would be more realistic with the time we have, which 6 I will be scrapping needs more thought.
> 
> 
----
### Saturday 26/12
- **Goal**: Selecting the images from the catalogue (JPEG, one file per page), first OCR output saved (using Transkribus) and a first couple of ground truth checks.

- **Result**: 
    - **Converting images (pdf to jpg)**: The selection of images in the pdf needed to be converted to jpg format for further transcription. I tried to do this via my pdf editor, but this failed. I looked in the course material of week 2 to see if we had seen any python strategies to do that, and we did not. I don't trust conversion websites, so I asked AI (Claude) for help. It converted the images for me and saved them in a new folder within the data folder: welgelegen-1880\data\images.
    - Decided to start with the **transcription of the selection, partially**. This way I can try out how fast the process of HTR and correcting the transcriptions is, before I take on too much to finish before the end of the project. I landed on 23 images to try and process today (about half of the selection).
    - **HTR**: Since the entire selection will take too many credits on Transkribus, I am working with eScriptorium for the project. Searched Zenodo for an appropriate model for printed, 19th century text and landed on CATMuS-print[Large], by Simon Gabay and Clérice Thibault (see https://doi.org/10.5281/zenodo.10592716). I then used the segmentation analysis on the 23 images, and after that followed the transcription with CATMuS. The output was saved, unchanged, to the project folder under data\pages_htr. The file names were adjusted to include "_htr", to signify that these are the result of the automatic transcription. These will not be edited further on. 
        - One **correction for image p017.jpg**: A line without any text zone was included in the xml file. I re-ran the segmentation and transcription on this page so all text would be recognized. I then added the correct xml-file to the folder data\pages_htr.
    - **HTR Correction**: I started correcting the 23 pages of automatic HTR in eScriptorium, to establish ground truths. After a quick check with AI, I seem to still have missed some details that I will have to correct further. This will have to wait until another day.
        - I corrected whole pages, also the parts that are not in my selection. This takes a little longer, but it helps me to work in a detailed way.
        - Some pages contain handwritten notes in the margin (p. 73 and 122). I transcribed these as well.
        - The current version, still in progress, was saved to the folder data\pages.
    - **Layout**: I brainstormed about what a user should be able to do in the edition: view the whole collection as a gallery wall, and view the catalogue, with a difference between artworks that are present or absent in the Rijksmuseum today.
    - **Planning**: I decided to transcribe all 56 works of the selection. My planning was adjusted to this with the help of AI.

> ***NEEDS ATTENTION:***
> - Finish correcting the 23 pages of HTR
----
### Wednesday 30/12
- **Goal**: Continue with HTR and correcting the output. For the first 23 pages I transcribed the entire page, but to save time on the other pages I will only be using the parts that contain the text I need for the selection. This means only selecting that text to execute the HTR. Last, I will calculate the CER for the transcribed and corrected pages/fragments.

    - For the HTR corrections, these are the rules I apply: 
        - Small capitals become lowercased
        - Artist's names as title of their subsection become capitals, as printed
        - Titles of artworks become capitals, as printed
        - Hyphenation in the text change from "¬" to "-"
        - Handwritten notes get their own lines
        - Any and all misprints or spelling mistakes will be written as printed
        - The first 23 pages were corrected in full, as a sample for the CER. On the other 47 pages, only the selected works will be transcribed and corrected due to time constraints.

- **Result**: I now have correct versions of 23 full pages from the catalog. The other 47 pages of the selection are segmented (only the selected artworks, not the whole pages) and subjected to HTR. These are saved in pages_htr, which now contains 70 pages of HTR, describing the 56 selected artworks from the catalog. The pages folder now contains 70 pages of HTR-recognized and corrected transcriptions.