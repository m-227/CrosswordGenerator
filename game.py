import pygame
from pygame.locals import *
import mainproj
import sys

pygame.init()

pygame.scrap.init()
pygame.scrap.set_mode(pygame.SCRAP_CLIPBOARD)

#grades={'6':210,'7':209,'8':3

screen=pygame.display.set_mode((3000,1600))

pygame.display.set_caption('Crosswords for sst')

icon=pygame.image.load('gameicon.png')
pygame.display.set_icon(icon)

background = pygame.image.load("background.jpeg")
screen.blit(background,(0,0))

l=[[80,'CROSSWORD LEARNING',(70,50)],
   [40,'Make learning fun with crosswords!',(70,150)],
   [40,'Enter your own text',(80,210)]]
rects=[]
grade=5
x=0
for i in l:
    font=pygame.font.SysFont('timesnewroman',  i[0])
    text=font.render(i[1], True,(0,0,0))
    if x>1:
        rect=text.get_rect(topleft=i[2])
    screen.blit(text,i[2])
    x+=1
#top,left,width,height
pygame.display.flip()#updates screen
x=1
while True:
    x=1
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            quit()
        if event.type==pygame.MOUSEBUTTONDOWN:
            if rect.collidepoint(pygame.mouse.get_pos()):
                #background = pygame.image.load("background.jpeg")
                screen.blit(background,(0,0))
                text=font.render('Enter your text here: ', True,(0,0,0))
                submit=font.render('SUBMIT ', True,(0,0,0))
                surect=submit.get_rect(topleft=(10,80))
                screen.blit(text,(10,10))
                screen.blit(submit,(10,80))
                pygame.display.flip()
                userinput=''
                while True:
                    for entertextevent in pygame.event.get():
                        if entertextevent.type==pygame.KEYDOWN:
                            #background = pygame.image.load("background.jpeg")
                            screen.blit(background,(0,0))
                            text=font.render('Enter your text here: ', True,(0,0,0))
                            submit=font.render('SUBMIT ', True,(0,0,0))
                            screen.blit(text,(10,10))
                            screen.blit(submit,(10,80))

                            pygame.display.flip()
                           
                            if entertextevent.key==pygame.K_BACKSPACE:
                                
                            
                                userinput=userinput[:-1]
                            elif entertextevent.key == pygame.K_v and entertextevent.mod & pygame.KMOD_CTRL:
                                userinput+= pygame.scrap.get("text/plain;charset=utf-8").decode()
                            else:
                                userinput+=entertextevent.unicode
                            
                            showninput=font.render(userinput[-51:],True,(40,40,40))
                            screen.blit(showninput,(400,10))
                            pygame.display.flip()
                        elif entertextevent.type==pygame.MOUSEBUTTONDOWN:
                            if surect.collidepoint(pygame.mouse.get_pos()):
                                #background = pygame.image.load("background.jpeg")
                                screen.blit(background,(0,0))
                                pygame.display.flip()
                                cw=mainproj.finalcrossword(userinput)
                                crossw=cw[0]
                                clues=cw[2]
                                xpos,ypos=0,0
                                doneind={}
                                vclues,hclues=[],[]
                                
                                for i in range(len(crossw)):
                                    for j in range(len(crossw[0])):
                                        if crossw[i][j]!=0:
                                            pygame.draw.rect(screen,(0,0,0),(20+20*i,20+20*j,20,20),2)
                                            pygame.display.flip()
                                hwordnum=[]
                                vwordnum=[]
                                
                                for i in range(len(cw[3])):
                                    if tuple(cw[3][i][0]) not in doneind.keys():
                                        numfont=pygame.font.SysFont('timesnewroman',10)
                                        num=numfont.render(str(i+1),True,(0,0,0))
                                        ind=tuple(cw[3][i][0])
                                        screen.blit(num,(22+ind[0]*20,22+ind[1]*20))
                                        pygame.display.flip()
                                        doneind[tuple(cw[3][i][0])]=i+1
                                    if cw[3][i][1]=='v':
                                        vwordnum.append([cw[3][i][2],doneind[tuple(cw[3][i][0])]])#word and number
                                    elif cw[3][i][1]=='h':
                                        hwordnum.append([cw[3][i][2],doneind[tuple(cw[3][i][0])]]) 
                                text=font.render('HORIZONTAL', True,(0,0,0))
                                text1=font.render('VERTICAL',True,(0,0,0))
                                screen.blit(text,(400,10))
                                pygame.display.flip()
                                cluefont=pygame.font.SysFont('timesnewroman',18)
                                pos=60
                                for i in vwordnum:
                                    t=str(i[1])+'. '+clues[i[0]]
                                    text=cluefont.render(t,True,(0,0,0))
                                    screen.blit(text,(400,pos))
                                    pygame.display.flip()
                                    pos+=35
                                pos+=50
                                screen.blit(text1,(400,pos))
                                pos+=50

                                for i in hwordnum:
                                    t=str(i[1])+'. '+clues[i[0]]
                                    text=cluefont.render(t,True,(0,0,0))
                                    screen.blit(text,(400,pos))
                                    pygame.display.flip()
                                    pos+=35
                                home=font.render('HOME',True,(0,0,0))
                                homerect=home.get_rect(topleft=(10,400))
                                screen.blit(home,(10,400))
                                savecw=font.render('SAVE CROSSWORD',True,(0,0,0))
                                saverect=savecw.get_rect(topleft=(10,480))
                                screen.blit(savecw,(10,480))
                                pygame.display.flip()
                                
                                while True:
                                    
                                    for homeevent in pygame.event.get():
                                        if homeevent.type==MOUSEBUTTONDOWN:
                                            if saverect.collidepoint(pygame.mouse.get_pos()):
                                                img=pygame.Surface((2400,800))
                                                img.blit(screen,(0,0),((0,0),(2400,800)))
                                                pygame.image.save(img,'crossword.jpg')
                                                done=font.render('CROSSWORD SAVED',True,(0,0,0))
                                                screen.blit(done,(10,520))
                                                pygame.display.flip()
                                            if homerect.collidepoint(pygame.mouse.get_pos()):
                                                x=0
                                                break
                                            
                                            
                                    if x==0:
                                        break
                                if x==0:
                                    break
                                
                        
                    if x==0:
                        break
                if x==0:
                    break
        
    if x==0:
        background = pygame.image.load("background.jpeg")
        screen.blit(background,(0,0))

        l=[[80,'CROSSWORD LEARNING',(70,50)],
           [40,'Make learning fun with crosswords!',(70,150)],
           [40,'Enter your own text',(80,210)]]
        rects=[]
        grade=5
        x=0
        for i in l:
            font=pygame.font.SysFont('timesnewroman',  i[0])
            text=font.render(i[1], True,(0,0,0))
            if x>1:
                rect=text.get_rect(topleft=i[2])
            screen.blit(text,i[2])
            x+=1
        pygame.display.flip()
        continue
pygame.quit
sys.exit()
