import pygame
import random
import sys
import time
from moviepy import VideoFileClip

# Pygame'i başlat
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
pygame.display.set_caption("Runner Forever!")

# statue
statue = [  pygame.transform.scale(pygame.image.load("pics/Character/I1.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I2.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I3.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I4.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I5.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I6.png"), (933, 700)).convert_alpha()]

animation = 0

# Animations
falling = [pygame.transform.scale(pygame.image.load("pics/Character/F1.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/F2.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/F3.png"), (128, 96)).convert_alpha()]
jumping = [pygame.transform.scale(pygame.image.load("pics/Character/J1.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/J2.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/J3.png"), (128, 96)).convert_alpha()]
walking = [pygame.transform.scale(pygame.image.load("pics/Character/W1.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W2.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W3.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W4.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W5.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W6.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W7.png"), (128, 96)).convert_alpha(),
           pygame.transform.scale(pygame.image.load("pics/Character/W8.png"), (128, 96)).convert_alpha()]
standing = [pygame.transform.scale(pygame.image.load("pics/Character/I1.png"), (128, 96)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I2.png"), (128, 96)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I3.png"), (128, 96)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I4.png"), (128, 96)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I5.png"), (128, 96)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I6.png"), (128, 96)).convert_alpha()]

lava = [pygame.transform.scale(pygame.image.load("pics/Lava_Floor_1.png"), (1280, 50)),
        pygame.transform.scale(pygame.image.load("pics/Lava_Floor_2.png"), (1280, 50)),
        pygame.transform.scale(pygame.image.load("pics/Lava_Floor_3.png"), (1280, 50))]

# Background
#clip = VideoFileClip("pics/background.mp4")

# Karakter yükleme
character = standing[0]
char_pos = character.get_rect()
character_width = 64
character_height = 110
character_x = screen.get_width() // 2
character_y = 300
char_pos.topleft = (character_x, character_y)
char_pos = pygame.Rect(char_pos.x, char_pos.y, 128, 96)
hitbox = pygame.Rect(char_pos.x+30, char_pos.y, 48, 96)

falling_speed = 5
speed = 8  #14
gravity = 0.3  #0.3
jump_speed = -17  #-20
character_y_velocity = 0
is_jumping = False
is_falling = False
is_walking = False
walkCount = 0

# Platform listesi
platforms = []
platformSpeed = 10 # Default: 10
platformTexture = pygame.image.load("pics/platform.png")
platformHeight = 40
stime = time.time()
font = pygame.font.SysFont("consolas", 30)

lavaCount = 0

score = 0
start_time = pygame.time.get_ticks()  # Milisaniye, başlangıç zamanı

# Oyun döngüsü
running = True
is_fullscreen = True
is_sound_effect = True
is_paused = False
is_music = True
is_sound = True
#fps = int(clip.fps)
clock = pygame.time.Clock()
game_state = "menu"

pygame.mixer.music.load("sounds_and_musics/menu_song.mp3")  # Müzik dosyanızın yolunu belirtin
pygame.mixer.music.set_volume(0.2)  # Ses seviyesini ayarlayın (0.0 ile 1.0 arasında)
pygame.mixer.music.play(-1)  # Müziği döngüde çal (-1 sonsuz döngü)


music_icon = pygame.transform.scale(pygame.image.load("pics/Music_Icon.png"), (80, 80))

