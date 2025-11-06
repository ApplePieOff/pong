import sys, pygame, time, random

clock = pygame.time.Clock()

pygame.init()

screenSize = screenW, screenH = (1920, 1080)
screen = pygame.display.set_mode(screenSize)
screen.fill((0,0,0))

speed = [20,20]
playerSpeed = 24

gamePlay = True
player2AIMode = True
ballRect = pygame.Rect(screenW//2, screenH//2, 30, 30)
player1 = pygame.Rect(150,screenH//2-75, 10, 150)
player2 = pygame.Rect(screenW-150,screenH//2-75, 10, 150)
player1Count = 0
player2Count = 0

font = pygame.font.Font('fonts/Oswald-VariableFont.ttf', 150)
fontText = pygame.font.Font('fonts/Oswald-VariableFont.ttf', 50)

pauseText = font.render("Pause", False, (255, 255, 255))
helpText = fontText.render("Press 'r' to restart game", False, (255, 255, 255))
helpText1 = fontText.render("Press 'm' to switch mode", False, (255, 255, 255))

pauseRect = pauseText.get_rect()
pauseRect.center = (screenW // 2, 500)
helpRect = helpText.get_rect()
helpRect.center = (screenW // 2, 650)

helpRect1 = helpText1.get_rect()
helpRect1.center = (screenW // 2, 730)

def count_blit():
    screen.blit(player1CountText, player1CountTextRect)
    screen.blit(player2CountText, player2CountTextRect)
    screen.blit(font.render(":", False, (255, 255, 255)), (screenW//2-16,0))
    screen.blit(gameMode, gameModeRect)
def restart():
    ballRect.center = (screenW // 2, screenH // 2)
    player1.center = (150, screenH // 2)
    player2.center = (screenW - 150, screenH // 2)
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 255, 255), ballRect.center, ballRect.width // 2)
    pygame.draw.rect(screen, (255, 255, 255), player1)
    pygame.draw.rect(screen, (255, 255, 255), player2)
    count_blit()
    pygame.display.update()
    speed[1] = speed[0]
    if random.randint(0, 1):
        speed[0] = -speed[0]
    time.sleep(2)

pygame.mouse.set_visible(False)

count = 0
#---------------------------------------------------------------------------------------------------------------------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()

    player1CountText = font.render(f"{player1Count}", False, (255, 255, 255))
    player2CountText = font.render(f"{player2Count}", False, (255, 255, 255))
    player1CountTextRect = player1CountText.get_rect()
    player1CountTextRect.right = (screenW // 2 - 50)
    player2CountTextRect = player1CountText.get_rect()
    player2CountTextRect.left = (screenW // 2 + 50)

    if player2AIMode:
        gameModeText = "Mode: P1 vs bot"
    else:
        gameModeText = "Mode: P1 vs P2"
    gameMode= fontText.render(f"{gameModeText}", False, (255, 255, 255))
    gameModeRect = gameMode.get_rect()
    gameModeRect.center = (screenW // 2, screenH-50)

    if pygame.key.get_pressed()[pygame.K_ESCAPE] and count > 15:
        gamePlay = not gamePlay
        count = 0
    if pygame.key.get_pressed()[pygame.K_m] and count > 15:
        player2AIMode = not player2AIMode
        count = 0
    if pygame.key.get_pressed()[pygame.K_r]:
        player1Count = 0
        player2Count = 0
        player1CountText = font.render(f"{player1Count}", False, (255, 255, 255))
        player2CountText = font.render(f"{player2Count}", False, (255, 255, 255))
        player1CountTextRect = player1CountText.get_rect()
        player1CountTextRect.right = (screenW // 2 - 50)
        player2CountTextRect = player1CountText.get_rect()
        player2CountTextRect.left = (screenW // 2 + 50)
        gamePlay = True
        restart()
    if gamePlay:
        ballRect.x += speed[0]
        ballRect.y += speed[1]
        keys = pygame.key.get_pressed()

        screen.fill((0, 0, 0))

        if player2AIMode:
            #------------------------------AI
            reaction = 90
            maxSpeed = playerSpeed * 0.8

            diff = ballRect.centery - player2.centery

            if abs(diff) > reaction:
                direction = 1 if diff > 0 else -1
                player2.centery += direction * maxSpeed
            #-----------------------------------
        else:
            if keys[pygame.K_RIGHT]:
                player2.y += -playerSpeed
            if keys[pygame.K_LEFT]:
                player2.y += +playerSpeed

            if player2.top < 0:
                player2.top = 0
            elif player2.bottom > screenH:
                player2.bottom = screenH

        if keys[pygame.K_d]:
            player1.y += -playerSpeed
        if keys[pygame.K_a]:
            player1.y += +playerSpeed

        if player1.top < 0:
            player1.top = 0
        elif player1.bottom > screenH:
            player1.bottom = screenH

        if ballRect.colliderect(player1):
            ballRect.left = player1.right
            speed[0] = abs(speed[0])

            offset = (ballRect.centery - player1.centery) / (player1.height / 2)
            speed[1] = int(offset * abs(speed[0]))

        elif ballRect.colliderect(player2):
            ballRect.right = player2.left
            speed[0] = -abs(speed[0])

            offset = (ballRect.centery - player2.centery) / (player2.height / 2)
            speed[1] = int(offset * abs(speed[0]))

        if ballRect.left < 0:
            player2Count += 1
            player2CountText = font.render(f"{player2Count}", False, (255, 255, 255))
            player2CountTextRect = player1CountText.get_rect()
            player2CountTextRect.left = (screenW // 2 + 50)
            restart()
        elif ballRect.right > screenW:
            player1Count += 1
            player1CountText = font.render(f"{player1Count}", False, (255, 255, 255))
            player1CountTextRect = player1CountText.get_rect()
            player1CountTextRect.right = (screenW // 2 - 50)
            restart()

        if ballRect.top < 0:
            ballRect.top = 0
            speed[1] = -speed[1]
        elif ballRect.bottom > screenH:
            ballRect.bottom = screenH
            speed[1] = -speed[1]
        count_blit()
        pygame.draw.circle(screen, (255, 255, 255), ballRect.center, ballRect.width // 2)
        pygame.draw.rect(screen, (255, 255, 255), player1)
        pygame.draw.rect(screen, (255, 255, 255), player2)

    else:

        screen.fill((0, 0, 0))
        pygame.draw.circle(screen, (255, 255, 255), ballRect.center, ballRect.width // 2)
        pygame.draw.rect(screen, (255, 255, 255), player1)
        pygame.draw.rect(screen, (255, 255, 255), player2)
        screen.blit(gameMode, gameModeRect)
        screen.blit(pauseText, pauseRect)
        screen.blit(helpText, helpRect)
        screen.blit(helpText1, helpRect1)
        count_blit()

    count += 1
    pygame.display.update()
    clock.tick(60)