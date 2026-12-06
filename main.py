import sys
import pygame
import random

##############
# INITIALIZE
##############

pygame.init()

width = 800
height = 600
size = (width, height)

# Define black for painting the screen
black = (0, 0 ,0)

# Set the size of your screen
screen = pygame.display.set_mode(size)

# Set the title of your screen
pygame.display.set_caption("Mole Game")

# Set game over and replay screen to false
gameOver = False

# ----------- SPRITES AND IMAGES -----------
blueMole = []
blueMoleUp = pygame.image.load("blueMole.png")
blueMoleHit = pygame.image.load("blueMole_Hit.png")

redMole = []
redMoleUp = pygame.image.load("redMole.png")
redMoleHit = pygame.image.load("redMole_Hit.png")


# ----------- GENERAL VARIABLES -----------

# Fonts
smallFont = pygame.font.SysFont("comicsansms", 25)
bigFont = pygame.font.SysFont(None, 200)

# Display objective
objective = ["Click the blue moles!"]
objectiveText = smallFont.render(objective[0], True, (255, 255, 255))
otX = (width - objectiveText.get_width()) // 2
otY = height - 50

# Display score
score = 0
scoreGoal = 50
scoreText = smallFont.render(f"Score: {score}", True, (255, 255, 255))
scoreX = 10
scoreY = 10

# Timers
gameTimer = 20000
blueTimer = 1500
redTimer = 1500
mechTimer = 10000

# ----------- REPLAY SCREEN VARIABLES -----------

# Replay screen Set up
replayScreen = False

# Win Background

# Lose Background


# Font
playAgainText = bigFont.render("Play Again?", True, (0, 200, 0))
paX = width/2 - playAgainText.get_rect().width/2

# Setting up YES/NO Text
yesText = smallFont.render("YES", True, (0, 200, 0))
yesX = width/4 - yesText.get_rect().width/2
noText = smallFont.render("NO", True, (0, 200, 9))
noX = width - width/4 - yesText.get_rect().width/2



# ----------- MOLE VARIABLES -----------
moleHitTime = 5000

blueMoleNum = 4
redMoleNum = 5

# Mole Lists
bluePos = []
blueRespawn = []

redPos = []
redRespawn = []

blueHit = []
redHit = []

# Mech mole
mechVisible = False
mechClicked = False
mechGoal = 50

# ----------- GRID VARIABLES -----------

gridPositions = []

rows = 4
cols = 4

# Starting point of grid (X, Y)
startX = 100
startY = 100

# Spacing between each grid point (X, Y)
spacingX = 150
spacingY = 125

for row in range(rows):
    for col in range(cols):
        # Calculate grid positions
        x = startX + (col * spacingX)
        y = startY + (row * spacingY)
        gridPositions.append((x, y))

occupiedPositions = []

# ----------- FUNCTIONS -----------
# There's some repeating stuff that could use functions
# Google how to make functions in python

# FIRST THING TO DO IS SET UP THE MECH AND USE FUCNTIONS FOR IT HERE [ATTENTION: PRIORITY] <-------------------

# The win lose screens will probably go here





# ----------- GAME LOGIC -----------

iterator = 0

# SET UP IF FOR MECH MOLE SO BLUE AND RED MOLES ONLY APPEAR BEFORE SCORE GOAL REACHED

# Blue mole set up
while iterator < blueMoleNum:

    # Pick a random calculated spot on the grid
    pos = random.choice(gridPositions)

    # Make sure the moles dont overlap; if a position is occupied go to another
    while pos in occupiedPositions:
        pos = random.choice(gridPositions)

    occupiedPositions.append(pos)

    bluePos.append(pos)

    # Set up hit and respawn timer
    blueRespawn.append(pygame.time.get_ticks())

    blueHit.append(0)

    iterator += 1
iterator = 0

# Red mole set up
while iterator < redMoleNum:

    # Pick a random calculated spot on the grid
    pos = random.choice(gridPositions)

    # Make sure the moles dont overlap; if a position is occupied go to another
    while pos in occupiedPositions:
        pos = random.choice(gridPositions)

    occupiedPositions.append(pos)

    redPos.append(pos)

    # Set up hit and respawn timer
    redRespawn.append(pygame.time.get_ticks())

    redHit.append(0)

    iterator += 1


