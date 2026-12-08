import pygame
import random

pygame.init()

# Create the game window
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption("That's Not My Professor")

pygame.mixer.init() #loading the sounds

click_sound = pygame.mixer.Sound("sounds/click.wav")
jumpscare_sound = pygame.mixer.Sound("sounds/jumpscare.wav")
correct_sound = pygame.mixer.Sound("sounds/correct.mp3")
incorrect_sound = pygame.mixer.Sound("sounds/incorrect.mp3")
click_sound.set_volume(0.4)
jumpscare_sound.set_volume(0.7)
correct_sound.set_volume(0.5)
incorrect_sound.set_volume(0.5)

jumpscare_duration_ms = int(jumpscare_sound.get_length() * 1000)
current_music = ""

# Load the teacher entrance silhouette image
teacher_animation_image = pygame.image.load(
    "teachers_animation.png"
).convert_alpha()

teacher_animation_image = pygame.transform.scale(
    teacher_animation_image, (140, 220)
)

ENTRANCE_DURATION = 2000
FADE_DURATION = 700

scene = "entrance"
scene_start_time = 0

silhouette_x = -140
silhouette_y = 210

# Load backgrounds
background1 = pygame.image.load("background1.jpeg")
background1 = pygame.transform.scale(background1, (1000,600))

background2 = pygame.image.load("background2.png")
background2 = pygame.transform.scale(background2, (1000,600))

background3 = pygame.image.load("classroom_closeup.jpg")
background3 = pygame.transform.scale(background3, (1000,600))

podium_overlay = pygame.image.load("podium_overlay.png")
podium_overlay = pygame.transform.scale(podium_overlay, (1000,600))

myp = pygame.image.load("myp.png")
myp = pygame.transform.scale(myp, (800,500))

schedule = pygame.image.load("schedule.png")
schedule = pygame.transform.scale(schedule, (800,500))

# Load Characters
Vitelli = pygame.image.load("Vitelli.png")
Vitelli = pygame.transform.scale(Vitelli, (400,550))

Vitelli_big = pygame.image.load("Vitelli big change.png")
Vitelli_big = pygame.transform.scale(Vitelli_big, (400,550))

Vitelli_small = pygame.image.load("Vitelli small change.png")
Vitelli_small = pygame.transform.scale(Vitelli_small, (400,540))


Rose = pygame.image.load("Rose.png")
Rose = pygame.transform.scale(Rose, (450,600))

Rose_big = pygame.image.load("Rose big change.png")
Rose_big = pygame.transform.scale(Rose_big, (450,600))

Rose_small = pygame.image.load("Rose small change.png")
Rose_small = pygame.transform.scale(Rose_small, (450,600))


Pendar = pygame.image.load("Pendar.png")
Pendar = pygame.transform.scale(Pendar, (425,550))

Pendar_big = pygame.image.load("Pendar_bigchange.png")
Pendar_big = pygame.transform.scale(Pendar_big, (400,600))
jumpscare_image = pygame.transform.scale(Pendar_big, (625, 900))
jumpscare_start = 0

Pendar_small = pygame.image.load("Pendar_smallchange.png")
Pendar_small = pygame.transform.scale(Pendar_small, (400,600))


Mo = pygame.image.load("Mo.png")
Mo = pygame.transform.scale(Mo, (460,530))

Mo_big = pygame.image.load("Mo_bigchange.png")
Mo_big = pygame.transform.scale(Mo_big, (450,590))

Mo_small = pygame.image.load("Mo_smallchange.png")
Mo_small = pygame.transform.scale(Mo_small, (450,610))


Kamkar = pygame.image.load("Kamkar.png")
Kamkar = pygame.transform.scale(Kamkar, (425,565))

Kamkar_big = pygame.image.load("Kamkar_bigchange.png")
Kamkar_big = pygame.transform.scale(Kamkar_big, (450,650))
Kamkar_big = pygame.transform.rotate(Kamkar_big, 1)

Kamkar_small = pygame.image.load("Kamkar_smallchange.png")
Kamkar_small = pygame.transform.scale(Kamkar_small, (450,625))


Ittisak = pygame.image.load("Ittisak.png")
Ittisak = pygame.transform.scale(Ittisak, (450,565))

