import pygame

# Classroom window dimensions
WIDTH = 1000
HEIGHT = 600

# Classroom colors
BACKGROUND_COLOR = (210, 215, 200)
TEXT_COLOR = (40, 40, 40)

# Load and resize the classroom background
classroom_background = pygame.image.load("background2.png")
classroom_background = pygame.transform.scale(
    classroom_background, (WIDTH, HEIGHT)
)

# Create fonts
title_font = pygame.font.Font(None, 60)
info_font = pygame.font.Font(None, 36)


def draw_classroom(screen, day, lives):
    """Draw the classroom screen."""

    # Draw the classroom background
    screen.blit(classroom_background, (0, 0))

    # Display the current day
    day_text = title_font.render(
        f"CLASSROOM - DAY {day}", True, TEXT_COLOR
    )

    day_rect = day_text.get_rect(center=(WIDTH // 2, 100))
    screen.blit(day_text, day_rect)

    # Display the remaining lives
    lives_text = info_font.render(
        f"Lives: {lives}/3", True, TEXT_COLOR
    )

    screen.blit(lives_text, (40, 30))

    # Draw a placeholder for the teacher
    teacher_rect = pygame.Rect(400, 200, 200, 250)
    pygame.draw.rect(screen, (150, 160, 175), teacher_rect)

    teacher_text = info_font.render(
        "TEACHER", True, TEXT_COLOR
    )

    teacher_text_rect = teacher_text.get_rect(
        center=teacher_rect.center
    )

    screen.blit(teacher_text, teacher_text_rect)
