
For documentation on how the Collation Process works, see the intro to Jupyter Notebook (.ipynb) files, which I copy below.

=========
Begin Jupyter Notebook Documentation
=========

Based on: 
David J. Birnbaum (<djbpitt@gmail.com>, <http://www.obdurodon.org>)
Revised from Unit 5, Part 3 at
[https://github.com/ljo/collatex-tutorial/tree/master/unit5](https://github.com/ljo/collatex-tutorial/tree/master/unit5)

Before Collating:

 * Using clean-for-collate.py, rem paragraphs, notes, column breaks, and page breaks, and fix asterisks and vertical space and space before end sentence

From example of *Partonopeus de Blois*

Alterations needed to complete the collation with UTC (prose) versus Partonopeus (verse)

 * Must match (id) value on s instead of l
 * The s value in TEI-compatible file is encoded as @n, here as @id
 * No alternate sorting needed, i.e., split ID, so just neutered routine
 * Did Output in sets of 10: 1-10, 11-20, 21-30 and appended. Must revise each chpater
 * All sentences closed with ~ rather than space [ ] before closing tag. 


Future troubleshooting/revision:

* Rename file to collate_ch2, collate_ch03, etc.
* Will not match on l anymore, so need to do those separately (had trouble with doing both l and s)


Workflow:

* Must analyze matches in file-compare of collation XML (especially on italics and small caps)
* Must sort substantive variants from historical collation
* Must put annotation somewhere
* Must develop regex routines to prepare notes of different types
* Chapter title, 0, must be done separately (and noted)

July 2022 Update (thanks to consult, with Ronald H. Dekker and Leif-Jöran Olsson):

* 1) Add:    `collation = Collation.create_from_dict(json_input)` Note: Add (Required), or Broken.
* 2) For each: `collationJSON = collate_pretokenized_json(json_input,output='json')` Note: Broken.
* Change to: `collationJSON = collate(collation,output='json')`  Note: Fixed.
* 3) For each: `collationJSON = collate_pretokenized_json(json_input,output='json')` Note: Broken.
* Change to: `collationJSON = collate(collation,output='json')`  Note: Fixed.
* `segmentation=False` for `HTML2` (because color-coded)
* `segmentation=True` for `collationTextVert` (variants easier to detect in print output)
* `segmentation=True` for `collationTextHoriz` (variants easier to detect in print output)

July 2022 Update (other clean-up):

* For each: `os.listdir('utcfiles')`
* Change to:   `os.listdir('utcfiles/ch**')` Change ** to chapter number. Why? No more moving files around.
* For MS chapters, do twice (see file names, 'ch01_wMS.txt' and 'ch01_noMS.txt')
* rem `fh.write(sHoriz)` because no added value for print processing.

=========
End Jupyter Notebook Documentation
=========


Collation Source files are located at:

Google Drive/UTC_Project/CollationTests/utcfilescollateXcleaned_chapters

See end of doc on source for transcribe/proof source files:

Note: An alternate version of collation source files is at  ../utcfilescollateXcleaned_installments, but this set has not been normalized/back-corrected during collation process. 

Within CollationTests, Python Routines and their Purpose:
 - Note: To run Python routine from command line, type ``python [routine_name.py]". 
 - Within CollationTests, convert-to-collatex.py (ipnynb source) and regex4collatex.py provide primary routines for converting plain-text formatted source files to collateX-compatible encoding with significant variants but excluding minor variants (not line breaks, hyphens, ligatures, etc..).
 - Within CollationTests, RenumberCleanedSentences.py (ipynb source) and regex4collatexRenumberParasSentences.py: Renumbers selected files after paragraphs, sentences, or line division is altered, to resynchronize numbering. (check with FileMerge)
 - Result of these two routines moved to  utcfilescollateXcleaned_chapters and utcfilescollateXcleaned_installments




Basic qualities of Collation Source Files at /CollationTests/utcfilescollateXcleaned_chapters
 - Paragraphs and sentences in all versions are synchronized.
 - Paragraphs, verse line groups, and chapter heads are numbered
 - Sentences are on single lines, for FileMerge comparison
 - End-of-line hyphenation (not compounds) are suppressed
 - Thin space in contractions suppressed
 - Accents and digraphs in Unicode
 - Quotation marks in Unicode
 - Ligatures suppressed
 - For complete details, see  /CollationTests/ObservationsPrinciples/PrepareforCollationNotes and names of REGEX routines within regex4collatexRenumberParasSentences.py

Source files from /CollationTests/utcfilescollateXcleaned_chapters are moved to EditionPrep/Collation

There, the files are subjected to two process:
 - Place in Collate/utcfiles_Pre-Processing-Templates-ChapText.
 - Copy text files plain Collate/secondary-clean-for-collate folder
 - Run Secondary Clean for Collation, secondary-clean-for-collate.py (ipnyb source) calls regexSecondaryCleanforcollate.py (ipnyb source) to do the following:
   - REM page number
   - REM column number
   - REM vertical space {#}
   - REM NoteOpen and NoteClose
   - REM Rendition
   - REM milestone
   - suppress paragraph and line group numbers (2nd may need to be added)
   - Replace space before sentence end with tilde
   - Asterisk to Unicode
 - After secondary clean is complete, more files to utcfiles and inside XML chapter shells, and confirm well-formedness with oXygen.

To convert cleaned chapters into XML-compatible collation files, using shells:


To Collate:
 - Create a new chapter file for collation chapter files, named like new chapter.
 - Delete contents of renamed chapter file. Note: Because collation routine appends, typically clear contents before running collation again. During testing for collation problems, may allow to grow. But once routine will go sucessfully through entire chapter, then clear contents before final all-sentence run.  
 - Duplicate Collation_Uncle_Toms_Cabin_ch?.ipnyb from within notebook server. (Note: choose earlier one with approximately same number of sentences)
 - Rename file for chapter and then close and shut down newly created Collation_Uncle_Toms_Cabin_ch?.ipnyb from within notebook server.
 - Using plain-text edition, alter Collation_Uncle_Toms_Cabin_ch?.ipnyb by find-replace all the collation_ch??.txt calls to new chapter number. Make sentence number sets match new chapter file. Notice number: 0-10, 10-20, 20-30.
 - Test runs of Collation_Uncle_Toms_Cabin_ch?.ipnyb until complete successfully. 



Transcribe/Proof Source Files:
 - Location: ../UTC Transcribe and Proof/All_Ideal_Copies/Processing/renumber_sentences/SentenceRenumber
 - Text should not be altered without checking multiple original documents, as these have encoded within them major variants, normalized. 
 -Encoding (i.e., sentence or paragraph numbering) may be updated when mismatch identified during collation
 - Sentences and paragraphs are numbered with "n" attribute

UTC Edition_Pre is not source files. The are searchable full-text transcriptiosn derived from SentenceRenumber, with approximately same authority as /UTC Transcribe and Proof/All_Ideal_Copies/Processing/renumber_sentences/SentenceRenumber, but sentences not renumbered during collation (may be off, for example, in chapter 17)
 - Sentence and paragraphs are numbered with 'id" attribute. 



Also see Campbell Garth memo, copied to "misc early attempts and documentation"
