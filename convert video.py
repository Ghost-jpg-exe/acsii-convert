import numpy
from numba import njit
import pygame
from loguru import logger
import cv2
class Art:
    def __init__(self,path='img/mp4.mp4',fontsize=8,colorlevel=8):
        self.path = path
        self.cupture = cv2.VideoCapture(path)
        self.img,self.RGBimg = self.getimage()
        pygame.init()
        self.colorlevel = colorlevel
        self.width=self.img.shape[0]
        self.height=self.img.shape[1]
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        self.ascii=' /.,?><"!@#$%^&*()[]{};:zovasZOV'
        self.fontsize = fontsize
        self.asckoef=255//(len(self.ascii)-1)
        self.font = pygame.font.SysFont('Consolas',self.fontsize,bold=True)
        self.step=int(fontsize*0.6)
        self.renderedasc=[self.font.render(c,False,'white') for c in self.ascii]
        self.palitra,self.colorkf=self.palet()
    def palet(self):
        colors,colorkf=numpy.linspace(0,255,num=self.colorlevel,dtype=int,retstep=True)
        paleto=[numpy.array([r,g,b]) for r in colors for g in colors for b in colors]
        palitra=dict.fromkeys(self.ascii,None)
        colorkf=int(colorkf)
        for x in palitra:
            slovarik={}
            for color in paleto:
                colorkey=tuple(color//colorkf)
                slovarik[colorkey]=self.font.render(x,False,tuple(color))
                palitra[x]=slovarik
        return palitra,colorkf
    def draw(self):
        #pygame.surfarray.blit_array(self.screen, self.img)
        #cv2.imshow('img',self.cv2img)
        self.screen.fill((0,0,0))
        self.drowconvert()
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
            self.draw()
            self.clock.tick(60)
            pygame.display.flip()
    def getimage(self):
        #self.cv2img=cv2.imread(self.path)
        ok,self.cv2img=self.cupture.read()
        if not ok:
            exit()

        tim=cv2.transpose(self.cv2img)
        img=cv2.cvtColor(tim,cv2.COLOR_BGR2GRAY)
        imgRGB=cv2.cvtColor(tim,cv2.COLOR_BGR2RGB)
        return img,imgRGB
    def drowconvert(self):
        self.img,self.RGBimg = self.getimage()
        c=self.img//self.asckoef
        crgb=self.RGBimg//self.colorkf
        values=conterted(self.RGBimg,self.img,self.width,self.height,self.colorkf,self.asckoef,self.step)
        for char,color,poz in values:
            v=self.ascii[char]
            self.screen.blit(self.palitra[v][color],poz)
@njit(fastmath=True)
def conterted(img,greyimg,width,height,colorkr,asciikg,step):
    value=[]
    for x in range(0,width,step):
        for y in range(0,height,step):
            char=greyimg[x,y]//asciikg
            if char:
                r,g,b=img[x,y]//colorkr
                value.append((char,(r,g,b),(x,y)))
    return value
if __name__ == '__main__':
    art = Art()
    art.run()