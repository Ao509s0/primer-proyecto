import pygame
import math
import random
pygame.init() 
pygame.font.init() 
pygame.mixer.init()
#VARIABLES BASE
wide, high = 600 , 600
window = pygame.display.set_mode((wide,high))
reloj = pygame.time.Clock()
jugando = True
vidas = 10
#-colors
cs = {"blu":(15,45,82),
      "sky":(45,156,219),
      "red":(255,59,48),
      "org":(255,149,0),
      "wht":(250,250,250),
      "blk":(46,46,46)}
ft = {"press":"PressStart2P-Regular.ttf",
      "black":"BlackOpsOne-Regular.ttf",
      "isom":"Isometra-Regular.ttf"}
sizes = {"sm":(100,50),"md":(150,70),"bg":(200,100),
         "ssm":20,"mmd":30,"bbg":40}
poss = {"play":(100,100),
        "sets":(100,250),
        "back":(100,400),
        "exit":(10,10),
        "cont":(10,100)}
buttons = {"play":pygame.rect.Rect(poss["play"],sizes["bg"]),
           "sets":pygame.rect.Rect(poss["sets"],sizes["bg"]),
           "back":pygame.rect.Rect(poss["back"],sizes["bg"]),
           "exit":pygame.rect.Rect(poss["exit"],sizes["sm"])}
fonts = {"play":pygame.font.Font(ft["press"],sizes["bbg"]),
         "sets":pygame.font.Font(ft["press"],sizes["bbg"]),
         "back":pygame.font.Font(ft["press"],sizes["bbg"]),
         "exit":pygame.font.Font(ft["isom"],sizes["ssm"]),
         "vidas":pygame.font.Font(ft["black"],sizes["ssm"]),
         "circ":pygame.font.Font(ft["press"],sizes["ssm"]),
         "cont":pygame.font.Font(ft["press"],sizes["mmd"])}
render ={"play":fonts["play"].render("PLAY",True,cs["wht"]),
         "sets":fonts["sets"].render("SETS",True,cs["wht"]),
         "back":fonts["back"].render("BACK",True,cs["wht"]),
         "exit":fonts["exit"].render("EXIT",True,cs["wht"])}
rects = {"play":render["play"].get_rect(),
         "sets":render["sets"].get_rect(),
         "back":render["back"].get_rect(),
         "exit":render["exit"].get_rect()}
sounds = {"jump":pygame.mixer.Sound("Jump8.wav"),
          "bomb":pygame.mixer.Sound("Boom9.wav"),
          "pote":pygame.mixer.Sound("PowerUp3.wav"),
          "sele":pygame.mixer.Sound("Blip9.wav"),
          "sele2":pygame.mixer.Sound("Blip6.wav"),
          "bomb2":pygame.mixer.Sound("Boom11.wav"),
          "pote2":pygame.mixer.Sound("PowerUp5.wav")}
radius = 50
grv = 0.1
a = 300
b = 0
vb = 0
contador = 0
col = [(65,255,13),(255,16,4)]
col_select = col[0]
pygame.mixer.music.load("van_wiese-retro-wave-melodie-128-bpm-8970.mp3")
musica_iniciada = False
x = 300
y = 550
player = {"velx":5,
          "player":pygame.rect.Rect(x,y,50,50)}

#-states
states = {"menu":False,"play":False,"sets":False}
while jugando:
    teclas = pygame.key.get_pressed()
    states["menu"] = True
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jugando = False
        if states["menu"] == True:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if buttons["play"].collidepoint(event.pos):
                        states["menu"] = False
                        states["sets"] = False
                        states["play"] = True
                        sounds["sele"].play()
                        if not musica_iniciada:
                            pygame.mixer.music.play(-1)
                            musica_iniciada = True
                        else:
                            pygame.mixer.music.unpause()
                    if buttons["sets"].collidepoint(event.pos):
                        states["menu"] = False
                        states["sets"] = True
                        states["play"] = False
                        sounds["sele"].play()
                    if buttons["back"].collidepoint(event.pos):
                        sounds["bomb"].play()
                        jugando = False
        if states["play"] == True:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if buttons["exit"].collidepoint(event.pos):
                        states["menu"] = True
                        states["play"] = False
                        sounds["sele2"].play()
                        pygame.mixer.music.pause()
        if states["sets"] == True:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if buttons["exit"].collidepoint(event.pos):
                        states["menu"] = True
                        states["sets"] = False
                        sounds["sele2"].play()
                        pygame.mixer.music.pause()
    if states["menu"] == True:
        window.fill(cs["blk"])
        pygame.draw.circle(window,cs["wht"],(500,200),80)
        pygame.draw.rect(window,cs["sky"],buttons["play"])
        pygame.draw.rect(window,cs["sky"],buttons["sets"])
        pygame.draw.rect(window,cs["sky"],buttons["back"])
        rects["play"].center = buttons["play"].center
        rects["sets"].center = buttons["sets"].center
        rects["back"].center = buttons["back"].center
        window.blit(render["play"],rects["play"])
        window.blit(render["sets"],rects["sets"])
        window.blit(render["back"],rects["back"])
    if states["sets"] == True:
        window.fill(cs["org"])
        pygame.draw.rect(window,cs["blk"],buttons["exit"])
        rects["exit"].center = buttons["exit"].center
        window.blit(render["exit"],rects["exit"])
    if states["play"] == True:
        window.fill(cs["blu"])
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            x += player["velx"]
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            x -= player["velx"] 
        if x + player["player"].width > wide:
            x = wide - player["player"].width - 5
        elif x < wide * 0:
            x = wide * 0 + 5
        player["player"].x = x
        player["player"].y = y
        pygame.draw.rect(window,cs["org"],player["player"])
        vb += grv
        b += vb
        cir = pygame.draw.circle(window,col_select,(a,b),radius)
        if cir.colliderect(player["player"]):
            grv = round(random.uniform(0.1,0.7),1)
            contador -= 1
            a = random.randint(wide * 0 + radius, wide - radius)
            b -= b
            vb -= vb
            radius = random.randint(1,50)
            if col_select == col[0]:
                vidas += 1
                sounds["pote2"].play()
            if col_select == col[1]:
                radius * 3
                vidas -= 1
                sounds["bomb2"].play()
            col_select = random.choices(col,weights=[2,1],k=1)[0]
        if b + radius >= high:
            grv = round(random.uniform(0.1,0.7),1)
            a = random.randint(wide * 0 + radius, wide - radius)
            b -= b
            vb -= vb
            radius = random.randint(1,50)
            contador += 1
            col_select = random.choices(col,weights=[2,1],k=1)[0]
        if contador > 10:
            pygame.mixer.music.pause()
            states["play"] = False
            states["menu"] = True
            states["sets"] = False
        elif contador < 0:
            contador += 1
        
        cont_render = fonts["cont"].render(f"{contador}",True,cs["red"])
        window.blit(cont_render,poss["cont"])
        render_vidas = fonts["vidas"].render(f"{vidas}",True,cs["wht"])
        rect_vidas = render_vidas.get_rect()
        rect_vidas.center = player["player"].center
        window.blit(render_vidas,rect_vidas)
        pygame.draw.rect(window,cs["blk"],buttons["exit"])
        rects["exit"].center = buttons["exit"].center
        window.blit(render["exit"],rects["exit"])
    pygame.display.update()
    reloj.tick(60)
pygame.quit()
        
