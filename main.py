import sys
import pygame
import random

##############
# INITIALIZE
##############

pygame.init()
pygame.mixer.init(44100, -16, 2, 2048)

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


# -----------------------------------------------------------------------------------------------





# ----------- SPRITES AND IMAGES -----------
blueMole = []
blueMoleUp = pygame.image.load("blueMole.png")
blueMoleHit = pygame.image.load("blueMole_Hit.png")

redMole = []
redMoleUp = pygame.image.load("redMole.png")
redMoleHit = pygame.image.load("redMole_Hit.png")

mechMole = pygame.image.load("mechMole.png")

# loseBackground = pygame.image.load("loseBackground.jpg")
# loseBackground = pygame.transform.scale(loseBackground, (width, height)) 


# ----------- TIMERS -----------
gameTimer = 20000
gameEnd = pygame.time.get_ticks() + gameTimer

blueTimer = 1500
redTimer = 2000

mechTimer = 15500
mechEnd = 0



# ----------- FONTS AND TEXT -----------
# Fonts -----
smallFont = pygame.font.SysFont("comicsansms", 25)
medFont = pygame.font.SysFont("comicsansms", 40)
urgentFont = pygame.font.SysFont("ocraextended", 80)
bigFont = pygame.font.SysFont("calibri", 100)

# Display objective -----
objectiveText = smallFont.render("Click the blue moles!", True, (255, 255, 255))
otX = (width - objectiveText.get_width()) // 2
otY = height - 50

# Display score -----
score = 0
scoreGoal = 26
scoreText = smallFont.render(f"Score: {score}", True, (255, 255, 255))
scoreX = 10
scoreY = 10

# Display Game Timer -----
timerText = medFont.render("Text", True, (255, 255,255))
timer_rect = timerText.get_rect()

timer_rect.x = (screen.get_width() + 10) - timer_rect.width
timer_rect.y = 30

# MECH START SCREEN -----
getReadyText = bigFont.render("GET READY!", True, (255, 255, 255))
getReady_rect = getReadyText.get_rect()

# Display Mech Timer -----
mechTimerText = urgentFont.render(f"{mechTimer // 1000}", True, (255, 0, 0))
mechTimer_rect = mechTimerText.get_rect()

mechTimer_rect.x = (screen.get_width() - 10) - mechTimer_rect.width
mechTimer_rect.y = 10



# ----------- MUSIC AND SOUND -----------
pygame.mixer.music.load("bgmusic1.mp3")
pygame.mixer.music.set_volume(0.3)

# Background music
pygame.mixer.music.play(-1)  # Loop

# Sound Effects
loseSFX = pygame.mixer.Sound("LoseSFX.mp3")




# ----------- REPLAY SCREEN -----------
replayScreen = False

# Win Background

# Lose Background

# Font
playAgainText = bigFont.render("Play Again?", True, (0, 200, 0))
paX = width/2 - playAgainText.get_rect().width/2

# Setting up YES/NO Text
yesText = medFont.render("YES", True, (0, 200, 0))
yesX = width/4 - yesText.get_rect().width/2
noText = medFont.render("NO", True, (0, 200, 9))
noX = width - width/4 - noText.get_rect().width/2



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


# ----------- MECH MOLE VARIABLES -----------
mechVisible = False
mechMusicStart = False

# How long the slight;y bigger sprite holds
mechHitTime = 50

mechClicks = 0
mechGoal = 65

# Signifies start of mech phase so GET READY appears; Determines how long before mechVisible == True
mechStart = False
mechWait = 3000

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




# ---------------------------------------------------------------------------------------






# ----------- FUNCTIONS -----------

