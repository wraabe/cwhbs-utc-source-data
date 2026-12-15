# cwhbs-utc-source-data

This repository supplies source data for the edition *Uncle Tom's Cabin; or Life among the Lowly* (*UTC*) by Harriet Beecher Stowe, vol. 1 in *The Collected Works of Harriet Beecher Stowe* (*CWHBS*, 2027), edited by Wesley Raabe and published by Oxford University Press.

On the Oxford University Press catalog, see [https://global.oup.com/academic/product/the-collected-works-of-harriet-beecher-stowe-volume-i-9780198915157](https://global.oup.com/academic/product/the-collected-works-of-harriet-beecher-stowe-volume-i-9780198915157).

The data is divided into seven categories:

1. Source Documents - Plain Text Transcriptions
2. Source Documents - XML-Encoded Texts for Collation
3. Jupyter Notebooks - with TXT and PDF Output of CollateX Data
4. Hyphenated Compounds and Unreported Errors in N-E and Reprint Editions
5. Citation Data - Zotero RDF and BibLaTeX
6. UTC Copies Transcribed Collated and Consulted - and Digital Reference Copies
7. Other Materials

Each category of data is described briefly below, at conclusion of which potential uses are also suggested.

## Source Documents - Plain-Text Transcriptions (Folder: 01_Sources_Plain_Text_Transcriptions)

The six categories of transcription (sorted alphabetically by title) are designated by the edition description, the newspaper that published the serial, or as the MS:
 
1. Houghton Osgood New 1879
2. Jewett 1st Edition, 2 vols. 1852
3. Jewett Million Edition 1852_3
4. Jewett Illustrated Edition 1852_3
4. Manuscript Fragments
5. National Era Serial 1851-52

Each category has subcategories:

 - Copy Designation, with Uncorrected Transcription
 - Copy Designation, with Corrected Transcription
 - Ideal Copy for Conversion to XML

Note the following characteristics of the data. Transcriptions are sorted into chapter-length files, with exception of original transcription of the *National Era* serial and the *MS*. The serial was transcribed originally by installments (some serial installments have multiple chapters, and others divide chapters), but the corrected transcription is organized by chapters that correspond to the *J-2v*. The serial in particular must be adjusted so as to be suitable for digital collation comparison, with chapter 16 having a mis-placed section of text. The *MS* transcription files are named by individual *MS* leaf and are available in two forms: diplomatic transcription and fair copy. Transcriptions follow generally the recommendations of the PC-CASE application. In edition and serial text transcriptions, the texts have some minor inconsistencies on matter of line-end hyphenation, and on encoding of contractions separated by thin space.  

For fuller information on transcription source copies, see Category 6, UTC Copies Transcribed Collated and Consulted - and Digital Reference Copies. For transcription methods, consult the "Textual Introduction" in the *UTC* by Harriet Beecher Stowe, vol. 1 in the *CWHBS*. Also see the Category 7, Other Materials, within Section 4 of the *CWHBS Handbook*, which describes "Choice and Preparation of the Reading Text and Apparatus," including transcription methods (subsection 5).

Note: Leaf C in Unincorporated Authorial Manuscripts section of print volume did not become available until summer 2025. The transcription was added to the *CWHBS* edition but was not coded as a source file.

## Source Documents - XML-Encoded Texts for Collation (Folder: 02_Sources_Collation_XML-Encoded_Texts)

The plain-text transcriptions of the four editions, *Era* serial text, and the *MS* were converted to XML. Each is designated by a sigla (in *CWHBS* edition apparatus) and with an alphabetical copy designation (which orders output during collation) as follows:

 - Manuscript Fragments (*MS*, or Copy A)
 - Jewett 1st Edition, 2 vols. 1852 (*J-2v*, or Copy B)
 - National Era Serial 1851-52 (*N-Era*, or Copy C)
 - Jewett Million Edition 1852_3 (*J-M*, or Copy D)
 - Jewett Illustrated Edition 1852_3 (*J-Ill*, or Copy E)
 - Houghton Osgood New 1879 (*HO-New*, or Copy F)

The copy designation is consistent, but sigla in apparatus were altered when typesetting the *CWHBS* edition:

 - *N-Era* or *Era* (Copy B during collation) was revised to *N-E* (for print edition).
 - *HO-New* (Copy F during collation) was revised to *HO-N*.

The reason for revision of sigla is to avoid potential reader confusion. The abbreviation *N-E*, which always refers to the *Era* (1851-52) text of *UTC*, might by a reader be confused as a sigle for the "New Edition" (1879), by Houghton, Osgood and Co. On a similar rationale, to reduce reader confusion, the abbreviation *Era* in the *CWHBS* edition always refers to the newspaper title, not to the printing of *UTC* in its pages. Also, *HO-New* was shortened to *HO-N* during preparation of the *CWHBS* edition apparatus. I considered retroactively renaming source files for repository to be consistent with published edition, but I decided that preserving the original file designation and sigla is more appropriate for and adequate to archival repository purpose. 

Also, the *MS* represents only about 1.6% of Stowe's text. Therefore, most chapters do not have corresponding *MS* files. CollateX collation output of chapters that DO have corresponding *MS* pages are in two forms, with *MS* and without *MS*. The first form (with *MS*) is for reference, to support accurate cross-referencing in the "Historical Collation" section of the apparatus. The second (without *MS*) is for apparatus preparation in the *CWHBS* edition. The *MS* variants are excluded from the *Historical Collation* because most *MS* fragments are a "first draft," which served neither as the setting copy for the *Era* serial or the *J-2v* edition.

Note: Leaf C in Unincorporated Authorial Manuscripts section of print volume did not become available until summer 2025. The transcription was added to the *CWHBS* edition but was not coded as an XML file for CollateX comparison.

## Jupyter Notebooks - with TXT and PDF Output of CollateX Data (Folder: 03_Jupyter_Notebooks_for_CollateX_and_PDF_Output)

The following folders are potentially useful to editors and technologists who are interested in collating with CollateX, which is available as a Python package from the Interedition Group (https://collatex.net/about/). I modeled the installation of my original CollateX instance on the following installation and setup guidelines:

David J. Birnbaum (<djbpitt@gmail.com>, <http://www.obdurodon.org>)
Revised from Unit 5, Part 3 at
[https://github.com/ljo/collatex-tutorial/tree/master/unit5](https://github.com/ljo/collatex-tutorial/tree/master/unit5)

The Python routine (version 3.5) that called the CollateX package required an update to work properly, which I received during a consultation with Ronald H. Deckker and Leif-Jöran Olsson. Thank you to both of them. For a review of that update process, see Jupyter_Notebook_Collation_Directory, which has a subfolder labeled "Documentation". 

There are four subcategories of data, each described briefly below:

 - *CollationTests - CleanedChapters*: Documentation and sample Python routines for automated conversion of customized PC-CASE-style encoding to XML encoding that is compatible with CollateX. Please note that CollateX does not permit the last character in a line to be a space. Therefore, the last character in each sentence is instead transcribed as a tilde character. The folder includes conversion routines documentation and sample files. The numbering of sentences, and re-numbering when re-considering what should be designated a sentence, was a months-long undertaking. The automated sentence re-numbering routine makes what would be nearly impossible merely difficult. See the README.TXT file.
 - *Jupyter_Notebook_Collation_Directory*: The working directory, with Jupyter Notebooks that employ Python 3.5 and call appropriate packages and collation source files (in subfolder named "utcfiles"), which outputs to .TXT files. The .TXT files were printed as PDF from the BBEdit text editor.
 - *UTC_Collation_Output_TXT_and_PDF*: Output of collation in two file formats, with same files also inside Jupyter_Notebook_Collation_Directory. They are duplicated here for convenient reference, for benefit of researchers have no interest in reproducing collations. 
 - *UTC_XML_Chapter_Source_Files_for_Collation*: Sample input of XML-encoded texts for collation with same files as those inside Jupyter_Notebook_Collation_Directory, within "utcfiles." They are duplicated here for convenient reference, for benefit of researchers have no interest in reproducing collations. 

Note: Leaf C in Unincorporated Authorial Manuscripts section of print volume did not become available until summer 2025. The transcription was added to the *CWHBS* edition but was not coded as an XML file for CollateX comparison.

## Hyphenated Compounds and Unreported Errors in *N-E* and Reprint Editions (Folder Name: 04_Hyphenated_Compounds_Unreported_Errors_N-E_and_Reprint_Editions)

There are two different kinds of PDF reports in this category. 1) Plate Damage Errors in the Jewett 2-volume (*J-2v*) 1st Edition, 2) Probable (or obvious) errors in the *National Era* serial and reprint editions. 

Please note the following about the file designated Unreported_Plate_Damage_Jewett-2v_1st_ed_UTC.PDF. Obvious or probable errors in early printings of the  *J-2v* are not reported here because they are reported in the *CWHBS* edition, in the category "Emendations and Variants in the Base Text." Other variants that could qualify as errors, but which I have not not emended, are listed in the edition in the category "Historical Collation." 

Stage-by-stage and cumulative plate damage, after around 90,000 copies of *J-2v* were printed, is not tracked systematically in the *CWHBS* edition and is not reported anywhere. In brief, the 100s and eventually 1000s of minor variants due to plate wear were deemed less important than the time that it would take to track them systematically. For several reasons (difficulty of the task, likely lack of reader interest), I did not deem it worthwhile as part of the work for *UTC* editions. Note, however, that corrections in very late printings (1874?--78) of the *J-2v* plates are reported in the *CWHBS* Edition. These variants were newly discovered during the preparation of the *CWHBS* edition.

For all other printings, both errors designated obvious (or at least in my view highly probable to be considered errors by any attentive and informed reader) and plate damage are reported in the following sets of files:

 - Unreported_Errors_HO-N_ed_UTC.pdf
 - Unreported_Errors_Jewett-Illustrated_ed_UTC.pdf
 - Unreported_Errors_Jewett-Million_ed_UTC.pdf
 - Unreported_Errors_National-Era_UTC.pdf
 - Unreported_Plate_Damage_Jewett-2v_1st_ed_UTC.pdf

The final report in this folder is named Compounds_EOL-Hyphenation.PDF. It reports all compounds, and potentially hyphenated compounds, in all printings of *UTC* and in the *MS* fragments. 

For the rationale guiding exclusion of this data from the print apparatus of the *CWHBS* Edition, see the "Textual Introduction," with category "Silent Normalization." The basic rationale for exclusion is that it would take too many pages to print all of them (costs time to prepare, and money to print) and is of lesser interest that other evidence. 

But if your task is to check the accuracy of a quoted passage from a reprint edition on basis of the *CWHBS* apparatus, and need to know what is silenced from reported data in the print volume, you should of course consult. Why you would dig into edition source data, instead of consulting a facsimile, is beyond me. But if you do notice an obvious error in a facsimile, you can check my work to see if I reported it. You can correct the transcription on your own authority, or you can say that I in the *CWHBS* edition designated it an obvious error. Of course, we may disagree. Write your own textual introduction---or a note of protest about my practices---and I will be happy to welcome you to the small guild of scholarly editors. 

## Citation Data - Zotero RDF and BibLaTeX (Folder Name: 05_Citation_Zotero_RDF_and_BibLaTeX)

This folder contains two files:

 - UTC-Notes-Sources.bib
 - UTC-Notes-Sources.rdf

They have the same bibliographic content, but encoded to different standards. Both RDF and BibLaTeX format are suitable for import into automated bibliographical management software (Zotero, EndNote, JabRef, Mendeley, etc.). In order to reduce the number of citation entries in the print apparatus, notably for the *Oxford English Dictionary* definitions and other commonly cited reference works (see Abbreviations),  encyclopedia articles and definitions are not cited individually in the print edition. However, all are tracked in these bibliographies. However the files also includes many set-aside entries, from the entire drafting phase of the *CWHBS* edition. No attempt has been made to remove un-used bibliographical entries.

## UTC Copies Transcribed Collated and Consulted - and Digital Reference Copies (Folder Name: 06_UTC_Copies_Transcribed_Collated_Consulted_and_Reference_Copies)

A document with a catalog-level description of original and facsimile copies of *UTC*, which were transcribed, collated, or consulted during the preparation of the *CWHBS* edition. Also, when available, I supply links to digital reference copies of facsimiles of consulted editions.

 - UTC_Copies_Transcribed_Collated_Consulted_and_Reference.PDF


## Other Materials (Folder Name: 07_Other_Materials)

CWHBS_Handbook_ver_01_July_2020 (folder)

The Handbook folder reproduces the *CWHBS* Handbook that was current during the production of the *Uncle Tom's Cabin* edition, as single MS Word Document, as PDF generated from the combined file, and individual chapters (all MS Word, DOCX).  

 - CWHBS_Handbook_Secs_1-6_Jul 2020.docx
 - CWHBS_Handbook_Secs_1-6_Jul 2020.pdf
 - Section 1 Introduction 2020 Feb.docx
 - Section 2 Resources 2020 Mar.docx
 - Section 3 Theory Guiding Principles 2020 Feb.docx
 - Section 4 Prep Text Apparatus 2020 Mar.docx
 - Section 5 Preparing Volumes 2020 Mar.docx
 - Section 6 Abbreviations Glossary Tech Details 2020 Apr.docx

Sample_Chapter (folder)

See Sample_Chapter README.md. The sample chapter with source files will be embargoed for one year from volume publication, which would make the scheduled release date for LaTeX chapter source files Dec. 17, 2027. 


## Potential Uses for Edition Data

This data has several potential uses, which can be described briefly as follows. 

 - Quoting accurately from a historical editions of *UTC*
 - Using prepared transcriptions to facilitate preparation of another published edition of *UTC*
 - Developing digital sites that include multiple transcriptions of *UTC*
 - Assessing Accuracy and Consistency of Editorial Methods in the *CWHBS* Editions of *UTC*
 - Supplying access to source data for *CWHBS* Edition, especially those details from original documents which are obscured by regularization and normalization processes during edition preparation
 - Statistical analysis of transcription data across multiple editions
 - Performing studies of HBS's or her printers' and publishers' punctuation, dialect rendering, syntax, etc.
 - Undertaking a study of how scholarly editing has been performed at a particular moment in technology history.
 - Others that I am not capable of imagining even though you may be

If used in another edition or online site or research project, I request acknowledgment for my supplying accurate source transcriptions. However the corrected transcriptions (TXT or XML) should be compared against lists of Unreported Errors and Type Damage that are recorded in Section 4, Hyphenated Compounds and Unreported Errors in N-E and Reprint Editions. Also, for reprints of *J-2v,* editors should consult lists of emendations in the *CWHBS* edition, where corrections within the printing are also reported.  Please consult the category labeled Source Documents. For unfamiliar conventions in the Source Documents, consult Other Materials, *CWHBS Handbook*, Section 4 and Section 6. 

I caution, however, that as the editor and depositor for these textual records and reports, I am not able to provide training. For example, I will not be able to assist beginners, who may wish to quote other editions accurately on basis of my apparatus.  Nor, in general, can I provide ad hoc training on methods of scholarly textual editing, conventions for XML encoding, performing collations, preparing another published edition, or performing other styles of scholarly studies. 

Any one of the above activities requires substantial preparatory training. With that background, you may begin by consulting further sections of the *CWHBS Handbook,* including Section 2, 3, and 5, to reckon with the editorial policies and procedures. After you have completed preparatory training and have consulted relevant *CWHBS Handbook* sections, I am willing to attempt to provide support. However, even then, I caution that as months and years pass, my ability to do such work will diminish. Work done between 2002 and 2006, with PC-CASE, would demand several hours of experimenting for me to reproduce today. But if you have the equivalent of graduate-level or an intensive seminar editorial training and have made a serious attempt to understand the myriads of data collected here, I am willing to provide support on these materials, to best of my abilities and availability. Please contact me via university email. 





