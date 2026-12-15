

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