# Functions
def DrawCharacter():
    global walkCount
    global hitbox
    if walkCount + 1 >= 24:
        walkCount = 0
    if is_falling:
        screen.blit(falling[walkCount//8], char_pos)
        walkCount += 1
    elif is_jumping:
        screen.blit(jumping[walkCount//8], char_pos)
        walkCount += 1
    elif is_walking:
        screen.blit(walking[walkCount//3], char_pos)
        walkCount += 1
    else:
        screen.blit(standing[walkCount//4], char_pos)
        walkCount += 1
    hitbox = pygame.Rect(char_pos.x+30, char_pos.y, 48, 96)
    # pygame.draw.rect(screen, (0, 0, 255), char_pos, 2)
    # pygame.draw.rect(screen, (255, 0, 0), hitbox, 2)

def Draw_Lava():
    global lavaCount
    if lavaCount >= 30:
        lavaCount = 0
    screen.blit(lava[lavaCount//10], (0,670))
    lavaCount += 1

def create_platform(x, y, width):
    rect = pygame.Rect(x, y, width, 20)
    return rect

def textCenter(text, font, size, color, x, y):
    write = pygame.font.SysFont(font, size).render(text, True, color)
    write_pos = write.get_rect()
    write_pos.center = (x, y)
    screen.blit(write, write_pos)

def buttonCenter(x, y, width, height):
    button = pygame.Rect(x - (width / 2), y, width, height)
    return button

def process_surface(surface, transparent_color=(0, 0, 0)):
    # Yüzeyi düzenlemek için yeni bir yüzey oluştur
    processed_surface = pygame.Surface(surface.get_size(), pygame.SRCALPHA)

    # Pikselleri kopyala ve siyah renkleri transparan yap
    for x in range(surface.get_width()):
        for y in range(surface.get_height()):
            color = surface.get_at((x, y))
            if color[:3] == transparent_color:  # Renk siyahsa
                processed_surface.set_at((x, y), (0, 0, 0, 0))  # Transparan yap
            else:
                processed_surface.set_at((x, y), color)  # Aynı rengi kopyala
    return processed_surface

def menu():
    global playButtonMask, soundButtonMask, storyButtonMask, creditButtonMask, exitButtonMask
    menuButton = pygame.transform.scale(pygame.image.load("pics/Menu/menu_button.png"), (240, 71)).convert_alpha()

    # Play Button
    menuButton.get_rect().topleft = (507, 317)
    playButtonMask = pygame.mask.from_surface(menuButton)

    # Sound Button
    menuButton.get_rect().topleft = (507, 398)
    soundButtonMask = pygame.mask.from_surface(menuButton)

    # Story Button
    menuButton.get_rect().topleft = (507, 479)
    storyButtonMask = pygame.mask.from_surface(menuButton)

    # Credit Button
    menuButton.get_rect().topleft = (507, 563)
    creditButtonMask = pygame.mask.from_surface(menuButton)

    # Exit Button
    menuButton.get_rect().topleft = (0, 0)
    exitButtonMask = pygame.mask.from_surface(menuButton)
    # buttonColor = (255, 255, 255)
    # textCenter("Runner Forever!", "Edit Undo BRK", 120, (158, 0, 0), 640, 150)
    #
    # # Play Button
    # playButton = buttonCenter(screen.get_width()/2, 300, 220, 64)
    # pygame.draw.rect(screen, buttonColor, playButton)
    # textCenter("PLAY", "Edit Undo BRK", 60, fontColor, 640, 332)
    #
    # # Credit Button
    # creditButton = buttonCenter(screen.get_width()/2, 374, 220, 64)
    # pygame.draw.rect(screen, buttonColor, creditButton)
    # textCenter("CREDIT", "Edit Undo BRK", 60, fontColor, 640, 406)
    #
    # # Exit Button
    # exitButton = buttonCenter(screen.get_width()/2, 448, 220, 64)
    # pygame.draw.rect(screen, buttonColor, exitButton)
    # textCenter("EXIT", "Edit Undo BRK", 60, (0, 0, 0), 640, 480)

    screen.blit(pygame.transform.scale(pygame.image.load("pics/Menu/Background.webp"), (1280, 720)).convert_alpha(), (0, 0))

    # Yazılar
    fontColor = (200, 200, 200)
    # screen.blit(menuButtonMask.to_surface(), (507, 641)) #(507, 398)
    textCenter("PLAY", "Edit Undo BRK", 50, fontColor, 632, 352)
    textCenter("SOUND", "Edit Undo BRK", 50, fontColor, 632, 435)
    textCenter("STORY", "Edit Undo BRK", 50, fontColor, 632, 518)
    textCenter("CREDIT", "Edit Undo BRK", 50, fontColor, 632, 599)
    textCenter("EXIT", "Edit Undo BRK", 50, fontColor, 632, 680)

def story():
    global animation
    pos_x = pygame.display.get_window_size()[0] - statue[0].get_width() + 180
    screen.blit(pygame.image.load("pics/story.png"), (100, 0))
    if animation + 1 >= 36:
        animation = 0
    screen.blit(statue[animation//12], (pos_x, 0))
    animation += 1

def retry():
    global retryButton
    global mainmenuButton

    #Text
    textCenter("YOU ARE DEAD!", "Edit Undo BRK", 120, (0, 0, 0), 640, 230)

    #Retry Button
    retryButton = buttonCenter(screen.get_width()/2, 378, 200, 90)
    pygame.draw.rect(screen, (255, 255, 255), retryButton)
    textCenter("RETRY", "Edit Undo BRK", 40, (0, 0, 0), 640, 423)

    #Main Menu Button
    mainmenuButton = buttonCenter(screen.get_width()/2, 488, 200, 90)
    pygame.draw.rect(screen, (255, 255, 255), mainmenuButton)
    textCenter("MAIN MENU", "Edit Undo BRK", 40, (0, 0, 0), 640, 533)

def pause_game():
    global resumeButton
    global mainmenuButton
    buttonColor = (255, 255, 255)
    fontColor = (0, 0, 0)
    # Resume Button
    resumeButton = buttonCenter(screen.get_width()/2, 378, 200, 90)
    pygame.draw.rect(screen, buttonColor, resumeButton)
    textCenter("RESUME", "Edit Undo BRK", 40, fontColor, 640, 423)

    #Main Menu Button
    mainmenuButton = buttonCenter(screen.get_width()/2, 488, 200, 90)
    pygame.draw.rect(screen, buttonColor, mainmenuButton)
    textCenter("MAIN MENU", "Edit Undo BRK", 40, fontColor, 640, 533)

    #Sound Button
    pygame.draw.circle(screen, buttonColor, (320, 360), 50, 0)
    screen.blit((pygame.transform.scale(pygame.image.load("pics/Sound_Icon.png"), (70, 70))), (283, 325))

    if not is_sound:
        pygame.draw.line(screen, (0, 0, 0), (348, 322), (292, 398), 6)

    #Music Button
    pygame.draw.circle(screen, buttonColor, (960, 360), 50, 0)
    screen.blit((pygame.transform.scale(pygame.image.load("pics/Music_Icon.png"), (70, 70))), (920, 325))

    if not is_music:
        pygame.draw.line(screen, (0, 0, 0), (988, 322), (932, 398), 6)

def sound_play(sound):
    if is_sound:
        pygame.mixer.Sound(sound).play()

def reset_game():
    global score, is_jumping, is_falling, is_walking, walkCount, platformSpeed, platforms
    char_pos.center = (screen.get_width() // 2, 300)
    score = 0
    is_jumping = False
    is_jumping = False
    is_falling = False
    is_walking = False
    walkCount = 0
    platformSpeed = 10
    platforms = []

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break

        # Olay yönetimi
        # for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:  # F11 tuşuna basıldığında
                if is_fullscreen:
                    # Küçük ekran moduna geç (1280x720)
                    screen = pygame.display.set_mode((1280, 720))
                    is_fullscreen = False
                else:
                    # Tam ekran moduna geç
                    screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
                    is_fullscreen = True

    # Menü Ekranı
    if game_state == "menu":
        menu()
        playrelative_pos = (pygame.mouse.get_pos()[0] - 507, pygame.mouse.get_pos()[1] - 317)
        soundrelative_pos = (pygame.mouse.get_pos()[0] - 507, pygame.mouse.get_pos()[1] - 398)
        storyrelative_pos = (pygame.mouse.get_pos()[0] - 507, pygame.mouse.get_pos()[1] - 479)
        creditrelative_pos = (pygame.mouse.get_pos()[0] - 507, pygame.mouse.get_pos()[1] - 560)
        exitrelative_pos = (pygame.mouse.get_pos()[0] - 507, pygame.mouse.get_pos()[1] - 644)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11:  # F11 tuşuna basıldığında
                    if is_fullscreen:
                        # Küçük ekran moduna geç (1280x720)
                        screen = pygame.display.set_mode((1280, 720))
                        is_fullscreen = False
                    else:
                        # Tam ekran moduna geç
                        screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
                        is_fullscreen = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    # if (530 < pygame.mouse.get_pos()[0] < 750) and (300 < pygame.mouse.get_pos()[1] < 364):
                    if 0 <= playrelative_pos[0] <= playButtonMask.get_size()[0]-5 and 0 <= playrelative_pos[1] <= playButtonMask.get_size()[1]-5:
                        if playButtonMask.get_at(playrelative_pos):
                            game_state = "play"
                    elif 0 <= soundrelative_pos[0] <= soundButtonMask.get_size()[0]-5 and 0 <= soundrelative_pos[1] <= soundButtonMask.get_size()[1]-5:
                        if soundButtonMask.get_at(soundrelative_pos):
                            is_sound = not is_sound
                            if is_music:
                                pygame.mixer.music.pause()
                            else:
                                pygame.mixer.music.unpause()
                            is_music = not is_music
                    elif 0 <= storyrelative_pos[0] <= storyButtonMask.get_size()[0]-5 and 0 <= storyrelative_pos[1] <= storyButtonMask.get_size()[1]-5:
                        if soundButtonMask.get_at(storyrelative_pos):
                            game_state = "story"
                    elif 0 <= creditrelative_pos[0] <= creditButtonMask.get_size()[0]-5 and 0 <= creditrelative_pos[1] <= creditButtonMask.get_size()[1]-5:
                        if creditButtonMask.get_at(creditrelative_pos):
                            print("Credit Button")
                    elif 0 <= exitrelative_pos[0] <= exitButtonMask.get_size()[0]-5 and 0 <= exitrelative_pos[1] <= exitButtonMask.get_size()[1]-5:
                        if exitButtonMask.get_at(exitrelative_pos):
                            running = False

        # if (530 < pygame.mouse.get_pos()[0] < 750) and (300 < pygame.mouse.get_pos()[1] < 364):
        if 0 <= playrelative_pos[0] <= playButtonMask.get_size()[0]-5 and 0 <= playrelative_pos[1] <= playButtonMask.get_size()[1]-5:
            if playButtonMask.get_at(playrelative_pos):
                textCenter("PLAY", "Edit Undo BRK", 50, (0, 0, 0), 632, 352)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True
        elif 0 <= soundrelative_pos[0] <= soundButtonMask.get_size()[0]-5 and 0 <= soundrelative_pos[1] <= soundButtonMask.get_size()[1]-5:
            if soundButtonMask.get_at(soundrelative_pos):
                textCenter("SOUND", "Edit Undo BRK", 50, (0, 0, 0), 632, 435)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True
        elif 0 <= storyrelative_pos[0] <= storyButtonMask.get_size()[0]-5 and 0 <= storyrelative_pos[1] <= storyButtonMask.get_size()[1]-5:
            if storyButtonMask.get_at(storyrelative_pos):
                textCenter("STORY", "Edit Undo BRK", 50, (0, 0, 0), 632, 518)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True
        elif 0 <= creditrelative_pos[0] <= creditButtonMask.get_size()[0] - 5 and 0 <= creditrelative_pos[1] <= creditButtonMask.get_size()[1] - 5:
            if creditButtonMask.get_at(creditrelative_pos):
                textCenter("CREDIT", "Edit Undo BRK", 50, (0, 0, 0), 632, 599)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True

        elif 0 <= exitrelative_pos[0] <= exitButtonMask.get_size()[0] - 5 and 0 <= exitrelative_pos[1] <= exitButtonMask.get_size()[1] - 5:
            if exitButtonMask.get_at(exitrelative_pos):
                textCenter("EXIT", "Edit Undo BRK", 50, (0, 0, 0), 632, 680)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True

        else:
            is_sound_effect = False

        # Ekranı güncelleme
        pygame.display.flip()
        clock.tick(60)

    elif game_state == "story":
        screen.fill((0, 0, 0))
        story()

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11:  # F11 tuşuna basıldığında
                    if is_fullscreen:
                        # Küçük ekran moduna geç (1280x720)
                        screen = pygame.display.set_mode((1280, 720))
                        is_fullscreen = False
                    else:
                        # Tam ekran moduna geç
                        screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
                        is_fullscreen = True
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
            if event.type == pygame.MOUSEBUTTONDOWN:
                game_state = "menu"

        pygame.display.flip()
        clock.tick(60)

    # Oyun Ekranı
    else:
        screen.fill("white")
        #frame_gen = clip.iter_frames(fps=fps, dtype="uint8")
        #for frame in frame_gen:
            #frame_surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
            #screen.blit(frame_surface, (0, 0))
            # elif game_state == "pause":
                # pause_game()
                #
                # for event in pygame.event.get():
                #     if event.type == pygame.MOUSEBUTTONDOWN:
                #         if event.button == 1:
                #             if resumeButton.collidepoint(pygame.mouse.get_pos()):
                #                 game_state = "resume_countdown"
                #             elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                #                 game_state = "menu"
                #
                # if resumeButton.collidepoint(pygame.mouse.get_pos()):
                #     textCenter("RESUME", "Edit Undo BRK", 40, (255, 255, 255), 640, 423)
                #     if not is_sound_effect:
                #         pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                #     is_sound_effect = True
                # elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                #     textCenter("MAIN MENU", "Edit Undo BRK", 40, (255, 255, 255), 640, 533)
                #     if not is_sound_effect:
                #         pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                #     is_sound_effect = True
                # else:
                #     is_sound_effect = False
                #
                # # Ekranı güncelleme
                # pygame.display.flip()
                # clock.tick(60)

            # elif game_state == "resume_countdown":
            #     pause_game()
            #     textCenter("RESUME", "Edit Undo BRK", 40, (255, 255, 255), 640, 423)
            #     counter = 4
            #     # pause_time = time.time()
            #     while counter > 0:
            #         DrawCharacter()
            #         # if time.time() - pause_time >= 1:
            #         pygame.draw.rect(screen, (0, 0, 0), buttonCenter(640, 265, 70, 70))
            #         if counter > 0:
            #             textCenter(f"{counter-1}", "Edit Undo BRK", 64, (255, 255, 255), 640, 300)
            #         pygame.time.delay(1000)
            #         counter -= 1
            #         # pause_time = time.time()
            #         # Ekranı güncelleme
            #         pygame.display.flip()
            #         clock.tick(60)
            #     game_state = "play"

        if game_state == "play":
            # Olay yönetimi
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F11:  # F11 tuşuna basıldığında
                        if is_fullscreen:
                            # Küçük ekran moduna geç (1280x720)
                            screen = pygame.display.set_mode((1280, 720))
                            is_fullscreen = False
                        else:
                            # Tam ekran moduna geç
                            screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
                            is_fullscreen = True
                    if event.key == pygame.K_ESCAPE:
                        is_paused = True
                        continue

            while is_paused:
                pause_game()
                screen.blit(font.render("Score: " + str(score), True, (0, 255, 0)), (10, 10))
                screen.blit(font.render("Platform Speed: " + str(f"{float(platformSpeed):.1f}"), True, (0, 255, 0)), (10, 40))
                if resumeButton.collidepoint(pygame.mouse.get_pos()):
                    textCenter("RESUME", "Edit Undo BRK", 40, (158, 0, 0), 640, 423)
                    if not is_sound_effect:
                        pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                    is_sound_effect = True
                elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                    textCenter("MAIN MENU", "Edit Undo BRK", 40, (158, 0, 0), 640, 533)
                    if not is_sound_effect:
                        pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                    is_sound_effect = True
                elif ((pygame.mouse.get_pos()[0] - 320)**2 + (pygame.mouse.get_pos()[1] - 360)**2)**0.5 <= 50:
                    screen.blit((pygame.transform.scale(pygame.image.load("pics/Sound_Icon_White.png"), (70, 70))), (283, 325))
                    if not is_sound_effect:
                        pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                    is_sound_effect = True
                elif ((pygame.mouse.get_pos()[0] - 960)**2 + (pygame.mouse.get_pos()[1] - 360)**2)**0.5 <= 50:
                    screen.blit((pygame.transform.scale(pygame.image.load("pics/Music_Icon_White.png"), (70, 70))), (920, 325))
                    if not is_sound_effect:
                        pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                    is_sound_effect = True
                else:
                    is_sound_effect = False

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_F11:  # F11 tuşuna basıldığında
                            if is_fullscreen:
                                # Küçük ekran moduna geç (1280x720)
                                screen = pygame.display.set_mode((1280, 720))
                                is_fullscreen = False
                            else:
                                # Tam ekran moduna geç
                                screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
                                is_fullscreen = True
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            if resumeButton.collidepoint(pygame.mouse.get_pos()):
                                textCenter("RESUME", "Edit Undo BRK", 40, (158, 0, 0), 640, 423)
                                counter = 4
                                pause_time = time.time()
                                while counter > 0:
                                    DrawCharacter()
                                    if time.time() - pause_time >= 1:
                                        pygame.draw.rect(screen, (0, 0, 0), buttonCenter(640, 265, 70, 70))
                                        textCenter(f"{counter-1}", "Edit Undo BRK", 64, (255, 255, 255), 640, 300)
                                        pause_time = time.time()
                                        counter -= 1
                                    # pygame.time.delay(1000)

                                    # pause_time = time.time()
                                    # Ekranı güncelleme
                                    pygame.display.flip()
                                    clock.tick(60)
                                is_paused = False
                            elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                                game_state = "menu"
                                is_paused = False
                                continue
                            elif ((pygame.mouse.get_pos()[0] - 320)**2 + (pygame.mouse.get_pos()[1] - 360)**2) <= 2500:
                                is_sound = not is_sound
                            elif ((pygame.mouse.get_pos()[0] - 960)**2 + (pygame.mouse.get_pos()[1] - 360)**2) <= 2500:
                                if is_music:
                                    pygame.mixer.music.pause()
                                    is_music = False
                                else:
                                    pygame.mixer.music.unpause()
                                    is_music = True
                # Ekranı güncelleme
                pygame.display.flip()
                clock.tick(60)

            # Yeni platform ekleme
            etime = time.time()
            if int(etime) - int(stime) >= 1:
                random_x = random.randint(1280, 1380)
                random_y = random.randint(250, 600)
                random_width = random.randint(100, 180)
                platforms.append(create_platform(random_x, random_y, random_width))
                stime = time.time()

            # Platformları hareket ettirme ve çizme
            for rect in platforms[:]:
                rect.x -= platformSpeed
                if rect.right < 0:  # Platform ekran dışına çıkmışsa
                    platforms.remove(rect)
                platform_scaled_texture = pygame.transform.scale(platformTexture, (rect.width, platformHeight))
                screen.blit(platform_scaled_texture, (rect.x, rect.y))
                # pygame.draw.rect(screen, (0, 255, 0), rect)

            Draw_Lava()
            DrawCharacter()

            # Karakter hareketi
            keys = pygame.key.get_pressed()
            if keys[pygame.K_a] and hitbox.x > 0:
                char_pos.x -= speed
                is_walking = True
            elif keys[pygame.K_d] and char_pos.x < screen.get_width() - character_width - 15:
                char_pos.x += speed
                is_walking = True
            elif (keys[pygame.K_s] or keys[pygame.K_DOWN] ) and is_falling:
                char_pos.y += falling_speed
            else:
                is_walking = False

            # Zıplama işlemi
            if keys[pygame.K_SPACE] and not is_jumping:
                character_y_velocity = jump_speed
                is_jumping = True
                is_walking = False
                sound_play("sounds_and_musics/character_jump.wav")

            if character_y_velocity > 0:
                is_falling = True
            else:
                is_falling = False

            if char_pos.bottom > 700:
                game_state = "retry"
                continue

            # Yerçekimi etkisi
            character_y_velocity += gravity
            char_pos.y += character_y_velocity

            # Platform Collusion
            for platform in platforms:
                if (char_pos.bottom > (platform.top - 10) and char_pos.bottom < (platform.top + 10)) and (hitbox.right >= platform.left and hitbox.left <= platform.right):
                    is_jumping = False
                    character_y_velocity = 0

            # Score sistemi
            current_time = pygame.time.get_ticks()  # Milisaniye olarak geçen zaman
            elapsed_time = (current_time - start_time) / 1000  # Saniyeye çevirir

            if elapsed_time >= 0.1:
                score += 1
                start_time = current_time

            screen.blit(pygame.font.SysFont("Edit Undo BRK", 30).render("Score: " + str(score), True, (0, 255, 0)), (10, 10))
            screen.blit(pygame.font.SysFont("Edit Undo BRK", 30).render("Platform Speed: " + str(f"{float(platformSpeed):.1f}"), True, (0, 255, 0)), (10, 40))

            if score > 50 and score % 100 == 0 and platformSpeed < 20:
                platformSpeed = platformSpeed * 1.01

            # Ekranı güncelleme
            pygame.display.flip()
            clock.tick(60)

        # Retry Ekranı
        elif game_state == "retry":
            retry()
            textCenter(f"SCORE: {score}", "Edit Undo BRK", 70, (0, 0, 0), 640, 320)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if retryButton.collidepoint(pygame.mouse.get_pos()):
                            reset_game()
                            char_pos.y = 100
                            character_y_velocity = 0
                            game_state = "play"
                        elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                            reset_game()
                            game_state = "menu"

            if retryButton.collidepoint(pygame.mouse.get_pos()):
                textCenter("RETRY", "Edit Undo BRK", 40, (158, 0, 0), 640, 423)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True
            elif mainmenuButton.collidepoint(pygame.mouse.get_pos()):
                textCenter("MAIN MENU", "Edit Undo BRK", 40, (158, 0, 0), 640, 533)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True
            else:
                is_sound_effect = False

            # Ekranı güncelleme
            pygame.display.flip()
            clock.tick(60)

pygame.quit()
sys.exit()
