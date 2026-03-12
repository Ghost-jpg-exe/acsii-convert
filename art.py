import numpy
from numba import njit
import pygame
from loguru import logger
import cv2
class Art:
    def __init__(self,path='img/123.jpg',fontsize=8):
        self.path = path
        self.img = self.getimage()
        pygame.init()
        self.width=self.img.shape[0]
        self.height=self.img.shape[1]
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        self.ascii=' /.,?><"!@#$%^&*()[]{};:'
        self.fontsize = fontsize
        self.asckoef=255//(len(self.ascii)-1)
        self.font = pygame.font.SysFont('Consolas',self.fontsize,bold=True)
        self.step=int(fontsize*0.6)
        self.renderedasc=[self.font.render(c,False,'white') for c in self.ascii]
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
        self.cv2img=cv2.imread(self.path)
        tim=cv2.transpose(self.cv2img)
        img=cv2.cvtColor(tim,cv2.COLOR_BGR2GRAY)
        return img
    def drowconvert(self):
        c=self.img//self.asckoef
        for x in range(0,self.width,self.step):
            for y in range(0,self.height,self.step):
                index=c[x,y]
                if index:
                    self.screen.blit(self.renderedasc[index],(x,y))
if __name__ == '__main__':
    art = Art()
    art.run()