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

    def growcircle(self,r):
        self.radius=self.radius+r
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)

bluecircle = Circle(10,'blue',(300,300),0)



while True:
    for i in pygame.event.get():
        if i.type==pygame.MOUSEBUTTONDOWN:# when mouse is pressed this event is generated
            screen.fill('white')
            bluecircle.draw()
            pygame.display.update()
        elif i.type==pygame.MOUSEBUTTONUP:# when mouse is released this event is generated       
            screen.fill('white')
            bluecircle.growcircle(10)
            pygame.display.update()
        if i.type==pygame.QUIT:
            exit()

    pygame.display.update() #it updates the screen