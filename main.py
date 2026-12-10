import sys
import pygame
import random

##############
# INITIALIZE
##############

pygame.init()

clock = pygame.time.Clock()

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

mechMole = pygame.image.load("mechMole.png")


# ----------- GENERAL VARIABLES -----------

# Fonts
smallFont = pygame.font.SysFont("comicsansms", 25)
medFont = pygame.font.SysFont("comicsansms", 40)
bigFont = pygame.font.SysFont("calibri", 100)

# Display objective
objectiveText = smallFont.render("Click the blue moles!", True, (255, 255, 255))
otX = (width - objectiveText.get_width()) // 2
otY = height - 50

# Display score
score = 0
scoreGoal = 5
scoreText = smallFont.render(f"Score: {score}", True, (255, 255, 255))
scoreX = 10
scoreY = 10



# Timers
gameTimer = 5000
gameEnd = pygame.time.get_ticks() + gameTimer

blueTimer = 1500
redTimer = 1500
mechTimer = 10000

# Display Game Timer
timerText = medFont.render("Text", True, (255, 255,255))
timer_rect = timerText.get_rect()

timer_rect.x = (screen.get_width() + 10) + - timer_rect.width
timer_rect.y = 30

# MECH START SCREEN
getReadyText = bigFont.render("GET READY!", True, (255, 255, 255))
getReady_rect = getReadyText.get_rect()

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
mechHitTime = 10

blueMoleNum = 4
redMoleNum = 5

# Mole Lists
bluePos = []
blueRespawn = []

redPos = []
redRespawn = []

blueHit = []
redHit = []

# ----------- MECH MOLE VARIABLES -----------
mechVisible = False

mechClicks = 0
mechGoal = 500

# Signifies start of mech phase so GET READY appears; Determines how long before mechVisible == True
mechStart = False
mechWait = 2000

# Mech position at center
mechX = width // 2
mechY = height // 2

mechHit = 0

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



# ----------- GAME LOGIC -----------

iterator = 0

# SET UP IF FOR MECH MOLE SO BLUE AND RED MOLES ONLY APPEAR BEFORE SCORE GOAL REACHED
if score < scoreGoal:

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

    clock.tick(60)

    # Get the current game time
    currentTime = pygame.time.get_ticks()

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
        if score < scoreGoal:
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

        # Mech Mole Clicked
        if mechVisible == True:
            if coords[0] >= mechX - mechMole.get_width()/2 and coords[0] <= mechX + mechMole.get_width()/2 and coords[1] >= mechY - mechMole.get_height()/2 and coords[1] <= mechY + mechMole.get_height()/2:

                mechClicks += 1
                mechHit = currentTime + mechHitTime


# ----------- UPDATING -----------

    
    # ----------- MOLE RESPAWN -----------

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

    # ----------- GAME TIMER -----------
    
    # Only run the normal game timer before reaching the score goal
    if score < scoreGoal:

        # Subtract the current time from the ending time
        gameCount = gameEnd - currentTime

        # If there is no time left, Lose Screen
        if gameCount <= 0:
            gameCount = 0
            replayScreen = True


    
        
    # ----------- MECH PHASE -----------

    # If the player reached score goal
    if score >= scoreGoal:

        # AND if the mech start is false and no mech is visible
        if mechStart == False and mechVisible == False:

            # Begin start of Mech Phase
            mechStart = True

            # Calculate when GET READY should end
            mechShow = currentTime + mechWait

        # Check whether the GET READY timer has finished
        if mechStart == True and currentTime >= mechShow:

            # Stop GET READY
            mechStart = False

            # Show the mech
            mechVisible = True
            

    # ----------- DRAWING -----------

    if replayScreen == False:

        # Will change this to background later
        screen.fill(black)

        iterator = 0
        if score < scoreGoal:

            # Draw Timer
            showSeconds = gameCount
            timerText = medFont.render(f"{showSeconds // 1000}", True, (255, 255,255))
            screen.blit(timerText, timer_rect)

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

        else:
            # If the mehc phase is starting and if the mech isn't visible
            if mechStart == True and mechVisible == False:

                # Center GET READY on the screen
                getReady_rect.center = screen.get_rect().center

                # Draw GET READY
                screen.blit(getReadyText, getReady_rect)

                # Change the objective at the bottom to nothing
                objectiveText = smallFont.render(" ", True, (255, 255, 255))

            # Draw Mech Mole
            elif mechVisible == True:

                if currentTime < mechHit:

                    bigMech = pygame.transform.scale(mechMole,(int(mechMole.get_width() * 1.05),int(mechMole.get_height() * 1.05)))
                    screen.blit(bigMech, bigMech.get_rect(center=screen.get_rect().center))

                else:    
                    screen.blit(mechMole, mechMole.get_rect(center = screen.get_rect().center))

                objectiveText = smallFont.render("CLICK QUICKLY!", True, (255, 255, 255))

           
        
        screen.blit(objectiveText, (otX, otY))

        pygame.display.flip()
       