def draw_ending(screen, won, points, font, small_font):
    screen.fill((30, 30, 40))

    if won:
        message = "You passed! Final exam: 101%"
    else:
        message = "Game over! You ran out of lives."

    title_text = font.render(message, True, (255, 255, 255))
    points_text = small_font.render(f"Points: {points}", True, (255, 255, 255))

    screen.blit(title_text, title_text.get_rect(center=(500, 220)))
    screen.blit(points_text, points_text.get_rect(center=(500, 280)))