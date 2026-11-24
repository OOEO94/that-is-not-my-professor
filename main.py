import pygame

pygame.init()

# Create the game window
screen = pygame.display.set_mode((1000,600))

# Import the classroom drawing function
from classroom import draw_classroom, start_classroom

# Set the game window title
pygame.display.set_caption("That's Not My Professor!")

# Load backgrounds
background1 = pygame.image.load("background1.jpeg")
background1 = pygame.transform.scale(background1, (1000,600))

background2 = pygame.image.load("background2.png")
background2 = pygame.transform.scale(background2, (1000,600))

# Button settings
button_start = pygame.Rect(350, 375, 300, 75)
button_instructions = pygame.Rect(350, 475, 300, 75)
button_return = pygame.Rect(850, 525, 100, 50)

font = pygame.font.Font(None, 50)
font_return = pygame.font.Font(None,30)

# Start on page 1
page = 1

# Game progress
day = 1
lives = 3

# Control the game frame rate
clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Detect mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                if page == 1 and button_start.collidepoint(event.pos):
                    # Start the classroom entrance animation
                    start_classroom()
                    page = 2
                    
                elif page == 1 and button_instructions.collidepoint(event.pos):
                    page = 3
                    
                elif page == 3 and button_return.collidepoint(event.pos):
                    page = 1

    # PAGE 1
    if page == 1:

        screen.blit(background1, (0, 0))

        pygame.draw.rect(screen, (148, 45, 24), button_start)

        text_start = font.render("PLAY", True, (74, 18, 7))
        text_rect_start = text_start.get_rect(center=button_start.center)

        screen.blit(text_start, text_rect_start)
        
        
        pygame.draw.rect(screen, (148, 45, 24), button_instructions)

        text_instructions = font.render("INSTRUCTIONS", True, (74, 18, 7))
        text_rect_instructions = text_instructions.get_rect(center=button_instructions.center)

        screen.blit(text_instructions, text_rect_instructions)


    # PAGE 2
    elif page == 2:

        # Draw the classroom using the imported function
        draw_classroom(screen, day, lives)
        
    elif page == 3:
        screen.blit(background2, (0, 0))
        pygame.draw.rect(screen, (148, 45, 24),(100,100, 800,400))
        
        pygame.draw.rect(screen, (148, 45, 24), button_return)

        text_return = font_return.render("RETURN", True, (74, 18, 7))
        text_rect_return = text_return.get_rect(center=button_return.center)

        screen.blit(text_return, text_rect_return)

    pygame.display.update()

    # Limit the game to 60 frames per second
    clock.tick(60)  

pygame.quit()