# import pygame
# import random
# import sys
# import os

# pygame.init()

# # Screen
# WIDTH, HEIGHT = 1000, 500
# SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Epic Dinosaur Game")

# # Load assets
# ASSETS = "assets"
# def load_img(name):
#     return pygame.image.load(os.path.join(ASSETS, name)).convert_alpha()

# dino_run = [load_img("dino_run1.png"), load_img("dino_run2.png")]
# dino_crouch = [load_img("dino_crouch1.png"), load_img("dino_crouch2.png")]
# dino_flip = load_img("dino_flip.png")
# background_img = load_img("background.png")
# ground_img = load_img("ground.png")
# cactus_img = load_img("cactus.png")
# bird_img = load_img("bird.png")

# # Sounds
# jump_sound = pygame.mixer.Sound(os.path.join(ASSETS, "jump.wav"))
# crash_sound = pygame.mixer.Sound(os.path.join(ASSETS, "crash.wav"))
# pygame.mixer.music.load(os.path.join(ASSETS, "background.mp3"))
# pygame.mixer.music.play(-1)  # Loop forever

# clock = pygame.time.Clock()

# # Dino settings
# dino_x, dino_y = 100, HEIGHT - 120
# dino_vel_y = 0
# gravity = 1
# is_jumping = False
# is_crouching = False
# is_flipping = False
# flip_timer = 0
# anim_index = 0

# # Game speed
# game_speed = 8

# # Background scrolling
# bg_x = 0
# ground_x = 0

# # Obstacles
# obstacles = []
# spawn_timer = 0

# def spawn_obstacle():
#     if random.choice([True, False]):
#         # Cactus
#         obstacles.append(cactus_img.get_rect(midbottom=(WIDTH, HEIGHT - 50)))
#     else:
#         # Bird (flying)
#         height_choice = random.choice([HEIGHT - 150, HEIGHT - 200])
#         obstacles.append(bird_img.get_rect(midbottom=(WIDTH, height_choice)))

# def draw_background():
#     global bg_x, ground_x
#     SCREEN.blit(background_img, (bg_x, 0))
#     SCREEN.blit(background_img, (bg_x + WIDTH, 0))
#     SCREEN.blit(ground_img, (ground_x, HEIGHT - 50))
#     SCREEN.blit(ground_img, (ground_x + WIDTH, HEIGHT - 50))

#     bg_x -= 1
#     ground_x -= game_speed

#     if bg_x <= -WIDTH:
#         bg_x = 0
#     if ground_x <= -WIDTH:
#         ground_x = 0

# def draw_dino():
#     global anim_index
#     if is_flipping:
#         SCREEN.blit(dino_flip, (dino_x, dino_y))
#     elif is_crouching:
#         SCREEN.blit(dino_crouch[anim_index // 5], (dino_x, dino_y + 20))
#     else:
#         SCREEN.blit(dino_run[anim_index // 5], (dino_x, dino_y))

#     anim_index += 1
#     if anim_index >= 10:
#         anim_index = 0

# def game_loop():
#     global dino_y, dino_vel_y, is_jumping, is_crouching, is_flipping, flip_timer, game_speed, spawn_timer

#     score = 0
#     running = True

#     while running:
#         SCREEN.fill((255, 255, 255))
#         draw_background()

#         # Events
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 sys.exit()

#             if event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_SPACE and not is_jumping:
#                     dino_vel_y = -15
#                     is_jumping = True
#                     jump_sound.play()
#                 elif event.key == pygame.K_UP:
#                     is_crouching = True
#                 elif event.key == pygame.K_DOWN:
#                     game_speed += 3
#                 elif event.key == pygame.K_RIGHT and not is_flipping:
#                     dino_vel_y = -15
#                     is_flipping = True
#                     flip_timer = 20

#             if event.type == pygame.KEYUP:
#                 if event.key == pygame.K_UP:
#                     is_crouching = False
#                 elif event.key == pygame.K_DOWN:
#                     game_speed -= 3

#         # Dino physics
#         dino_y += dino_vel_y
#         dino_vel_y += gravity
#         if dino_y >= HEIGHT - 120:
#             dino_y = HEIGHT - 120
#             is_jumping = False

#         if is_flipping:
#             flip_timer -= 1
#             if flip_timer <= 0:
#                 is_flipping = False

