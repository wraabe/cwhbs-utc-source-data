
# coding: utf-8

# In[ ]:

''' RegEx Cleanup for Collation Troubles, REMMING'''

def PageNumberREM(text):
    import re
    return re.sub(r'(<pb\ xml:id\=\")(p)(\d*)(\"\/>)', r'<!--\1\2\3\4 -->', text)

def ColumnNumberREM(text):
    import re
    return re.sub(r'(<cb\ n\=\")(\w)(\"\/>)', r'<!--\1\2\3 -->', text)
    # Removed backslash after 3 in replace "\3\" before --> 
    # Used RegEx to repair all files converted before chapter 29 -->

def NoteOpenREM(text):
    import re
    return re.sub(r'(<note\ xml:id\=\")(.*?)(\">)', r'<!--\1\2\3-->', text)
    
def NoteCloseREM(text): 
    import re
    return re.sub(r'(<\/note>)', r'<!--\1-->', text)
    
def MilestoneREM(text): 
    import re
    return re.sub(r'(<milestone)(.*?)(\/>)', r'<!--\1\2\3-->', text)

def RenditionREM(text): 
    import re
    return re.sub(r'(<rendition)(.*?)(>)', r'<!--\1\2\3-->', text)

def RenditionCloseREM(text): 
    import re
    return re.sub(r'(<\/rendition>)', r'<!--\1-->', text)

def ParagraphOpenREM(text):
    import re
    return re.sub(r'(<p\ id\=\")(.*?)(">)', r'<!--\1\2\3-->', text)   
    
def ParagraphCloseREM(text):
    import re
    return re.sub(r'(<\/p>)', r'<!--\1-->', text)    

def SpaceBeforeEndSentenceREM(text):
    import re
    return re.sub(r'( <\/s>)', r'~</s>', text)    

def Asterisk(text):
    import re
    return re.sub(r'(\&ast;)', r'*', text)    

def VertSpace(text):
    import re
    return re.sub(r'(\{\#\})', r'<!--\1-->', text)    



    
     


# In[ ]:




# In[ ]:




# In[ ]:



