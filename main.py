import pygame
import sys
import random
from gtts import gTTS
import os
import time


pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("משחקי למידה")

FONT = pygame.font.SysFont(None, 60)
SMALL_FONT = pygame.font.SysFont(None, 40)

WHITE = (255,255,255)
BLACK = (0,0,0)
BLUE = (0,102,204)
RED = (255,80,80)
GREEN = (0,200,120)
YELLOW = (255,215,0)

# ---------- קריינות ----------
def speak(text):
    filename = "voice.mp3"
    tts = gTTS(text=text, lang='iw')
    tts.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    # מחכים שיסיים לדבר
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

# ---------- עזרים ----------
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x,y))
    screen.blit(img, rect)

def button(text, x, y, w, h, color):
    rect = pygame.Rect(x,y,w,h)
    pygame.draw.rect(screen, color, rect, border_radius=15)
    draw_text(text, SMALL_FONT, BLACK, x+w//2, y+h//2)
    return rect

# ---------- משחק צורות ----------
def shapes_game():
    shapes = ["circle", "square", "triangle"]

    while True:
        current = random.choice(shapes)

        question = {
            "circle": "where is the circle?",
            "square": "where is the square?",
            "triangle": "where is the triangle?"
        }

        question_voice = {
            "circle": "איפה העיגול?",
            "square": "איפה הריבוע?",
            "triangle": "איפה המשולש?"
        }


        speak(question_voice[current])

        waiting = True
        while waiting:
            screen.fill(WHITE)
            draw_text(question[current], FONT, BLACK, WIDTH//2, 50)

            circle_rect = pygame.draw.circle(screen, BLUE, (200, 250), 60)
            square_rect = pygame.draw.rect(screen, RED, (350, 190, 120, 120))
            triangle_rect = pygame.draw.polygon(screen, GREEN, [(600, 320), (540,180), (660,180)])

            back_btn = button("back", 10, 10, 120, 50, YELLOW)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if back_btn.collidepoint(event.pos):
                        return

                    correct = (
                        (current == "circle" and circle_rect.collidepoint(event.pos)) or
                        (current == "square" and square_rect.collidepoint(event.pos)) or
                        (current == "triangle" and triangle_rect.collidepoint(event.pos))
                    )

                    if correct:
                        speak("כל הכבוד!")
                        waiting = False

            pygame.display.flip()

# ---------- משחק מספרים ----------
def numbers_game():
    while True:
        number = random.randint(1,5)
        speak(f"כמה עיגולים יש")

        waiting = True
        while waiting:
            screen.fill(WHITE)
            draw_text(f"How many circles do you see?", FONT, BLACK, WIDTH//2, 80)

            for i in range(number):
                pygame.draw.circle(screen, BLUE, (150 + i*100, 250), 30)

            buttons = []
            for i in range(1,6):
                btn = button(str(i), 150 + (i-1)*100, 350, 60, 60, GREEN)
                buttons.append((btn, i))

            back_btn = button("back", 10, 10, 120, 50, YELLOW)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if back_btn.collidepoint(event.pos):
                        return

                    for btn, val in buttons:
                        if btn.collidepoint(event.pos):
                            if val == number:
                                speak("כל הכבוד!")
                                waiting = False

            pygame.display.flip()

# ---------- משחק צבעים ----------
def matching_game():
    while True:
        correct = random.choice(["red", "blue","yellow"])
        translate_colors = {
            "red": "אדום",
            "blue": "כחול",
            "yellow": "צהוב"
        }

        speak(f"בחר צבע {translate_colors[correct]}")

        waiting = True
        while waiting:
            screen.fill(WHITE)
            draw_text("choose the right color", FONT, BLACK, WIDTH//2, 80)

            red_btn = button("red", 150, 200, 150, 100, RED)
            blue_btn = button("blue", 350, 200, 150, 100, BLUE)
            yellow_btn = button("yellow", 550, 200, 150, 100, YELLOW)

            back_btn = button("back", 10, 10, 120, 50, YELLOW)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if back_btn.collidepoint(event.pos):
                        return

                    if correct == "red" and red_btn.collidepoint(event.pos):
                        speak("כל הכבוד!")
                        waiting = False

                    if correct == "blue" and blue_btn.collidepoint(event.pos):
                        speak("כל הכבוד!")
                        waiting = False

                    if correct == "yellow" and yellow_btn.collidepoint(event.pos):
                        speak("כל הכבוד!")
                        waiting = False

            pygame.display.flip()


def main_menu():
    speak("ברוכים הבאים למשחק")

    while True:
        screen.fill(WHITE)
        draw_text("learning game", FONT, BLACK, WIDTH//2, 100)

        btn1 = button("shapes", 300, 180, 200, 80, BLUE)
        btn2 = button("numbers", 300, 280, 200, 80, GREEN)
        btn3 = button("colors", 300, 380, 200, 80, RED)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn1.collidepoint(event.pos):
                    shapes_game()

                if btn2.collidepoint(event.pos):
                    numbers_game()

                if btn3.collidepoint(event.pos):
                    matching_game()

        pygame.display.flip()

main_menu()