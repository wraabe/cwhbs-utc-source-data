
# coding: utf-8

# In[ ]:

# Multi-Line Replacement routines



# In[ ]:

# see storage copy of regex4collatex for pre-para and page number

def NumberParas(text):
    returnstring = ''
    for i, para in enumerate(text.split('p id="####"')):
        if i:
            returnstring = returnstring + 'p id="%d"%s' % (i-1,para)
        else:
            returnstring = para
    return returnstring

def NumberSentences(text):
    returnstring = ''
    for i, sentence in enumerate(text.split('s id="#####"')):
        if i:
            returnstring = returnstring + 's id="%d"%s' % (i-1,sentence)
        else:
            returnstring = sentence
    return returnstring


# In[ ]:

''' 2.  Paragraphs: Tag paragraphs. 
To Number in separate routine. Note that Para and LG get 4 ####. 
Sentence and L get 5 ##### '''

def ParaTagOpen(text):
    import re
    return re.sub(r'(   )', r'<p id={}####{}><s id={}#####{}>', text)


def ParaTagClose(text):
    import re
    return re.sub(r'({l)', r' </s></p>', text)


# In[ ]:




# In[ ]:

''' 2.  Significant hyphens as compounds, with space after second word or 2-part punct.'''

def LineBreakCompoundSpace(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,})(=)\n([`a-zA-Z%;\'\\,]{2,}[.,:;?!"]{0,2} )', r'\1\2-\4', text)

def LineBreakCompoundPunct(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,})(=)\n([`a-zA-Z%;\'\\,]{2,}[;,_]{2})', r'\1\2-\4', text)


# In[ ]:

''' 2.  Insignificant breaks (space between words, including followed by punctuation) removed.'''

def LineBreakInsig(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}[.,;:"?!]{0,2})\n([`a-zA-Z%;\'\\,]{2,}[.,:;?!"\\]{0,2} )', r'\1\2 \3', text)

def LineBreakInsigOneLetterWordaI(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}[.,;:"?!]{0,2})\n([aI]{1,} )', r'\1\2 \3', text)

def LineBreakInsigHyphenPrecedingWord(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z\'\\,]{1,}\-[a-zA-Z\']{1,}[.,;:"?!]{0,2})\n([`a-zA-Z%;\'\\,]{2,}[.,:;?!"]{0,2} )', r'\1\2 \3', text)

def LineBreakInsigHyphenFollowingWord(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}[.,;:"?!]{0,2})\n([a-zA-Z\'\\,]{1,}\-[a-zA-Z\']{1,}[.,;:"?!]{0,2} )', r'\1\2 \3', text)




# In[ ]:

''' 2.  Insignificant breaks before paragraph break.'''

