            if replayScreen == False:
                
                while mechVisible == False:
                    objective = ["Click the blue moles! Get 50 points!"]
                    # Create red or blue mole at a position unless that position is occupied. Red or Blue mole will be randomly chosen.
                    # Blue mole gives 1 point, red mole takes away 2 points.
                    # If the player clicks a mole, it will change to the hit sprite for 0.5 seconds, then disappear.
                    # If player reaches 50 points and gameTimer has not reached 0, mechVisible = True

                else:
                    objective = ["Click as fast as you can!!!"]
                    # The mech timer begins
                    # When the player clicks the mech mole, the mech goal will subtract by one
                    # If mech timer = 0 GameOver
                    # if mechGoal is reached before mech timer = 0 then player wins

# Check egg drop code for random positions and respawn help


# Posible help to change cursor
# Source - https://stackoverflow.com/a/63409603
# Posted by Cribber, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-03, License - CC BY-SA 4.0

pygame.mouse.set_visible(False)
cursor_img_rect = cursor_img.get_rect()

while True:
    # in your main loop update the position every frame and blit the image    
    cursor_img_rect.center = pygame.mouse.get_pos()  # update position 
    gameDisplay.blit(cursor_img, cursor_img_rect) # draw the cursor