Ittisak_big = pygame.image.load("Ittisak big change.png")
Ittisak_big = pygame.transform.scale(Ittisak_big, (450,560))

Ittisak_small = pygame.image.load("Ittisak small change.png")
Ittisak_small = pygame.transform.scale(Ittisak_small, (460,575))


Hamilton = pygame.image.load("Hamilton.png")
Hamilton = pygame.transform.scale(Hamilton, (473,585))
Hamilton = pygame.transform.rotate(Hamilton, -1.75)

Hamilton_big = pygame.image.load("Hamilton_bigchange.png")
Hamilton_big = pygame.transform.scale(Hamilton_big, (450,635))
Hamilton_big = pygame.transform.rotate(Hamilton_big, 1)

Hamilton_small = pygame.image.load("Hamilton_smallchange.png")
Hamilton_small = pygame.transform.scale(Hamilton_small, (450,610))
Hamilton_small= pygame.transform.rotate(Hamilton_small, -1.75)

# The Dictionary of the Teachers
professor_images = {
    "Vitelli": Vitelli,
    "Vitelli_big": Vitelli_big,
    "Vitelli_small": Vitelli_small,

    "Rose": Rose,
    "Rose_big": Rose_big,
    "Rose_small": Rose_small,

    "Pendar": Pendar,
    "Pendar_big": Pendar_big,
    "Pendar_small": Pendar_small,

    "Mo": Mo,
    "Mo_big": Mo_big,
    "Mo_small": Mo_small,

    "Kamkar": Kamkar,
    "Kamkar_big": Kamkar_big,
    "Kamkar_small": Kamkar_small,

    "Ittisak": Ittisak,
    "Ittisak_big": Ittisak_big,
    "Ittisak_small": Ittisak_small,

    "Hamilton": Hamilton,
    "Hamilton_big": Hamilton_big,
    "Hamilton_small": Hamilton_small
}

day = 1 

# A list for each prof and their changed version
Teacher_vitelli = ("Vitelli", "Vitelli_big", "Vitelli_small")
Teacher_rose = ("Rose", "Rose_big", "Rose_small")
Teacher_pendar = ("Pendar", "Pendar_big", "Pendar_small")
Teacher_mo = ("Mo", "Mo_big", "Mo_small")
Teacher_kamkar = ("Kamkar", "Kamkar_big", "Kamkar_small")
Teacher_ittisak = ("Ittisak", "Ittisak_big", "Ittisak_small") 
Teacher_hamilton= ("Hamilton", "Hamilton_big", "Hamilton_small")

# A list of the correct answers corresponding to the day
Day_one = ("Hamilton", "Rose", "Pendar", "Mo")
Day_two = ("Vitelli", "Ittisak", "Kamkar", "Mo")
Day_three = ("Pendar", "Rose", "Hamilton", "Rose")
Day_four = ("Vitelli", "Ittisak", "Kamkar", "Mo")
Day_five = ("Hamilton", "Vitelli", "Pendar", "Kamkar")

# Dictionary connecting professors to their versions
teachers = {
    "Vitelli": Teacher_vitelli,
    "Rose": Teacher_rose,
    "Pendar": Teacher_pendar,
    "Mo": Teacher_mo,
    "Kamkar": Teacher_kamkar,
    "Ittisak": Teacher_ittisak,
    "Hamilton": Teacher_hamilton
}

# All days
days = [Day_one, Day_two, Day_three, Day_four, Day_five]

# Generate professors and answers
day_number = 1

practice_professors = []
practice_answers = []

for day_list in days:

# Tuple for the answer and random professors picked
    random_professors = []
    answers = []

    for actual_prof in day_list:
    
        selected_prof = random.choice(teachers[actual_prof]) # Randomizer based on the teacher corresponding to the day

        random_professors.append(selected_prof) # adding the prof to the tuple

        if selected_prof == actual_prof: # Checkig if the professor is normal or not
            answers.append(True)
        else:
            answers.append(False)

    practice_professors.append(random_professors)
    practice_answers.append(answers)


# Button settings
button_start = pygame.Rect(350, 375, 300, 75)
button_instructions = pygame.Rect(350, 475, 300, 75)
button_return = pygame.Rect(850, 525, 100, 50)