def LineBreakInsigEndPara(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}[.,:_]{0,2})\n([`a-zA-Z%;\'\\,]{1,}[.,:;?!"]{0,2}{l)', r'\1\2 \3', text)


# In[ ]:

'''2. # - EOL breaks to non-spaces for em dashes at end of line if between words or after commas '''

def LineBreakEmDashBefore(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}\!*\?*;*,*_)\%\n([`a-zA-Z%;\'\\,]{2,}[.,:;?!"]{0,2} )', r'\1\2\3', text)


# In[ ]:

'''2. # - EOL breaks to non-spaces for em dashes at start of line if between words or after commas '''

def LineBreakEmDashAfter(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,}\!*\?*;*,*)\%\n(_[`a-zA-Z%;\'\\,]{2,}[.,:;?!"]{0,2} )', r'\1\2\3', text)
                          


# In[ ]:

''' 2.  Insignificant end-of-line (EOL) hyphens removed.'''

def EOLHyphenInsig(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\'\\,]{1,})\-\n([`a-zA-Z%;\'\\,]{2,}[.,:;?!"]{0,2} )', r'\1\2\3', text)


# In[ ]:

''' 2.  Insig EOL hyphen with sig hyphen in preceding or following word'''

def EOLHyphenInsigWithSigHyphenPreceding(text): 
    import re
    return re.sub(r'(-)([a-zA-Z%;\'\\,]{1,})\-\n([`a-zA-Z%;\'\\,]{2,}[\-.,:;?!"]{0,2} )', r'\1\2\3', text)

def EOLHyphenInsigWithSigHyphenFollowing(text): 
    import re
    return re.sub(r'( )([a-zA-Z%;\'\\]{1,}[.,;:"?!]{0,2})\-\n([`a-zA-Z%;\\]{2,}-)', r'\1\2\3', text)
                    


# In[ ]:

''' 2.  Insignificant end-of-line (EOL) hyphens before paragraph break'''

def EOLHyphenInsigEndPara(text): 
    import re
    return re.sub(r'( |``)([a-zA-Z%;\']{1,})\-\n([`a-zA-Z%;\']{2,}[.:?!"_]{1,2}{l)', r'\1\2\3', text)


# In[ ]:




# In[ ]:

''' 4.  Line groups (stanzas) encoded and ID-numbered in paragraph sequence'''

def LineGroupStart(text): 
    import re
    return re.sub(r'({#}|{\\medskip})\n\{\\smfont}{q', r'<lg @n={####}>\n{q', text) 
    
def LineGroupEnd(text): 
    import re
    return re.sub(r'}q{\\regfont}\n({#}|{\\medskip})', r'}q\n</lg>', text)


# In[ ]:

''' 4. Verse lines within stanzas  #'''

def VerseLineWithBreak(text): # online in _Era_
    import re
    return re.sub(r'({q)(.*?)\[br\]\n\~{\\qquad}(.*?)(}q)', r'<l @n={}#####{}>\2 \3</l>', text)

def VerseLine(text): 
    import re
    return re.sub(r'({q)(.*?)(}q)', r'<l @n={}#####{}>\2</l>', text)


# In[ ]:

# Line Replacement routines


# In[ ]:

''' 2. Sentence Separator Tagged, and removed in case of Mr. Mrs. and St. 
       Excludes '''


# In[ ]:

def SentenceSeparator(text):
    import re
    return re.sub(r'([.?!]["]?)(\ |\n)([`]|[A-Z])', r'\1\2</s><s id={}#####{}>\3', text)

def RemoveSelectedSentenceSeparator(text):
    import re
    return re.sub(r'(Mr\.|Mrs\.|St\.)(\ |\n)(</s><s id={}#####{}>)', r'\1\2', text)

def SentenceStartOnLine1(text):
    import re
    return re.sub(r'(\n)(</s>)(<s id={}#####{}>)', r'\2\1\3', text)

def SentenceStartOnLine2(text):
    import re
    return re.sub(r'(</s>)(<s id={}#####{}>)', r'\1\n\2', text)


# In[ ]:

''' 5. Contraction and Dialect Spacing'''

def SpacedContractions1(text):  
    import re
    return re.sub(r'([adefIhlmnprtouwy])(\\,|\\\/|\~)(\'[cdlmtrstvwy])', r'\1\3', text)

def SpacedContractions2(text):  
    import re
    return re.sub(r'([adefIhlmnprtouwy])(\{)(\\,|\\\/|\~)(\})(\'[cdlmtrstvwy])', r'\1\5', text)

def SpacedContractions3(text):  
    import re
    return re.sub(r'([de]\')(\\,|\\\/|\~)([ry])', r'\1\3', text)

def SpacedContractions4(text):  
    import re
    return re.sub(r'([de]\')(\{)(\\,|\\\/|\~)(\})([ry])', r'\1\5', text)

def SpacedContractions5(text):  
    import re
    return re.sub(r'([des])(\\,|\\\/|\~)(n)', r'\1\3', text)

def SpacedContractions6(text):  
    import re
    return re.sub(r'([des])(\{)(\\,|\\\/|\~)(\})(n)', r'\1\5', text)

def SpacedContractions7(text):  
    import re
    return re.sub(r'([nt])(\\,|\\\/|\~)([aiotw])', r'\1\3', text)

def SpacedContractions8(text):  
    import re
    return re.sub(r'([nt])(\{)(\\,|\\\/|\~)(\})([aiotw])', r'\1\5', text)

def SpacedContractions9(text):  
    import re
    return re.sub(r'([nt]\')(\\,|\\\/|\~)([aiotw])', r'\1\3', text)

def SpacedContractions10(text):  
    import re
    return re.sub(r'([nt]\')(\{)(\\,|\\\/|\~)(\})([aiotw])', r'\1\5', text)



# In[ ]:

'''6. Punctuation Spacing'''

def PunctQuoteSpacing1(text):  
    import re
    return re.sub(r'(\{``\}|``)(\\\,|\\\/|\~)', r'\1', text)

def PunctQuoteSpacing2(text):  
    import re
    return re.sub(r'(\&rsquo;|[:?!])(\\\,|\\\/)("|\d|!)', r'\1\3', text)


# In[ ]:

''' 7. Characters: F Sequence Ligatures, Suppressed'''

def fSequenceLigature(text):  
    import re
    return re.sub(r'\%(f[fil]{1,3});', r'\1', text)


# In[ ]:

''' 7. Characters: Digraphs, Preserved'''

def oeDigraph1(text):
    import re
    return re.sub(r'(\%oe;)', r'œ', text)

def oeDigraph2(text):
    import re
    return re.sub(r'(\\oe)', r'œ', text)

def aeDigraph1(text):
    import re
    return re.sub(r'(\%ae;)', r'æ', text)

def aeDigraph2(text):
    import re
    return re.sub(r'(\\ae)', r'æ', text)

def AEDigraphCap1(text):
    import re
    return re.sub(r'(\%AE;)', r'Æ', text)

def AEDigraphCap2(text):
    import re
    return re.sub(r'(\\AE)', r'Æ', text)



# In[ ]:

''' 7. Quotation Marks'''

def StartParaOpenDoubleQuote(text): # must follow acccent char conversion
    import re
    return re.sub(r'{``}', r'“', text)

def OpenDoubleQuote(text): # must follow acccent char conversion
    import re
    return re.sub(r'(\n| )``', r'\1“', text)

def CloseDoubleQuote(text): # must follow acccent char conversion
    import re
    return re.sub(r'"(\n| |{|_|;)', r'”\1', text)
    #     return re.sub(r'"(\n| |_|;|:|{)', r'”\1', text)

def OpenSingleQuote(text): # must follow acccent char conversion
    import re
    return re.sub(r'`', r'‘', text)

def CloseSingleQuote(text): # must follow acccent char conversion
    import re
    return re.sub(r'&rsquo;', r'‘', text)


# In[ ]:

''' 8. Section Break Em Dashes, Encoded'''

def ThreeEmDashThin(text):
    import re
    return re.sub(r'(___\[thin\])}c', r'<lb type={}2em{}/>}c', text)

def ThreeEmDash(text):
    import re
    return re.sub(r'(__|\\hrule ?3em)}c', r'<lb type={}3em{}/>}c', text)

def TwoEmDashThin(text):
    import re
    return re.sub(r'(__\[thin\]|\\hrule ?2em)}c', r'<lb type={}2em{}/>}c', text)

def TwoEmDash(text):
    import re
    return re.sub(r'(__|\\hrule ?2em)}c', r'<lb type={}2em{}/>}c', text)

def SectionRule(text):
    import re
    return re.sub(r'\\hrule(\d\d)mm}c', r'<lb type={}\1mm{}/>}c', text)

def GenericEmDash(text):
    import re
    return re.sub(r'_', r'—', text)



# In[ ]:

''' 7. Accented characters converted to UNICODE characters (see PrepareForCollationNotes.tex. '''

def aLowerCaseAccentAigu(text): 
    import re
    return re.sub(r'\\\'a', r'á', text)

def aLowerCaseAccentGrave(text): 
    import re
    return re.sub(r'\\`a', r'à', text)

def aLowerCaseDieresis(text): 
    import re
    return re.sub(r'\\"a', r'ä', text)

def eLowerCaseAccentAigu(text): 
    import re
    return re.sub(r'\\\'e', r'é', text)

def eLowerCaseAccentGrave(text): 
    import re
    return re.sub(r'\\`e', r'è', text)

def eLowerCaseDieresis(text): 
    import re
    return re.sub(r'\\"e', r'ë', text)

def iLowerCaseAccentAigu(text): 
    import re
    return re.sub(r'\\\'i', r'í', text)

def iLowerCaseAccentGrave(text): 
    import re
    return re.sub(r'\\`i', r'ì', text)

def iLowerCaseDieresis(text): 
    import re
    return re.sub(r'\\"i', r'ï', text)

def oLowerCaseAccentAigu(text): 
    import re
    return re.sub(r'\\\'o', r'ó', text)

def oLowerCaseAccentGrave(text): 
    import re
    return re.sub(r'\\`o', r'ò', text)

def oLowerCaseDieresis(text): 
    import re
    return re.sub(r'\\"o', r'ö', text)

def uLowerCaseAccentAigu(text): 
    import re
    return re.sub(r'\\\'u', r'ú', text)

def uLowerCaseAccentGrave(text): 
    import re
    return re.sub(r'\\`u', r'ù', text)

def uLowerCaseDieresis(text): 
    import re
    return re.sub(r'\\"u', r'ü', text)



# In[ ]:

''' 8. Miscellaneous: Italic Words in prose and verse, excludes start-of-line and
    end-of-line italic words: see multi-line replacement'''

def italic(text): # Note clean-up tag quote mark, last RegEx, replaces {} with "
    import re
    return re.sub(r'([^\n])\\it\{([a-zA-Z]{1,}[,;:?!.`\']*?)\}', r'\1<hi rend={}italic{}>\2</hi>', text)

def italicPunctAfter(text):  
    import re 
    return re.sub(r'([^\n])\\it\{([a-zA-Z]*?)\}([,;:?!.`\'])', r'\1<hi rend={}italic{}>\2</hi>\3', text)


# In[ ]:

''' 8. Miscellaneous: Small Cap Words in prose and verse, excludes start-of-line and
    end-of-line small cap words: see multi-line replacement'''

def smallcap(text):  # Note clean-up tag quote mark, last RegEx, replaces {} with "
    import re
    return re.sub(r'([^\n])\\sc\{([a-zA-Z]{1,}[,;:?!.`\']*?)\}', r'\1<hi rend={}smallcaps{}>\2</hi>', text)

def smallcapPunctAfter(text):   
    import re
    return re.sub(r'([^\n])\\sc\{([a-zA-Z]*?)\}([,;:?!.`\'])', r'\1<hi rend={}smallcaps{}>\2</hi>\3', text)


# In[ ]:

''' 8. Miscellaneous: Page Numbers'''

def pageBreak(text):  
    import re
    return re.sub(r'(\.)(p[\d]{1,3})', r'<pb xml:id={}\2{}/>', text)
                                                      


# In[ ]:

''' 8. Miscellaneous: Column Breaks, Suppressed'''

def columnBreak(text):  
    import re
    return re.sub(r'\[column\ ([abcdefgh])\]\n', r'', text)


# In[ ]:

''' 8. Miscellaneous: Figures, Suppressed'''

def figure(text):  
    import re
    return re.sub(r'\[f-i-g-u-r-e(.*?)\]\n', r'', text)


# In[ ]:

''' 8. Miscellaneous: Signatures, Suppressed'''

def signature(text):  
    import re
    return re.sub(r'^\%\{\\q+uad\}.*\n', r'', text)



# In[ ]:




# In[ ]:

''' 9. Clean Up Tag Quote Marks'''

def tagQuoteMarks(text):  
    import re
    return re.sub(r'{}', r'"', text)


# In[ ]:

### **1.  Files, Divs, Section Markers (chap nums, section dividers)

# - Serial Installment-level files/divs, applied to chapters as well.
# - Italics and small caps in chapter titles discarded
 
## **2. Paragraphs and Sentences
# - Paragraphs numbered, per installment.
# - Sentences numbered, per installment, and on a line.

 
## **3 Prose Excerpts (epigraphs, advertisements, letters)
# - Relative type size of excerpt discarded.
# - Line space preceding or following excerpt discarded. 
# - Spacing and format discarded when epigraph attributed to an author and (when applicable) to a work.
 
## **4. Verse Excerpts (epigraphs, hymns)
 
# - Signature or author attribution spacing and format discarded.
 

## **6. Punctuation 
# - Opening paragraph quote normalized (artifact of PC-CASE encoding)

## **8. Miscellaneous
# - Footnotes encoded 


# In[ ]:



