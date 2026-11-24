import pygame

pygame.init()

# Create the game window
screen = pygame.display.set_mode((1000,600))

# Import the classroom drawing function
import classroom
from ending import draw_ending
from game_logic import days_to_win, check_guess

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
points = 0

# Test answers for days 1 to 5. True means the professor is real.
practice_answers = [True, False, True, False, True]

button_approve = pygame.Rect(320, 520, 160, 50)
button_reject = pygame.Rect(520, 520, 160, 50)


def draw_button(button, label):
    pygame.draw.rect(screen, (148, 45, 24), button)
    text = font_return.render(label, True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=button.center))

# Control the game frame rate
clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if page in (1, 4, 5) and button_start.collidepoint(event.pos):
                day = 1
                lives = 3
                points = 0
                classroom.start_classroom()
                page = 2

            elif page == 1 and button_instructions.collidepoint(event.pos):
                page = 3

            elif page in (3, 4, 5) and button_return.collidepoint(event.pos):
                page = 1

            elif page == 2 and classroom.scene == "inspection":
                clicked_approve = button_approve.collidepoint(event.pos)
                clicked_reject = button_reject.collidepoint(event.pos)

                if clicked_approve or clicked_reject:
                    teacher_is_real = practice_answers[day - 1]
                    points, lives = check_guess(
                        clicked_approve, teacher_is_real, points, lives
                    )
                    if lives == 0:
                        page = 5
                    elif day == days_to_win:
                        page = 4
                    else:
                        day += 1
                        classroom.start_classroom()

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
        classroom.draw_classroom(screen, day, lives)
        status = "Day " + str(day) + "/" + str(days_to_win)
        status += "    Lives: " + str(lives)
        status += "    Points: " + str(points)
        status_text = font_return.render(status, True, (255, 255, 255))
        pygame.drgamaw.rect(screen, (30, 30, 40), (10, 10, 325, 40))
        screen.blit(status_text, (20, 20))

        if classroom.scene == "inspection":
            draw_button(button_approve, "APPROVE")
            draw_button(button_reject, "REJECT")
        
    elif page == 3:
        screen.blit(background2, (0, 0))
        pygame.draw.rect(screen, (148, 45, 24),(100,100, 800,400))
        
        pygame.draw.rect(screen, (148, 45, 24), button_return)

        text_return = font_return.render("RETURN", True, (74, 18, 7))
        text_rect_return = text_return.get_rect(center=button_return.center)

        screen.blit(text_return, text_rect_return)

    elif page == 4 or page == 5:
        draw_ending(screen, page == 4, points, font, font_return)
        draw_button(button_start, "RESTART")
        draw_button(button_return, "MENU")
    # Limit the game to 60 frames per second
    clock.tick(60)  
    pygame.display.update()
pygame.quit()