################## 
# MAIN Game Loop -------------------------------------------------------------------------------------
##################

while gameOver == False:
    # Event to quit application
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameOver = True

    # Reset Mole Sprite after click / At Respawn
    blueMole = blueMoleUp
    redMole = redMoleUp

    # ----------- CLICK CHECKING -----------

    # If left click
    if pygame.mouse.get_pressed()[0]:

        coords = pygame.mouse.get_pos()

        # Check score Goal for click to make sure moles arent clicked

        # Blue Mole Clicked
        iterator = 0

        while iterator < blueMoleNum:

            x = bluePos[iterator][0]
            y = bluePos[iterator][1]

            if blueHit[iterator] == 0:
                if coords[0] >= x - blueMole.get_width()/2 and coords[0] <= x + blueMole.get_width()/2 and coords[1] >= y - blueMole.get_height()/2 and coords[1] <= y + blueMole.get_height()/2:

                    score += 1
                    scoreText = smallFont.render(f"Score: {score}", True, (255,255,255))
                    
                    
                    # Change mole sprite to blueMoleHit sprite, hold for .05 seconds, disappear as planned and continue loop

                    blueHit[iterator] = currentTime + moleHitTime

            iterator += 1

        # Red Mole Clicked
        iterator = 0

        while iterator < redMoleNum:

            x = redPos[iterator][0]
            y = redPos[iterator][1]

            if redHit[iterator] == 0:
                if coords[0] >= x - redMole.get_width()/2 and coords[0] <= x + redMole.get_width()/2 and coords[1] >= y - redMole.get_height()/2 and coords[1] <= y + redMole.get_height()/2:

                    score -= 2
                    scoreText = smallFont.render(f"Score: {score}", True, (255,255,255))

                    # Change mole sprite to redMoleHit sprite, hold for .05 seconds, disappear as planned and continue loop

                    redHit[iterator] = currentTime + moleHitTime

            iterator += 1

        # Will set up point goal to trigger mech mole to appear.
        # Will set up win and lose screens based on whether mech is clicked before time runs out

        # Will need to set up initial red and mole phase to have timer to get to 50 points


    # ----------- UPDATING -----------

    currentTime = pygame.time.get_ticks()

    # Blue Mole Respawn Timer
    iterator = 0

    while iterator < blueMoleNum:

        if currentTime - blueRespawn[iterator] >= blueTimer:

            newPos = random.choice(gridPositions)

            while newPos in bluePos or newPos in redPos:
                newPos = random.choice(gridPositions)

            bluePos[iterator] = newPos
            blueRespawn[iterator] = currentTime
            blueHit[iterator] = 0

        iterator += 1

    # Red Mole Respawn Timer
    iterator = 0

    while iterator < redMoleNum:

        if currentTime - redRespawn[iterator] >= redTimer:

            newPos = random.choice(gridPositions)

            while newPos in bluePos or newPos in redPos:
                newPos = random.choice(gridPositions)

            redPos[iterator] = newPos
            redRespawn[iterator] = currentTime
            redHit[iterator] = 0

        iterator += 1

    # ----------- DRAWING -----------

    if replayScreen == False:

        # Will change this to background later
        screen.fill(black)

        iterator = 0

        # Draw Blue Moles
        while iterator < blueMoleNum:

            if currentTime < blueHit[iterator]:

                screen.blit(blueMoleHit, blueMole.get_rect(center = bluePos[iterator]))                
                    
            else:

                screen.blit(blueMole, blueMole.get_rect(center = bluePos[iterator]))
               
            iterator += 1

        iterator = 0

        # Draw Red Moles
        while iterator < redMoleNum:
        
            if currentTime < redHit[iterator]:

                screen.blit(redMoleHit, redMole.get_rect(center = redPos[iterator]))                
                    
            else:

                screen.blit(redMole, redMole.get_rect(center = redPos[iterator]))
                
            iterator += 1

        screen.blit(scoreText, (scoreX, scoreY))
        screen.blit(objectiveText, (otX, otY))

        pygame.display.flip()