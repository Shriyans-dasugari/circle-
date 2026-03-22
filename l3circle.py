import pygame 
pygame.init()
screen = pygame.display.set_mode((600,600))

class Circle:
    def __init__(self,radius,color,position,width):
        self.radius=radius
        self.color=color
        self.position=position
        self.width=width
        self.screen=screen


    def draw(self):
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)

redcircle = Circle(40,'red',(200,200),10)
bluecircle = Circle(50,'blue',(400,300),0)


while True:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            exit()
    screen.fill('white')
    redcircle.draw()
    bluecircle.draw()
    pygame.display.update() #it updates the screen