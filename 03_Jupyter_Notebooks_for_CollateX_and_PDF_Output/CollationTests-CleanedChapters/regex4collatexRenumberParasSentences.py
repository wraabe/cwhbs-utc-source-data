
# coding: utf-8

# In[ ]:

# Multi-Line Replacement routines

# Revised with n instead of ID

# In[ ]:

# see storage copy of regex4collatex for pre-para and page number

def UnNumberParas(text):
    import re
    return re.sub(r'(p n="\d{1,4}")', r'p n="####"', text) # was \d{1,3}

def UnNumberSentences(text):
    import re
    return re.sub(r'(s n="\d{1,4}")', r's n="#####"', text) # was \d{1,3}

def UnNumberLineGroups(text):
    import re
    return re.sub(r'(lg n="\d{1,4}")', r'lg n="####"', text) # was \d{1,3}

def UnNumberLines(text):
    import re
    return re.sub(r'(l n="\d{1,4}")', r'l n="#####"', text) # was \d{1,3}

def ReNumberParas(text):
    returnstring = ''
    for i, para in enumerate(text.split('n="####"')):
        if i:
            returnstring = returnstring + 'n="%d"%s' % (i-1,para)
        else:
            returnstring = para
    return returnstring

def ReNumberSentences(text):
    returnstring = ''
    for i, sentence in enumerate(text.split('n="#####"')):
        if i:
            returnstring = returnstring + 'n="%d"%s' % (i-1,sentence)
        else:
            returnstring = sentence
    return returnstring


# In[ ]:




# In[ ]:



