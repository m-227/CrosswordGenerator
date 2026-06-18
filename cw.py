import random
#stind->starting index of the word
#hv->horizontal or vertical
def getposs(board,words):
    poss=[]
    for i in words:
        x=[]
        for j in 'hv':
            x.extend(possibility(board,j,i))
        poss.append([len(x),x,i])
    poss.sort()
    w=[]
    for i in poss:
        w.append(i[2])
    return w

def wordok(board,stind,hv,word):#check if a word is ok to be placed at an index
    #d={'h':0,'v':1}
    if hv=='h':#if word is horizontal
        if len(board[0])-1<stind[1]+len(word)-1:#if word DOESNT fit in board(horiz)
            return False
    else:
        if len(board)-1<stind[0]+len(word)-1:#if word DOESNT fit in board(vert)
            return False
    score=0    
    for i in range(len(word)):#for each letter in word
        
        if hv=='h':#if horizontal
            a=board[stind[0]][stind[1]+i]
            #a=some square in the crossword where the word will be
            
        else:
            a=board[stind[0]+i][stind[1]]
            
        if a!=0 and a!=word[i]:
        #^checking if that square is already filled by a diff letter
            return False
        
        if a==word[i]:#check if the square is filled with same letter
            score+=1#increase the score bc crossword should have more overlaps

    return True,score
    
def possibility(board,hv,word):#gives all the possibilities in a board for word
    pos=[]
    for i in range(len(board)):
        for j in range(len(board[0])):#checking each index of board
            if wordok(board,[i,j],hv,word)!=False:
                pos.append([i,j])
    return pos

def setboard(words):#creating the empty board(filled with 0s)
    sb=[]
    for i in range(len(max(words))+2):#length is max length of words
        sb.append([])
        for j in range(len(max(words))+2):#height is no of words(both can be changed later)
            sb[i].append(0)
    return sb

    
words=['mendeleev','heisenberg','dalton','rutherford','newton','ampere','gauss','lhopital','coulumb',
       'aryabhatta']
#words=['madhuvanthi','deetya','sangamithra','latisha','nandhana','stuti','adithi','prajwal','amartya','darshan']
#words=['apple','banana','mango','papaya','dragonfruit','jackfruit','lichi','lemon','lime','grape','watermelon']

def crossword(words):        
    reset=1
    iteration=0
    hold=[]
    while reset==1:
        finalindex=[]
        iteration+=1
        h=v=0
        words=sorted(words,key=len,reverse=True)#sorting words in dec order on length
        score=0
        board=setboard(words)#creating board
        #words=getposs(board,words)
        for i in words:#for each word
            while True:
                hpos=possibility(board,'h',i)#possibilites if word is horiz.
                vpos=possibility(board,'v',i)#poss if word is vert
                pos=hpos+vpos#total poss
                
                if len(pos)>0:#check if words has at least 1 possibility
                    break

                #if not, add 1 row and add 1 col
                boardlen=[len(board[0]),len(board)]#hor width, vert height
                
                for count in range(boardlen[1]):#traversing through height
                    board[count].append(0)#append 0 to each row(adding a column
                    
                board.append([])#add a new row
                boardlen=[len(board[0]),len(board)]#updating length of board
                
                for count in range(boardlen[0]):
                    board[-1].append(0)#adding new row with 0s

            x=random.randint(0,len(pos)-1)#choosing a random possibility
            y=pos[x]

            
            if wordok(board,y,'v',i)==False or (wordok(board,y,'h',i)!=False and random.randint(0,2)==0):
            #check if word can't fit vert in chosen pos or if it can fit hor. and random choice is 0
            #random choice done so that not all words are horizontal(2/3 * 3/4 =1/2) so eq distribution
                finalindex.append([y,'h',i])
                score+=wordok(board,y,'h',i)[1]#add score of that word
                for k in range(len(i)):
                    board[y[0]][y[1]+k]=i[k]#adding the word to the board horizontally
                    h+=1
            else:#comes to else condition only if word fits vertically
                finalindex.append([y,'v',i])
                score+=wordok(board,y,'v',i)[1]
                for k in range(len(i)):
                    board[y[0]+k][y[1]]=i[k]#add word to board vertically
                    v+=1
        #print(iteration)
        length=len(setboard(words))
        if score>4:
            #print(finalindex)
            hold.append([score,board,finalindex])
        if score<6 or score>11 or len(board)==length or len(board[0])==length:#if board is too big or too less overlaps  len(board)>1.5*length or len(board[0])>length*1.5 or
            if iteration>3500:#if too many iterations
                #print(iteration)
                if score>4:
                    reset=0
                if len(hold)>0:
                    c=random.randint(0,len(hold)-1)
                    board=hold[c][1]
                    finalindex=hold[c][2]
                    reset=0#dont reset the board
            else:
                reset=1#otherwise reset
            if iteration==5000:
                print(2)
                reset=0
                board=False
        else:
            reset=0#otherwise dont reset
    
    finalindex.sort()
    return board,finalindex

def printb(board):
    for i in range(len(board)):#printing the crossword
        for j in range(len(board[0])):
            if board[i][j]==0:
                print(' ',end=' ')
            else:
                print(board[i][j],end=' ')
        print()
