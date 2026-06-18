
def copyboard(board):
    copy=[]
    for i in board:
        copy.append(i.copy())
    return copy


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
