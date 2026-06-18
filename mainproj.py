def finalcrossword(text):
    import cw
    import summary
    #f=open('text.txt','r')
    #text=f.read()
    summ=summary.summarise(text)
    crossw=False
    print(1)
    while crossw==False:
        clues=summary.clues(summ)
        print(2)
        hintans={}
        #print(clues)
        for i in clues:
            hintans[i[2]]=i[1]
        ans=hintans.keys()
        #print(ans)
        crossw=cw.crossword(ans)
        #print(crossw)
        crossw,index=crossw[0],crossw[1]
    cw.printb(crossw)
    #print(index)
    return crossw,ans,hintans,index