#         # Obstacles
#         spawn_timer += 1
#         if spawn_timer > 90:
#             spawn_obstacle()
#             spawn_timer = 0

#         for obs in obstacles[:]:
#             obs.x -= game_speed
#             if "bird" in str(obs):  # crude check, just for illustration
#                 SCREEN.blit(bird_img, obs)
#             else:
#                 SCREEN.blit(cactus_img, obs)

#             if obs.right < 0:
#                 obstacles.remove(obs)

#             dino_rect = pygame.Rect(dino_x, dino_y, 60, 80)
#             if obs.colliderect(dino_rect) and not is_flipping:
#                 crash_sound.play()
#                 print(f"Game Over! Score: {score}")
#                 pygame.quit()
#                 sys.exit()

#         # Draw dino
#         draw_dino()

#         # Score
#         score += 1
#         font = pygame.font.SysFont(None, 36)
#         SCREEN.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 10))

#         pygame.display.update()
#         clock.tick(30)

# if __name__ == "__main__":
#     game_loop()
######################################################################################

# import pygame
# import random
# import sys
# import os

# pygame.init()

# # Screen
# WIDTH, HEIGHT = 1000, 500
# SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Epic Dinosaur Game")

# # Load assets
# ASSETS = "assets"
# def load_img(name):
#     path = os.path.join(ASSETS, name)
#     if os.path.exists(path):
#         return pygame.image.load(path).convert_alpha()
#     else:
#         # Fallback rectangle if image is missing
#         surf = pygame.Surface((50, 50), pygame.SRCALPHA)
#         surf.fill((200, 50, 50))
#         return surf

# dino_run = [load_img("dino_run1.png"), load_img("dino_run2.png")]
# dino_crouch = [load_img("dino_crouch1.png"), load_img("dino_crouch2.png")]
# dino_flip = load_img("dino_flip.png")
# background_img = load_img("background.png")
# ground_img = load_img("ground.png")
# cactus_img = load_img("cactus.png")
# bird_img = load_img("bird.png")

# # Audio (optional)
# def load_sound(name):
#     path = os.path.join(ASSETS, name)
#     if os.path.exists(path):
#         try:
#             return pygame.mixer.Sound(path)
#         except pygame.error:
#             print(f"Warning: could not load sound {name}")
#             return None
#     return None

# def play_sound(sound):
#     if sound:
#         sound.play()

# jump_sound = load_sound("jump.wav")
# crash_sound = load_sound("crash.wav")

# # Music (optional)
# bg_music_path = os.path.join(ASSETS, "background.mp3")
# if os.path.exists(bg_music_path):
#     try:
#         pygame.mixer.music.load(bg_music_path)
#         pygame.mixer.music.play(-1)
#     except pygame.error:
#         print("Warning: could not play background music")

# clock = pygame.time.Clock()

# # Dino settings
# dino_x, dino_y = 100, HEIGHT - 120
# dino_vel_y = 0
# gravity = 1
# is_jumping = False
# is_crouching = False
# is_flipping = False
# flip_timer = 0
# anim_index = 0

# # Game speed
# game_speed = 8

# # Background scrolling
# bg_x = 0
# ground_x = 0

# # Obstacles
# obstacles = []
# spawn_timer = 0

# def spawn_obstacle():
#     if random.choice([True, False]):
#         # Cactus
#         obstacles.append(cactus_img.get_rect(midbottom=(WIDTH, HEIGHT - 50)))
#     else:
#         # Bird (flying)
#         height_choice = random.choice([HEIGHT - 150, HEIGHT - 200])
#         obstacles.append(bird_img.get_rect(midbottom=(WIDTH, height_choice)))

# def draw_background():
#     global bg_x, ground_x
#     SCREEN.blit(background_img, (bg_x, 0))
#     SCREEN.blit(background_img, (bg_x + WIDTH, 0))
#     SCREEN.blit(ground_img, (ground_x, HEIGHT - 50))
#     SCREEN.blit(ground_img, (ground_x + WIDTH, HEIGHT - 50))

#     bg_x -= 1
#     ground_x -= game_speed

#     if bg_x <= -WIDTH:
#         bg_x = 0
#     if ground_x <= -WIDTH:
#         ground_x = 0