# This will make it so I don't have to do make sprite coordinates calculations everytime I want to click a sprite
def spriteClicked(coords, x, y, sprite):

    if coords[0] >= x - sprite.get_width()/2 and coords[0] <= x + sprite.get_width()/2 and coords[1] >= y - sprite.get_height()/2 and coords[1] <= y + sprite.get_height()/2:

        return True

    else:

        return False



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

    # Reset Mole Sprite after click / At Respawn
   
    blueMole = blueMoleUp
    redMole = redMoleUp

    
    for event in pygame.event.get():
        
        # Event to quit application
        if event.type == pygame.QUIT:
            gameOver = True


        # ----------- CLICK CHECKING -----------
        # NOTE: Holding the button is making mech phase too easy <---- Fix soon

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                coords = event.pos

                if replayScreen == False:
                    # Check score Goal for click to make sure moles arent clicked
                    if score < scoreGoal:
                        # Blue Mole Clicked
                        iterator = 0

                        while iterator < blueMoleNum:

                            x = bluePos[iterator][0]
                            y = bluePos[iterator][1]

                            if blueHit[iterator] == 0:
                                if spriteClicked(coords, x, y, blueMole):

                                    score += 1
                                    scoreText = smallFont.render(f"Score: {score}", True, (255,255,255))
                                    
                                    
                                    # Change mole sprite to blueMoleHit sprite, and hold, disappear as planned and continue loop

                                    blueHit[iterator] = currentTime + moleHitTime

                            iterator += 1

                        # Red Mole Clicked
                        iterator = 0

                        while iterator < redMoleNum:

                            x = redPos[iterator][0]
                            y = redPos[iterator][1]

                            if redHit[iterator] == 0:
                                if spriteClicked(coords, x, y, redMole):

                                    score -= 2
                                    scoreText = smallFont.render(f"Score: {score}", True, (255,255,255))

                                    # Change mole sprite to redMoleHit sprite, and hold, disappear as planned and continue loop

                                    redHit[iterator] = currentTime + moleHitTime

                            iterator += 1

                    # Mech Mole Clicked
                    if mechVisible == True:

                        if spriteClicked(coords, mechX, mechY, mechMole):

                            mechClicks += 1
                            mechHit = currentTime + mechHitTime
                
                # If the replay screen is showing
                else:


                    # ----------- YES CLICKED -----------
                    if (coords[0] >= yesX and coords[0] <= yesX + yesText.get_width() and coords[1] >= 450 and coords[1] <= 450 + yesText.get_height()):

                        # Reset the score
                        score = 0

                        # Update the score text
                        scoreText = smallFont.render(f"Score: {score}", True, (255, 255, 255))

                        # Restart the mer
                        gameEnd = currentTime + gameTimer

                        # Reset replay screen to return to first Phase
                        replayScreen = False

                        # Reset mech phase so that yes works when winning as well
                        mechStart = False
                        mechVisible = False
                        mechClicks = 0
                        mechHit = 0
                        mechEnd = 0

                        # Reset mech music
                        mechMusicStart = False

                        # Restart with First Phase music
                        pygame.mixer.music.load("bgmusic1.mp3")
                        pygame.mixer.music.set_volume(0.3)
                        pygame.mixer.music.play(-1)

                    # ----------- NO CLICKED -----------
                    if (coords[0] >= noX and coords[0] <= noX + noText.get_width() and coords[1] >= 450 and coords[1] <= 450 + noText.get_height()):

                        # Close the game
                        gameOver = True







# ----------- UPDATING -----------

    
    # ----------- MOLE RESPAWN -----------

    # Only update moles while playing the game
    if replayScreen == False:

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
    if score < scoreGoal and replayScreen == False:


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

            # Calculate ending time
            mechEnd = currentTime + mechTimer
 
            
    # ----------- MECH TIMER -----------

    if mechStart == False and mechVisible == True:

        mechCountdown = mechEnd - currentTime

        if mechClicks >= mechGoal:
            replayScreen = True

        if mechCountdown <= 500:

            mechCountdown = 0
            replayScreen = True


  # ----------- MUSIC AND SOUND CONTROL -----------

    # Pause the normal music during GET READY
    if mechStart == True and mechVisible == False:
        pygame.mixer.music.pause()

    # Start Start Mech Music Only if Mech Music is  already False
    elif mechVisible == True and mechMusicStart == False:

        # Change the music and play it
        pygame.mixer.music.load("bgmusic2.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

        mechMusicStart = True

    # Stop music on the replay screen
    if replayScreen == True:
        pygame.mixer.music.stop()
        









    # ----------- DRAWING -----------

    if replayScreen == False:

        # Will change this to background later
        screen.fill(black)

        iterator = 0
        # If we have not reached the score goal
        if score < scoreGoal:

            # Draw Timer
            showSeconds = gameCount

            # As long as gameCount is above 5.999 seconds, text is white
            if gameCount > 6000:
                timerText = medFont.render(f"{showSeconds // 1000}", True, (255, 255, 255))
                screen.blit(timerText, timer_rect)

            # Else, use red urgentFont
            else:
                timerText = urgentFont.render(f"{showSeconds // 1000}", True, (255, 0, 0))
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
            # If the mech phase is starting and if the mech isn't visible
            if mechStart == True and mechVisible == False:

                # Center GET READY on the screen
                getReady_rect.center = screen.get_rect().center

                # Draw GET READY
                screen.blit(getReadyText, getReady_rect)

                # Change the objective at the bottom to nothing
                objectiveText = smallFont.render(" ", True, (255, 255, 255))

            # Draw Mech Mole, Timer, and Objective
            elif mechVisible == True:

                mechSeconds = mechCountdown
                mechTimerText = urgentFont.render(f"{mechCountdown // 1000}", True, (255, 0, 0))
                screen.blit(mechTimerText, mechTimer_rect)

                if currentTime < mechHit:

                    bigMech = pygame.transform.scale(mechMole,(int(mechMole.get_width() * 1.05),int(mechMole.get_height() * 1.05)))
                    screen.blit(bigMech, bigMech.get_rect(center=screen.get_rect().center))

                else:    
                    screen.blit(mechMole, mechMole.get_rect(center = screen.get_rect().center))

                objectiveText = smallFont.render("CLICK QUICKLY!", True, (255, 255, 255))
        
        
        screen.blit(objectiveText, (otX, otY))

    # Draw the replay screen
    else:

        # Temporary red lose background
        screen.fill((150, 0, 0))

        # Draw Play Again?
        screen.blit(playAgainText, (paX, 150))

        # Draw YES
        screen.blit(yesText, (yesX, 450))

        # Draw NO
        screen.blit(noText, (noX, 450))      
        
        
    pygame.display.flip()
       