# Classroom page buttons
button_info = pygame.Rect(25, 535, 100, 50)
button_back = pygame.Rect(830, 15, 150, 50)
button_report = pygame.Rect(850, 535, 125, 50)

# Other page return button
button_return2 = pygame.Rect(850, 525, 100, 50)
right_button = pygame.Rect(950,275, 25, 50)
left_button = pygame.Rect(50,275, 25, 50)

# Report buttons
button_approve = pygame.Rect(320, 520, 160, 50)
button_reject = pygame.Rect(520, 520, 160, 50)


# Use Pygame's default font for compatibility
font = pygame.font.Font(None, 50)
font_return = pygame.font.Font(None, 30)
font_bginfo = pygame.font.Font(None, 27)

title_font = pygame.font.Font(None, 60)
info_font = pygame.font.Font(None, 36)

# Colours
YELLOW = (191, 190, 150)
DARK_YELLOW = (140, 128, 80)
TEXT_COLOR = (74, 13, 13)

WIDTH = 1000
HEIGHT = 600

ENTRANCE_DURATION = 2000
FADE_DURATION = 700

scene = "entrance"
scene_start_time = 0

silhouette_x = -140
silhouette_y = 210

teacher_image = None

# Game progress
day = 1
professor_number = 0
lives = 3
points = 0
won = False
info = 1

# Function to draw buttons to reduce repetition
def draw_button(button, label):
    pygame.draw.rect(screen, (148, 45, 24), button)
    text = font_return.render(label, True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=button.center))

# Control the game frame rate
clock = pygame.time.Clock()

running = True


def start_classroom():
    global scene, scene_start_time

    scene = "entrance"
    scene_start_time = pygame.time.get_ticks()

# Prof in game
def draw_silhouette(screen, x, y):
    """Draw the teacher entrance placeholder image."""
    screen.blit(teacher_animation_image, (int(x), int(y)))