# def draw_dino():
#     global anim_index
#     if is_flipping:
#         SCREEN.blit(dino_flip, (dino_x, dino_y))
#     elif is_crouching:
#         SCREEN.blit(dino_crouch[anim_index // 5], (dino_x, dino_y + 20))
#     else:
#         SCREEN.blit(dino_run[anim_index // 5], (dino_x, dino_y))

#     anim_index += 1
#     if anim_index >= 10:
#         anim_index = 0

# def game_loop():
#     global dino_y, dino_vel_y, is_jumping, is_crouching, is_flipping, flip_timer, game_speed, spawn_timer

#     score = 0
#     running = True

#     while running:
#         SCREEN.fill((255, 255, 255))
#         draw_background()

#         # Events
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 sys.exit()

#             if event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_SPACE and not is_jumping:
#                     dino_vel_y = -15
#                     is_jumping = True
#                     play_sound(jump_sound)
#                 elif event.key == pygame.K_UP:
#                     is_crouching = True
#                 elif event.key == pygame.K_DOWN:
#                     game_speed += 3
#                 elif event.key == pygame.K_RIGHT and not is_flipping:
#                     dino_vel_y = -15
#                     is_flipping = True
#                     flip_timer = 20

#             if event.type == pygame.KEYUP:
#                 if event.key == pygame.K_UP:
#                     is_crouching = False
#                 elif event.key == pygame.K_DOWN:
#                     game_speed -= 3

#         # Dino physics
#         dino_y += dino_vel_y
#         dino_vel_y += gravity
#         if dino_y >= HEIGHT - 120:
#             dino_y = HEIGHT - 120
#             is_jumping = False

#         if is_flipping:
#             flip_timer -= 1
#             if flip_timer <= 0:
#                 is_flipping = False

#         # Obstacles
#         spawn_timer += 1
#         if spawn_timer > 90:
#             spawn_obstacle()
#             spawn_timer = 0

#         for obs in obstacles[:]:
#             obs.x -= game_speed
#             if obs.height > 60:
#                 SCREEN.blit(cactus_img, obs)
#             else:
#                 SCREEN.blit(bird_img, obs)

#             if obs.right < 0:
#                 obstacles.remove(obs)

#             dino_rect = pygame.Rect(dino_x, dino_y, 60, 80)
#             if obs.colliderect(dino_rect) and not is_flipping:
#                 play_sound(crash_sound)
#                 print(f"Game Over! Score: {score}")
#                 pygame.quit()
#                 sys.exit()

#         # Draw dino
#         draw_dino()

#         # Score
#         score += 1
#         font = pygame.font.SysFont(None, 36)
#         SCREEN.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 10))

#         pygame.display.update()
#         clock.tick(30)

# if __name__ == "__main__":
#     game_loop()

import pygame
import random
import sys
import os

pygame.init()

# Screen size (change to your preference)
WIDTH, HEIGHT = 1000, 500
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Epic Dinosaur Game")

ASSETS = "assets"

# -------- Image Loader with Auto-Scaling --------
def load_img(name, scale_factor_w=0.1, scale_factor_h=0.1):
    path = os.path.join(ASSETS, name)
    target_w = int(WIDTH * scale_factor_w)
    target_h = int(HEIGHT * scale_factor_h)

    if os.path.exists(path):
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.smoothscale(img, (target_w, target_h))
        return img
    else:
        surf = pygame.Surface((target_w, target_h), pygame.SRCALPHA)
        surf.fill((200, 50, 50))  # fallback red box
        return surf

# -------- Sound Loader (Optional) --------
def load_sound(name):
    path = os.path.join(ASSETS, name)
    if os.path.exists(path):
        try:
            return pygame.mixer.Sound(path)
        except pygame.error:
            print(f"Warning: could not load sound {name}")
    return None

def play_sound(sound):
    if sound:
        sound.play()

# -------- Asset Setup --------
dino_run = [load_img("dino_run1.png", 0.06, 0.16),
            load_img("dino_run2.png", 0.06, 0.16)]
dino_crouch = [load_img("dino_crouch1.png", 0.08, 0.12),
               load_img("dino_crouch2.png", 0.08, 0.12)]
dino_flip = load_img("dino_flip.png", 0.06, 0.16)

background_img = load_img("background.png", 1.0, 1.0)
ground_img = load_img("ground.png", 1.0, 0.1)

