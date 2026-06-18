import nltk
import stopword
import random
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import WordNetLemmatizer

lem = WordNetLemmatizer()
def makealpha(word):
    for i in '`-=[]\\;\',./~!@#$%^&*()_+{}|:"<>?':
        word=word.replace(i,'')
    return word
#lemmatize-reducing words to original form
#eg books->book, swimming->swim

#stop words-redundant words like is, and, or, but, am, etc

#tokenizing->splitting into smaller parts(words/sentences/etc)
def lemm(word):
    for j in 'nvar':#noun,verb,adj,adverb
        if lem.lemmatize(word,j)!=word:
        #check if lemmatized word is diff from original^
            word=lem.lemmatize(word,j)
    return word
def summarise(text):
    s500=stopword.s500()

    text=text.lower()
    while 'rationalised 2023-24' in text:
        text=text.replace('rationalised 2023-24','')
    words=word_tokenize(text)#split text into words 
    sent=sent_tokenize(text)#split text into sentences
    
    senwor=[]#splitting each sentence into words
    for i in range(len(sent)):
        senwor.append(word_tokenize(sent[i]))#list of list of words in each sentence
    
    copy=words.copy()
    for i in range(len(words)):#checking 
        if words[i] not in s500:#check if the word is not a stopword
            copy[i]=lemm(words[i])#if yes then replace original
    sr=[]

    for i in senwor:#checking each sentence
        sr.append(0)#initial score=0
        for j in i:#checking occurance of each word in sentence
            if j not in s500 and j.isalpha():#check if j is a proper word
                sr[-1]+=copy.count(copy[words.index(j)])
                #^adding the occurance to the rank of sentence
    avg=sum(sr)/len(sr)#calculating avg sentence rank
    summary=''#1st sent has to be in summary as it has basic info
    for i in range(1,len(sent)):#checking for remaining sentences
        if sr[i]>=avg+3:#if the sentence rank is above a cutoff, add it to summary
            summary+=(sent[i])
    summary.replace('\n','')
    if '\n' in summary:
        
        summary=summary.replace('\n',' ')
    return summary


def clues(summ):
    f=open('10k.txt','r')
    r=f.read()
    f.close()
    r=r.lower()
    r=r.replace('\n',' ')
    r=r.split()
    s1k=stopword.s1k()#1000 most common words in english

    words=word_tokenize(summ)#split text into words
    for i in range(len(words)):
        words[i]=lemm(words[i])
    sum2=summ.replace('!','.')
    sum2=sum2.replace('?','.')
    sent=summ.split('.')

    senwor=[]#splitting each sentence into words
    for i in range(len(sent)):
        senwor.append(word_tokenize(sent[i]))
    #print(senwor)
    i=0
    usednum=[]
    clues=[]
    ans=[]
    while i<10:
        num=random.randint(0,len(sent)-1)#choosing random sentence
        while num in usednum:#check if number is already used
            num=random.randint(0,len(sent)-1)
        sentence=sent[num]#get sentence
        
        toksent=word_tokenize(sentence)#tokenise sentence into words
        cluesent=[]
        
        for j in toksent:#traversing through each word
            #print(j,j.isalpha())
            if (lemm(j) in s1k and len(j)<8) or len(j)<5:# or j.isalpha!=True:# and len(j)<9 
                #check if word is acceptable
                continue
            x='_'*len(j)
            w=' '.join(toksent)
            w=w.replace(j,x)
            score=-2*words.count(w)+len(w)*2#give score to words
            if j in r:
                score-=500
            cluesent.append([score,w,makealpha(j)])#score,clue,word
            cluesent.sort(reverse=True)#sort by score
        if len(cluesent)==0:
            continue

        clues.append(cluesent)
        choices=[]
        l=clues[-1].copy()
        
        for j in l:
            if j[0]<-200:#check if score<-200
                clues[-1].remove(j)#if yes, remove that clue
        length=len(clues[-1])
        for j in range(length):
            for k in range(length-j):
                choices.append(k)
        if len(choices)>0:
            #print(3)
            choice=random.choice(choices)
            #print(clues)
            ch=0
            while clues[-1][choice][2] in ans:
                #print(clues[-1][choice][1])
                choice=random.choice(choices)
                ch+=1
                if ch==len(clues[-1]):
                    ch=-1
                    clues.remove(clues[-1])
                    break
            if ch==-1:
                continue
        else:
            continue
        x=clues.copy()
        for j in x:
            if j==[]:
                clues.remove(j)
        clues[-1]=clues[-1][choice]
        #print(clues[-1][2])
        ans.append(clues[-1][2])
        #print(ans)
        i+=1
        usednum.append(num)
        
        
    return clues
    
'''
def clues(summ):
    s1k=stopword.s1k()#1000 most common words in english

    words=word_tokenize(summ)#split text into words 
    sent=sent_tokenize(summ)
    
    senwor=[]#splitting each sentence into words
    for i in range(len(sent)):
        senwor.append(word_tokenize(sent[i]))
    
    keywords=[]
    for i in range(10):
        a=random.randint(0,len(senwor)-1)
        b=random.randint(0,len(senwor[a])-1)
        wo=senwor[a][b]
        count=0
        while (wo in s1k and len(wo)<10) or wo.isalpha()!=True  or words.count(wo)<3 or wo in keywords:
            b=random.randint(0,len(senwor[a])-1)
            wo=senwor[a][b]
            count+=1
            if count==len(senwor[a]):
                a=random.randint(0,len(senwor)-1)
        keywords.append(senwor[a][b])
    return keywords'''
'''
def keyword(summ):#to find keywords from a text
    for i in symbols:#'`-=[]\\;\',./~!@#$%^&*()_+{}|:"<>?\n':
        s=summ.replace(i,' ')
    s=summ.split()
    l=[]
    for i in s:#for each word
        if i not in l and i not in sw and i.isalpha():#check if word is repeated
            l.append([s.count(i),i])#if not, add the count
    l.sort()
    keywords=[]
    for i in range(10):
        keywords.append(l[i][1])
    return keywords
    #split into sentences-a
    #split each into words-b
    #split whole into words-c
    #list of words-c
    #have an unaltered copy-copy
    #lemmatize if not sw list-lem
    #for i in b:
    #sr[i]+=lem.count(lem(c.index(i))

    #words2=[]
    #copy2=words.copy() 
'''
