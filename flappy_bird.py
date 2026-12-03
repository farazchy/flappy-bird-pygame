# import os
# import random
# import pgzrun
# from pgzero.actor import Actor
#
# # ---- BACKGROUND & WINDOW SIZE ----
# # Create an Actor just to read the image size:
# background = Actor('background')
# WIDTH = background.width
# HEIGHT = background.height
#
# # ---- BIRD ----
# bird = Actor('bird')
# bird.x = WIDTH * 0.3        # a bit from the left
# bird.y = HEIGHT / 2
#
# gravity = 0.4
# bird_vy = 0
#
# # ---- TREE TRUNKS ----
# GAP_SIZE = 160
# NUM_PAIRS = 3
# MIN_SPEED = 2
# MAX_SPEED = 4
#
# pipes = []          # list of pipe-pair dicts
# score = 0
# game_over = False
#
#
# def create_pipe_pair(x_pos):
#     """Create one pair of trunks with random vertical position and random speed."""
#     center_y = random.randint(150, HEIGHT - 150)
#
#     top = Actor('bar_up')
#     bottom = Actor('bar_down')
#
#     top.midbottom = (x_pos, center_y - GAP_SIZE // 2)
#     bottom.midtop = (x_pos, center_y + GAP_SIZE // 2)
#
#     speed = random.uniform(MIN_SPEED, MAX_SPEED)
#
#     return {"top": top, "bottom": bottom, "speed": speed, "scored": False}
#
#
# def reset_game():
#     """Reset bird, pipes, score, and game state."""
#     global pipes, score, game_over, bird_vy
#
#     score = 0
#     game_over = False
#
#     bird.x = WIDTH * 0.3
#     bird.y = HEIGHT / 2
#     bird_vy = 0
#
#     pipes = []
#
#     # first pipe just off the right edge, others after it
#     start_x = WIDTH + 100
#     gap_between_pairs = 200
#
#     for i in range(NUM_PAIRS):
#         x = start_x + i * gap_between_pairs
#         pipes.append(create_pipe_pair(x))
#
#
# reset_game()
#
#
# def draw():
#     screen.clear()
#
#     # draw background so it fills the whole window
#     background.draw()
#
#     # draw trunks
#     for p in pipes:
#         p["top"].draw()
#         p["bottom"].draw()
#
#     # draw bird
#     bird.draw()
#
#     # score on top-left
#     screen.draw.text(
#         f"Score: {score}",
#         topleft=(10, 10),
#         fontsize=40,
#         color="white"
#     )
#
#     if game_over:
#         screen.draw.text(
#             "GAME OVER\nPress SPACE to restart",
#             center=(WIDTH // 2, HEIGHT // 2),
#             fontsize=40,
#             color="red",
#             align="center"
#         )
#
#
# def update():
#     global bird_vy, score, game_over
#
#     if game_over:
#         if keyboard.space:
#             reset_game()
#         return
#
#     # ----- bird physics -----
#     bird_vy += gravity
#     bird.y += bird_vy
#
#     if keyboard.space:
#         bird_vy = -7
#
#     # ----- move trunks -----
#     for p in pipes:
#         spd = p["speed"]
#         p["top"].x -= spd
#         p["bottom"].x -= spd
#
#         # recycle from right with new random gap + speed
#         if p["top"].right < 0:
#             new_x = max(pipe["top"].x for pipe in pipes) + 200
#             new_pair = create_pipe_pair(new_x)
#
#             p["top"].pos = new_pair["top"].pos
#             p["bottom"].pos = new_pair["bottom"].pos
#             p["speed"] = new_pair["speed"]
#             p["scored"] = False
#
#         # scoring when bird passes the pair
#         if not p["scored"] and p["top"].x < bird.x:
#             p["scored"] = True
#             score += 1
#
#         # collision detection
#         if bird.colliderect(p["top"]) or bird.colliderect(p["bottom"]):
#             game_over = True
#
#     # bird out of screen
#     if bird.y > HEIGHT or bird.y < 0:
#         game_over = True
#
#
# # center the window (as in your slides)
# os.environ['SDL_VIDEO_CENTERED'] = '1'
# pgzrun.go()