# Animation for classroom
def draw_classroom(screen, day, lives):

    global scene, scene_start_time

    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - scene_start_time

    # Scene 1: Teacher entrance
    if scene == "entrance":

    # Draw the classroom background during the entrance animation
        screen.blit(background2, (0, 0))

        progress = min(elapsed_time / ENTRANCE_DURATION, 1)
        x = silhouette_x + progress * 550

        draw_silhouette(screen, x, silhouette_y)

        if elapsed_time >= ENTRANCE_DURATION:
            scene = "fade"
            scene_start_time = current_time

    # Scene 2: Fade to black
    elif scene == "fade":

        # Keep the classroom background visible before fading
        screen.blit(background2, (0, 0))
        draw_silhouette(screen, 410, silhouette_y)

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(
            min(int(elapsed_time / FADE_DURATION * 255), 255)
        )
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        if elapsed_time >= FADE_DURATION:
            scene = "inspection"
            scene_start_time = current_time

    # Scene 3: Teacher inspection
    elif scene == "inspection":

        screen.blit(background3, (0, 0))

        # Get the professor for the current day and turn
        current_prof = practice_professors[day - 1][professor_number]
        
        # Get the actual Pygame image
        current_image = professor_images[current_prof]
        # Display professor
        screen.blit(current_image, (300, 0))
        
        screen.blit(podium_overlay, (0,0))

    # Display day and lives
    if page == 2:
        day_text = title_font.render(f"CLASSROOM - DAY {day}", True, TEXT_COLOR)
        day_rect = day_text.get_rect(center=(WIDTH // 2, 100))
        screen.blit(day_text, day_rect)

    #lives_text = info_font.render(f"Lives: {lives}/3", True, TEXT_COLOR)
    #screen.blit(lives_text, (40, 30))
    

days_to_win = 5

# Point System
def check_guess(approved, teacher_is_real, points, lives):
    if approved == teacher_is_real:
        points += 1
    else:
        lives -= 1
    return points, lives

# The final page that tells if won or not
def draw_ending(screen, won, points, font, small_font):
    screen.fill((30, 30, 40))

    if won == True:
        message = "You passed! Final exam: 101%"
        message_2 = "CONGRADULATIONS"
    else:
        message = "Game over!"
        message_2 = "You failed all your exams, you need to retake 1A!"
        

    title_text = font.render(message, True, (255, 255, 255))
    title_text2 = font.render(message_2, True, (255, 255, 255))
    points_text = small_font.render(f"Points: {points}", True, (255, 255, 255))

    screen.blit(title_text, title_text.get_rect(center=(500, 220)))
    screen.blit(title_text2, title_text2.get_rect(center=(500, 260)))
    screen.blit(points_text, points_text.get_rect(center=(500, 330)))


# Start on page 1
page = 1

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Detect mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                page_before_click = page
                info_before_click = info
                guess_submitted = False

                # Main menu buttons
                if page == 1 and button_start.collidepoint(event.pos):
                    day = 1
                    professor_number = 0
                    lives = 3
                    points = 0
                    page = 2
                    practice_professors.clear()
                    practice_answers.clear()
                    for day_list in days:
                        random_professors = []
                        answers = []
                        for actual_prof in day_list:
                            selected_prof = random.choice(teachers[actual_prof])
                            random_professors.append(selected_prof)
                            answers.append(selected_prof == actual_prof)
                
                        practice_professors.append(random_professors)
                        practice_answers.append(answers)
                    start_classroom()

                # Instruction page
                elif page == 1 and button_instructions.collidepoint(event.pos):
                    page = 3

                # Start game
                elif page == 2:
                    page = 4

                # Instructions return button
                elif page == 3 and button_return.collidepoint(event.pos):
                    page = 1

                # Classroom buttons
                elif page == 4 and button_info.collidepoint(event.pos):
                    page = 5

                elif page == 4 and button_back.collidepoint(event.pos):
                    page = 7

                elif page == 4 and button_report.collidepoint(event.pos):
                    if scene == "inspection":
                        page = 6

                # Info page return button
                elif page == 5 and button_return2.collidepoint(event.pos):
                    page = 4
                    
                elif page == 5 and left_button.collidepoint(event.pos):
                    info = 1
                    
                elif page == 5 and right_button.collidepoint(event.pos):
                    info = 2

                # Next page return button
                elif page == 6 and button_return2.collidepoint(event.pos):
                    page = 4
                    
                elif page == 6 and scene == "inspection":
                    
                    clicked_approve = button_approve.collidepoint(event.pos)
                    clicked_reject = button_reject.collidepoint(event.pos)
                
                    if clicked_approve or clicked_reject:
                        guess_submitted = True

                        # Get answer for current professor
                        teacher_is_real = practice_answers[day - 1][professor_number]
                
                        previous_points = points
                        points, lives = check_guess(
                            clicked_approve, teacher_is_real, points, lives
                        )

                        click_sound.stop()
                        correct_sound.stop()
                        incorrect_sound.stop()
                        if points > previous_points:
                            correct_sound.play()
                        else:
                            incorrect_sound.play()
                
                        if lives <= 0:
                            won = False
                            pygame.mixer.music.pause()
                            jumpscare_sound.play()
                            jumpscare_start = pygame.time.get_ticks()
                            page = 9
                
                        elif day == days_to_win and professor_number == 3:
                            won = True
                            page = 8
                
                        else:
                            if professor_number < 3:
                                professor_number += 1
                
                            else:
                                professor_number = 0
                                day += 1
                
                            start_classroom()
                            page = 4
                            
                #setting return button 
                elif page == 7 and button_return2.collidepoint(event.pos):
                    page = 4
                    
                elif page == 7 and button_instructions.collidepoint(event.pos):
                    page = 1
                    
                elif page == 7 and button_start.collidepoint(event.pos):
                    page = 2
                    day = 1
                    professor_number = 0
                    lives = 3
                    points = 0
                    practice_professors.clear()
                    practice_answers.clear()
                    for day_list in days:
                        random_professors = []
                        answers = []
                        for actual_prof in day_list:
                            selected_prof = random.choice(teachers[actual_prof])
                            random_professors.append(selected_prof)
                            answers.append(selected_prof == actual_prof)
                        practice_professors.append(random_professors)
                        practice_answers.append(answers)
                    page = 2
                    start_classroom()
                    
                #Ending Page buttons   
                elif page == 8 and button_return.collidepoint(event.pos):
                    page = 1
                    
                elif page == 8 and button_start.collidepoint(event.pos):
                    page = 2
                    day = 1
                    professor_number = 0
                    lives = 3
                    points = 0
                    practice_professors.clear()
                    practice_answers.clear()
                    for day_list in days:
                        random_professors = []
                        answers = []
                        for actual_prof in day_list:
                            selected_prof = random.choice(teachers[actual_prof])
                            random_professors.append(selected_prof)
                            answers.append(selected_prof == actual_prof)
                        practice_professors.append(random_professors)
                        practice_answers.append(answers)
                    page = 2
                    start_classroom()

                if not guess_submitted and page_before_click != 2 and page != 9:
                    if page != page_before_click or info != info_before_click:
                        click_sound.stop()
                        click_sound.play()
    # MAIN MENU
    if page == 1:

        screen.blit(background1, (0, 0))

        pygame.draw.rect(screen, (148, 45, 24), button_start)

        text_start = font.render("PLAY", True, (74, 13, 13))
        text_rect_start = text_start.get_rect(center=button_start.center)

        screen.blit(text_start, text_rect_start)

        pygame.draw.rect(screen, (148, 45, 24), button_instructions)

        text_instructions = font.render("INSTRUCTIONS", True, (74, 13, 13))
        text_rect_instructions = text_instructions.get_rect(center=button_instructions.center)

        screen.blit(text_instructions, text_rect_instructions)


    # CLASSROOM PAGE
    elif page == 2:
        screen.blit(background2, (0, 0))
        draw_classroom(screen, day, lives)
        
        status = "Day " + str(day) + "/" + str(days_to_win)
        status += "    Lives: " + str(lives)
        status += "    Points: " + str(points)
        status_text = font_return.render(status, True, (255, 255, 255))
        pygame.draw.rect(screen, (30, 30, 40), (10, 10, 325, 40))
        screen.blit(status_text, (20, 20))


    # INSTRUCTIONS / BACKGROUND
    elif page == 3:
        screen.blit(background2, (0, 0))
        
        pygame.draw.rect(screen, DARK_YELLOW,(100, 100, 800, 400))
        
        pygame.draw.rect(screen, DARK_YELLOW, button_return)

        text_return = font_return.render("RETURN", True, YELLOW)
        text_rect_return = text_return.get_rect(center=button_return.center)
        
        # Background information text
        bginfo = [
            "It's a typical Monday morning. You arrive at your first class at 8:30 a.m. sharp,",
            "ready to start your day. But something seems a little fishy... and it's not the",
            "smell of your classmates!"
            "",
            "As the day goes on, you begin to notice that something isn't quite right. Some of",
            "the people standing at the front of your classrooms aren't actually your professors!",
            "",
            "Inspired by the horror simulation indie game \"That's Not My Neighbor\", your mission",
            "is to identify which professors are real and which are impostors.",
            "",
            "Use the \"Meet Your Prof information\" page and your class schedule to verify each",
            "professor's identity. If they match, stay awake and learn something! If not, report",
            "them to the FPE (Fake Professor Exterminators)!",
            "",
            "Trust your instincts. Not everyone belongs in your classroom."
        ]
        y = 130
        for line in bginfo:
            text_bginfo = font_bginfo.render(line, True, YELLOW)
            screen.blit(text_bginfo, (130, y))
            y += 25

        screen.blit(text_return, text_rect_return)

    # Main Game Page
    elif page == 4:
        
        screen.blit(background3, (0, 0))
        draw_classroom(screen, day, lives)
        
        # INFO BUTTON
        pygame.draw.rect(screen, DARK_YELLOW, button_info)

        text_info = info_font.render("INFO", True, YELLOW)
        text_rect_info = text_info.get_rect(center=button_info.center)

        screen.blit(text_info, text_rect_info)

        # BACK BUTTON
        pygame.draw.rect(screen, DARK_YELLOW, button_back)

        text_back = info_font.render("SETTINGS", True, YELLOW)
        text_rect_back = text_back.get_rect(center=button_back.center)

        screen.blit(text_back, text_rect_back)

        # NEXT PAGE BUTTON
        pygame.draw.rect(screen, DARK_YELLOW, button_report)

        text_next = info_font.render("REPORT", True, YELLOW)
        text_rect_next = text_next.get_rect(center=button_report.center)

        screen.blit(text_next, text_rect_next)
        
        # DISPLAY GAME SCORES
        status = "Day " + str(day) + "/" + str(days_to_win)
        status += "    Lives: " + str(lives)
        status += "    Points: " + str(points)
    
        status_text = font_return.render(status, True, (255, 255, 255))
    
        pygame.draw.rect(screen, (30, 30, 40), (10, 10, 325, 40))
        screen.blit(status_text, (20, 20))
        

    # INFO PAGE
    elif page == 5:

        screen.blit(background3, (0, 0))
        if info == 1:
            screen.blit(myp, (100,50))
            pygame.draw.rect(screen, YELLOW, right_button)
            text_right = font_return.render(">", True, DARK_YELLOW)
            text_rect_right = text_right.get_rect(center=right_button.center)
            screen.blit(text_right, text_rect_right)
        else:
            screen.blit(schedule, (100,50))
            pygame.draw.rect(screen, YELLOW, left_button)
            text_left = font_return.render("<", True, DARK_YELLOW)
            text_rect_left = text_left.get_rect(center=left_button.center)
            screen.blit(text_left, text_rect_left)
            
        pygame.draw.rect(screen, DARK_YELLOW, button_return2)

        text_return = font_return.render("RETURN", True, YELLOW)
        text_rect_return = text_return.get_rect(center=button_return2.center)

        screen.blit(text_return, text_rect_return)

    # Report Page
    elif page == 6:
        # Keep original classroom background
        screen.blit(background3, (0, 0))
        
        # Get the professor for the current day and turn
        current_prof = practice_professors[day - 1][professor_number]
        
        # Get the actual Pygame image
        current_image = professor_images[current_prof]
        # Display professor
        screen.blit(current_image, (300, 0))
        
        # Keep teacher and podium
        screen.blit(podium_overlay, (0, 0))
        
        pygame.draw.rect(screen, (45, 148, 50), button_approve)
        text_approve = font_return.render("APPROVE", True, (255, 255, 255))
        screen.blit(text_approve, text_approve.get_rect(center=button_approve.center))
        
        pygame.draw.rect(screen, (148, 45, 24), button_reject)
        text_reject = font_return.render("REJECT", True, (255, 255, 255))
        screen.blit(text_reject, text_reject.get_rect(center=button_reject.center))

        pygame.draw.rect(screen, DARK_YELLOW, button_return2)

        text_return = font_return.render("RETURN", True, YELLOW)
        text_rect_return = text_return.get_rect(center=button_return2.center)

        screen.blit(text_return, text_rect_return)

    # Setting Page
    elif page == 7:
        screen.blit(background3, (0, 0))
        screen.blit(Ittisak_big, (275, 0))
        
        draw_button(button_start, "RESTART")
        draw_button(button_instructions, "MENU")
        
        pygame.draw.rect(screen, DARK_YELLOW, button_return2)

        text_return = font_return.render("RETURN", True, YELLOW)
        text_rect_return = text_return.get_rect(center=button_return2.center)

        screen.blit(text_return, text_rect_return)

    # Ending Page
    elif page == 8: 
        draw_ending(screen, won, points, font, font_return)
        draw_button(button_start, "RESTART")
        draw_button(button_return, "MENU")

    # Jumpscare Page
    elif page == 9:
        screen.fill((35, 0, 0))
        image_rect = jumpscare_image.get_rect(midtop=(screen.get_width() // 2, 0))
        screen.blit(jumpscare_image, image_rect)

        elapsed_time = pygame.time.get_ticks() - jumpscare_start
        if elapsed_time >= jumpscare_duration_ms:
            jumpscare_sound.stop()
            pygame.mixer.music.unpause()
            page = 8

    if page in (1, 3):
        next_music = "sounds/main.mp3"
    else:
        next_music = "sounds/game.mp3"

    if next_music != current_music:
        pygame.mixer.music.load(next_music)
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play(-1)
        current_music = next_music
        
# Limit the game to 60 frames per second
    clock.tick(60)  
    pygame.display.update()
pygame.quit()