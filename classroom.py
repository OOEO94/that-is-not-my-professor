
import pygame

# Classroom window dimensions
WIDTH = 1000
HEIGHT = 600

# Animation durations in milliseconds
ENTRANCE_DURATION = 2000
FADE_DURATION = 700

# Classroom scene
scene = "entrance"
scene_start_time = 0

# Silhouette starting position
silhouette_x = -100
silhouette_y = 250

# Teacher holder
teacher_image = None

# Load full classroom background
classroom_background = pygame.image.load("background2.png")
classroom_background = pygame.transform.scale(
    classroom_background, (WIDTH, HEIGHT)
)

# Load close-up background
classroom_closeup = pygame.image.load("classroom_closeup.jpg")
classroom_closeup = pygame.transform.scale(
    classroom_closeup, (WIDTH, HEIGHT)
)

# Load podium overlay
podium_overlay = pygame.image.load("podium_overlay.png").convert_alpha()
podium_overlay = pygame.transform.scale(
    podium_overlay, (WIDTH, HEIGHT)
)


def start_classroom():
    """Reset the classroom animation."""

    global scene, scene_start_time

    scene = "entrance"
    scene_start_time = pygame.time.get_ticks()


def draw_silhouette(screen, x, y):
    """Draw a temporary teacher silhouette."""

    color = (75, 75, 75)

    # Head
    pygame.draw.circle(screen, color, (int(x + 40), y + 35), 30)

    # Body
    pygame.draw.rect(screen, color, (int(x + 10), y + 65, 60, 120))


def draw_teacher_holder(screen):
    """Draw a placeholder for the current teacher."""

    teacher_rect = pygame.Rect(350, 120, 300, 380)
    pygame.draw.rect(screen, (150, 160, 175), teacher_rect)

    font = pygame.font.Font(None, 40)
    text = font.render("TEACHER", True, (40, 40, 40))

    text_rect = text.get_rect(center=teacher_rect.center)
    screen.blit(text, text_rect)


def draw_classroom(screen, day, lives):
    """Update and draw the classroom scene."""

    # Allow the function to update the current scene and its start time
    global scene, scene_start_time

    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - scene_start_time

    # Scene 1: Teacher entrance
    if scene == "entrance":

        screen.blit(classroom_background, (0, 0))

        # Move silhouette from left to center
        progress = min(elapsed_time / ENTRANCE_DURATION, 1)
        x = -100 + progress * 550

        draw_silhouette(screen, x, silhouette_y)

        if elapsed_time >= ENTRANCE_DURATION:
            scene = "fade"
            scene_start_time = current_time

    # Scene 2: Fade to black
    elif scene == "fade":

        screen.blit(classroom_background, (0, 0))
        draw_silhouette(screen, 450, silhouette_y)

        # Create a black transparent surface
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(
            min(int(elapsed_time / FADE_DURATION * 255), 255)
        )
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        if elapsed_time >= FADE_DURATION:
            scene = "inspection"

    # Scene 3: Teacher inspection
    elif scene == "inspection":

        screen.blit(classroom_closeup, (0, 0))

        # Draw the teacher behind the podium
        draw_teacher_holder(screen)

        # Draw the podium in front
        screen.blit(podium_overlay, (0, 0))
