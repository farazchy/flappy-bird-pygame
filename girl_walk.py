import os
import pgzrun   # use pgzero

WIDTH = 1200    # window width
HEIGHT = 600    # window height

# load all the walking images into an array
Anims = [Actor('1'), Actor('2'), Actor('3'),
         Actor('4'), Actor('5')]
numAnims = len(Anims)       # number of images
animIndex = 0               # which image to show
animSpeed = 0               # controls animation speed

# initial position of the player
player_x = WIDTH / 2
player_y = HEIGHT / 2

# set the position for all animation frames
for i in range(numAnims):
    Anims[i].x = player_x
    Anims[i].y = player_y


def draw():     # draw the screen
    screen.clear()
    Anims[animIndex].draw()


def update():   # update every frame
    global animIndex, player_x, animSpeed

    moved = False  # did the player move this frame?

    # move to the right
    if keyboard.right:               # if press right key
        player_x += 5                # move to the right
        moved = True

    # move to the left
    if keyboard.left:                # if press left key
        player_x -= 5                # move to the left
        moved = True

    # wrap around screen edges
    if player_x > WIDTH:             # go out on the right
        player_x = 0                 # appear on the left
    if player_x < 0:                 # go out on the left
        player_x = WIDTH             # appear on the right

    # update x position for all animation frames
    for i in range(numAnims):
        Anims[i].x = player_x

    # only animate when the player moved
    if moved:
        animSpeed += 1               # animation speed counter
        if animSpeed % 5 == 0:       # animation is slower than movement
            animIndex += 1           # next image
            if animIndex >= numAnims:
                animIndex = 0        # restart from the first image


# (optional but matches your Flappy file)
os.environ['SDL_VIDEO_CENTERED'] = '1'  # center the window
pgzrun.go()                             # start the game
