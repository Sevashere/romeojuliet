import pygame
import sys

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Romeo & Juliet: Fate")

# Colors
BLACK = (20, 20, 20)
WHITE = (240, 240, 240)
GRAY = (80, 80, 80)
RED = (180, 50, 50)

# Fonts (pixel-like)
font = pygame.font.SysFont("courier", 22)
small_font = pygame.font.SysFont("courier", 18)

# Button class
class Button:
    def __init__(self, text, x, y, w, h):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)

    def draw(self, surface):
        pygame.draw.rect(surface, GRAY, self.rect)
        label = small_font.render(self.text, True, WHITE)
        surface.blit(label, (self.rect.x + 10, self.rect.y + 10))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

# Game state
state = "intro"

# Story text dictionary
story = {
    "intro": "You are Juliet. Your fate is already written.",

    "party": "Your parents are hosting a grand feast tonight.",

    "party_forced": "You try to refuse, but your parents insist. You must attend.",

    "meet_romeo": "At the party, you meet Romeo. A Montague. You fall in love instantly.",

    "balcony": "Later that night, Romeo appears beneath your balcony.",

    "marriage": "You secretly consider marriage.",

    "tybalt": "Tybalt kills Mercutio. Romeo kills Tybalt and is banished.",

    "paris": "Your parents demand you marry Paris.",

    "potion": "You consider Friar Lawrence's potion plan.",

    "ending": "No matter your choices, fate leads to tragedy. Romeo and Juliet die, and the feud ends too late."
}

# Buttons
button1 = Button("", 100, 350, 250, 60)
button2 = Button("", 450, 350, 250, 60)

# Helper function to draw text

def draw_text(text):
    lines = []
    words = text.split(" ")
    line = ""

    for word in words:
        if font.size(line + word)[0] < WIDTH - 40:
            line += word + " "
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)

    y = 100
    for l in lines:
        rendered = font.render(l, True, WHITE)
        screen.blit(rendered, (20, y))
        y += 30

# Main loop
running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()

            if button1.clicked(pos):
                if state == "intro":
                    state = "party"

                elif state == "party":
                    state = "meet_romeo"

                elif state == "party_forced":
                    state = "meet_romeo"

                elif state == "meet_romeo":
                    state = "balcony"

                elif state == "balcony":
                    state = "marriage"

                elif state == "marriage":
                    state = "tybalt"

                elif state == "tybalt":
                    state = "paris"

                elif state == "paris":
                    state = "potion"

                elif state == "potion":
                    state = "ending"

            if button2.clicked(pos):
                if state == "party":
                    state = "party_forced"

                elif state == "meet_romeo":
                    state = "balcony"

                elif state == "balcony":
                    state = "marriage"

                elif state == "marriage":
                    state = "tybalt"

                elif state == "tybalt":
                    state = "paris"

                elif state == "paris":
                    state = "potion"

                elif state == "potion":
                    state = "ending"

    # Draw story text
    draw_text(story[state])

    # Set button text based on state
    if state == "intro":
        button1.text = "Begin"
        button2.text = ""

    elif state == "party":
        button1.text = "Go to the party"
        button2.text = "Refuse to go"

    elif state == "party_forced":
        button1.text = "Attend anyway"
        button2.text = ""

    elif state == "meet_romeo":
        button1.text = "Talk to Romeo"
        button2.text = "Avoid him"

    elif state == "balcony":
        button1.text = "Speak with him"
        button2.text = "Stay silent"

    elif state == "marriage":
        button1.text = "Marry Romeo"
        button2.text = "Wait"

    elif state == "tybalt":
        button1.text = "Defend Romeo"
        button2.text = "Stay loyal to family"

    elif state == "paris":
        button1.text = "Refuse Paris"
        button2.text = "Accept Paris"

    elif state == "potion":
        button1.text = "Take the potion"
        button2.text = "Refuse the plan"

    elif state == "ending":
        button1.text = "Restart"
        button2.text = ""

    # Draw buttons
    if button1.text:
        button1.draw(screen)
    if button2.text:
        button2.draw(screen)

    # Restart
    if state == "ending":
        if pygame.mouse.get_pressed()[0]:
            state = "intro"

    pygame.display.flip()

pygame.quit()
sys.exit()
