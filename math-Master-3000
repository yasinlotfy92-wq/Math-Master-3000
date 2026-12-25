
import pygame
import json
import os
import sys

# ==================================
# GAME CONTROLLER MASTER
# Version 1.0
# ==================================

pygame.init()
pygame.joystick.init()

try:
    pygame.display.set_caption("Game Controller Master")
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
except Exception:
    screen = pygame.display.set_mode((540, 800))

WIDTH, HEIGHT = screen.get_size()

clock = pygame.time.Clock()

FONT = pygame.font.Font(None, 30)
SMALL = pygame.font.Font(None, 23)
BIG = pygame.font.Font(None, 42)

BG = (15, 20, 32)
PANEL = (29, 38, 56)
BLUE = (45, 130, 255)
WHITE = (245, 248, 255)
GRAY = (155, 168, 190)
GREEN = (40, 205, 125)
RED = (235, 75, 75)

# Data storage

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "gcm_games.json")

games = []

def load_games():
    global games
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                games = [str(x) for x in data]
    except Exception:
        games = []

def save_games():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(games, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

load_games()

# Input states

keyboard_seen = False
mouse_seen = False
last_key = "None"

joystick = None
controller_name = "Not connected"
controller_buttons = 0
axis_x = 0.0
axis_y = 0.0

page = "home"
game_input = ""
message = ""

# ==================================
# DEVICE DETECTION
# ==================================

def refresh_controller():
    global joystick, controller_name

    pygame.joystick.quit()
    pygame.joystick.init()

    joystick = None
    controller_name = "Not connected"

    try:
        if pygame.joystick.get_count() > 0:
            joystick = pygame.joystick.Joystick(0)
            joystick.init()
            controller_name = joystick.get_name()
    except Exception:
        joystick = None

refresh_controller()

def update_controller():
    global axis_x, axis_y, controller_buttons

    if joystick is None:
        return

    try:
        if joystick.get_init():
            controller_buttons = joystick.get_numbuttons()

            if joystick.get_numaxes() >= 2:
                axis_x = joystick.get_axis(0)
                axis_y = joystick.get_axis(1)
    except Exception:
        pass

# ==================================
# DRAW FUNCTIONS
# ==================================

def draw_text(text, x, y, font=FONT, color=WHITE):
    image = font.render(str(text), True, color)
    screen.blit(image, (x, y))

def panel(x, y, w, h, color=PANEL):
    pygame.draw.rect(
        screen, color, (x, y, w, h), border_radius=16
    )

def button(text, x, y, w, h, color=BLUE):
    panel(x, y, w, h, color)
    image = FONT.render(text, True, WHITE)
    rect = image.get_rect(center=(x+w//2, y+h//2))
    screen.blit(image, rect)

def draw_header():
    draw_text("GAME CONTROLLER", 20, 20, BIG)
    draw_text("MASTER 1.0", 22, 65, SMALL, GRAY)

def draw_navigation():
    h = 65
    y = HEIGHT - h

    pygame.draw.rect(screen, PANEL, (0, y, WIDTH, h))

    items = [
        ("HOME", "home"),
        ("GAMES", "games"),
        ("CONTROLS", "controls")
    ]

    for i, (label, target) in enumerate(items):
        x = i * WIDTH // 3
        color = BLUE if page == target else GRAY
        draw_text(label, x + 12, y + 22, SMALL, color)

def draw_home():
    draw_header()

    y = 115

    panel(15, y, WIDTH-30, 190)
    draw_text("CONNECTED DEVICES", 30, y+15)

    # Gamepad
    draw_text("GAMEPAD:", 30, y+55, SMALL)
    color = GREEN if joystick else RED
    draw_text(controller_name, 155, y+55, SMALL, color)

    # Keyboard
    draw_text("KEYBOARD:", 30, y+95, SMALL)
    draw_text(
        "Input detected" if keyboard_seen else "Not detected yet",
        155, y+95, SMALL,
        GREEN if keyboard_seen else GRAY
    )

    # Mouse
    draw_text("MOUSE:", 30, y+135, SMALL)
    draw_text(
        "Input detected" if mouse_seen else "Not detected yet",
        155, y+135, SMALL,
        GREEN if mouse_seen else GRAY
    )

    button(
        "REFRESH DEVICES",
        25, y+205, WIDTH-50, 55
    )

    y += 285

    panel(15, y, WIDTH-30, 130)
    draw_text("MY GAMES", 30, y+15)
    draw_text(
        "Registered games: " + str(len(games)),
        30, y+55, SMALL, GRAY
    )
    button("OPEN GAMES", 25, y+150, WIDTH-50, 55)

    draw_navigation()

def draw_games():
    draw_header()

    y = 115
    panel(15, y, WIDTH-30, 145)

    draw_text("ADD A GAME", 30, y+15)
    draw_text("Tap the input area and type a name.", 30, y+50, SMALL, GRAY)

    pygame.draw.rect(
        screen, (45, 55, 75),
        (25, y+85, WIDTH-50, 45),
        border_radius=9
    )

    draw_text(
        game_input if game_input else "Game name...",
        35, y+97, SMALL,
        WHITE if game_input else GRAY
    )

    button("ADD GAME", 25, y+160, WIDTH-50, 50)

    y += 230

    draw_text("YOUR GAME LIST", 25, y)

    y += 40

    visible = games[:]

    if not visible:
        draw_text("No games added yet.", 30, y, SMALL, GRAY)

    for i, name in enumerate(visible):
        row_y = y + i * 58

        if row_y + 50 > HEIGHT - 90:
            draw_text("More games are saved.", 30, row_y, SMALL, GRAY)
            break

        panel(20, row_y, WIDTH-40, 48)

        draw_text(name[:25], 35, row_y+13, SMALL)

        draw_text(
            "X", WIDTH-50, row_y+13, SMALL, RED
        )

    draw_navigation()

def draw_controls():
    draw_header()

    y = 115

    panel(15, y, WIDTH-30, 105)

    draw_text("CONTROLLER STATUS", 30, y+15)
    draw_text(
        controller_name,
        30, y+55, SMALL,
        GREEN if joystick else RED
    )

    y += 125

    panel(15, y, WIDTH-30, 180)

    draw_text("JOYSTICK INPUT TEST", 30, y+15, SMALL)

    cx = WIDTH // 2
    cy = y + 110

    pygame.draw.circle(screen, GRAY, (cx, cy), 48, 3)

    px = int(cx + axis_x * 32)
    py = int(cy + axis_y * 32)

    pygame.draw.circle(screen, BLUE, (px, py), 14)

    draw_text(
        "X: " + str(round(axis_x, 2)),
        30, y+145, SMALL, GRAY
    )

    draw_text(
        "Y: " + str(round(axis_y, 2)),
        WIDTH-130, y+145, SMALL, GRAY
    )

    y += 200

    panel(15, y, WIDTH-30, 125)

    draw_text("BUTTON INFORMATION", 30, y+15)
    draw_text(
        "Buttons: " + str(controller_buttons),
        30, y+55, SMALL
    )
    draw_text(
        "Last keyboard key: " + last_key,
        30, y+85, SMALL, GRAY
    )

    y += 145

    panel(15, y, WIDTH-30, 125)

    draw_text("CONTROL MAPPING PREVIEW", 30, y+15)
    draw_text("UP / DOWN / LEFT / RIGHT", 30, y+55, SMALL)
    draw_text("CAMERA JOYSTICK: INPUT TEST", 30, y+85, SMALL, GRAY)

    draw_navigation()

# ==================================
# MAIN LOOP
# ==================================

running = True

while running:

    screen.fill(BG)

    update_controller()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            keyboard_seen = True
            last_key = pygame.key.name(event.key)

            if event.key == pygame.K_ESCAPE:
                running = False

            elif page == "games":
                if event.key == pygame.K_BACKSPACE:
                    game_input = game_input[:-1]

                elif event.key == pygame.K_RETURN:
                    if game_input.strip():
                        games.append(game_input.strip())
                        save_games()
                        game_input = ""
                        message = "Game saved"

        elif event.type == pygame.TEXTINPUT:
            if page == "games":
                game_input += event.text

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_seen = True

            mx, my = event.pos

            # Bottom navigation
            if my >= HEIGHT - 65:
                if mx < WIDTH // 3:
                    page = "home"
                elif mx < 2 * WIDTH // 3:
                    page = "games"
                else:
                    page = "controls"

            elif page == "home":

                if 320 <= my <= 390:
                    refresh_controller()

                elif my >= 450:
                    page = "games"

            elif page == "games":

                if 200 <= my <= 260:
                    pygame.key.start_text_input()

                elif 270 <= my <= 330:
                    if game_input.strip():
                        games.append(game_input.strip())
                        save_games()
                        game_input = ""
                        pygame.key.stop_text_input()

                else:
                    start_y = 385

                    for i in range(len(games)):
                        row_y = start_y + i * 58

                        if row_y <= my <= row_y + 50:
                            if mx >= WIDTH - 75:
                                games.pop(i)
                                save_games()
                            break

    # Controller hotplug refresh
    try:
        if pygame.joystick.get_count() > 0:
            if joystick is None:
                refresh_controller()
        elif joystick is not None:
            refresh_controller()
    except Exception:
        pass

    if page == "home":
        draw_home()

    elif page == "games":
        draw_games()

    elif page == "controls":
        draw_controls()

    pygame.display.flip()
    clock.tick(30)

pygame.key.stop_text_input()
pygame.quit()
sys.exit()