cactus_img = load_img("cactus.png", 0.04, 0.12)
bird_img = load_img("bird.png", 0.05, 0.08)

# -------- Audio --------
jump_sound = load_sound("jump.wav")
crash_sound = load_sound("crash.wav")

bg_music_path = os.path.join(ASSETS, "background.mp3")
if os.path.exists(bg_music_path):
    try:
        pygame.mixer.music.load(bg_music_path)
        pygame.mixer.music.play(-1)
    except pygame.error:
        print("Warning: could not play background music")

# -------- Game Variables --------
clock = pygame.time.Clock()
dino_x, dino_y = 100, HEIGHT - 120
dino_vel_y = 0
gravity = 1
is_jumping = False
is_crouching = False
is_flipping = False
flip_timer = 0
anim_index = 0

game_speed = 8

bg_x = 0
ground_x = 0

obstacles = []
spawn_timer = 0

# -------- Functions --------
def spawn_obstacle():
    if random.choice([True, False]):
        obstacles.append(cactus_img.get_rect(midbottom=(WIDTH, HEIGHT - 50)))
    else:
        height_choice = random.choice([HEIGHT - 150, HEIGHT - 200])
        obstacles.append(bird_img.get_rect(midbottom=(WIDTH, height_choice)))

def draw_background():
    global bg_x, ground_x
    SCREEN.blit(background_img, (bg_x, 0))
    SCREEN.blit(background_img, (bg_x + WIDTH, 0))
    SCREEN.blit(ground_img, (ground_x, HEIGHT - 50))
    SCREEN.blit(ground_img, (ground_x + WIDTH, HEIGHT - 50))

    bg_x -= 1
    ground_x -= game_speed

    if bg_x <= -WIDTH:
        bg_x = 0
    if ground_x <= -WIDTH:
        ground_x = 0

def draw_dino():
    global anim_index
    if is_flipping:
        SCREEN.blit(dino_flip, (dino_x, dino_y))
    elif is_crouching:
        SCREEN.blit(dino_crouch[anim_index // 5], (dino_x, dino_y + 20))
    else:
        SCREEN.blit(dino_run[anim_index // 5], (dino_x, dino_y))

    anim_index += 1
    if anim_index >= 10:
        anim_index = 0

# -------- Main Game Loop --------
def game_loop():
    global dino_y, dino_vel_y, is_jumping, is_crouching, is_flipping, flip_timer, game_speed, spawn_timer

    score = 0
    running = True

    while running:
        SCREEN.fill((255, 255, 255))
        draw_background()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not is_jumping:
                    dino_vel_y = -15
                    is_jumping = True
                    play_sound(jump_sound)
                elif event.key == pygame.K_UP:
                    is_crouching = True
                elif event.key == pygame.K_DOWN:
                    game_speed += 3
                elif event.key == pygame.K_RIGHT and not is_flipping:
                    dino_vel_y = -15
                    is_flipping = True
                    flip_timer = 20

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    is_crouching = False
                elif event.key == pygame.K_DOWN:
                    game_speed -= 3

        # Dino physics
        dino_y += dino_vel_y
        dino_vel_y += gravity
        if dino_y >= HEIGHT - 120:
            dino_y = HEIGHT - 120
            is_jumping = False

        if is_flipping:
            flip_timer -= 1
            if flip_timer <= 0:
                is_flipping = False

        # Spawn obstacles
        spawn_timer += 1
        if spawn_timer > 90:
            spawn_obstacle()
            spawn_timer = 0

        # Move obstacles
        for obs in obstacles[:]:
            obs.x -= game_speed
            if obs.height > HEIGHT * 0.1:
                SCREEN.blit(cactus_img, obs)
            else:
                SCREEN.blit(bird_img, obs)

            if obs.right < 0:
                obstacles.remove(obs)

            dino_rect = pygame.Rect(dino_x, dino_y, dino_run[0].get_width(), dino_run[0].get_height())
            if obs.colliderect(dino_rect) and not is_flipping:
                play_sound(crash_sound)
                print(f"Game Over! Score: {score}")
                pygame.quit()
                sys.exit()

        draw_dino()

        # Score
        score += 1
        font = pygame.font.SysFont(None, 36)
        SCREEN.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 10))

        pygame.display.update()
        clock.tick(30)

if __name__ == "__main__":
    game_loop()
