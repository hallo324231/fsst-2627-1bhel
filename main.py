import pygame 

pygame.init()

#fenster erstellen 
resolution = (1024, 768)
pygame.display.set_mode(resolution)

#player (object)
player = pygame.Rect(20, 20, 100, 100)




#gamelop
while True:  
    
    #event handler 
    events = pygame.event.get()
    for event in events :
       if event.type == 256 :
           exit()


    #makeframe
    