days_to_win = 5

def check_guess(approved, teacher_is_real, points, lives):
    if approved == teacher_is_real:
        points += 1
    else:
        lives -= 1
    return points, lives