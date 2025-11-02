#Libraries
import pygame
from pygame import mixer
import random
import sys
import time
from moviepy import VideoFileClip
pygame.init()
mixer.init()

# Background and Screen Settings
#clip = VideoFileClip("pics/background.mp4")
font = pygame.font.SysFont("consolas", 30)
screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
background = pygame.image.load("pics/deneme.jpg")
background = pygame.transform.scale(background, (1280, 720))
menu = pygame.image.load("pics/menuRunner.webp")
menu = pygame.transform.scale(menu,(1280,720))
lava = [pygame.transform.scale(pygame.image.load("pics/Lava_Floor_1.png"), (1280, 60)),
        pygame.transform.scale(pygame.image.load("pics/Lava_Floor_2.png"), (1280, 60)),
        pygame.transform.scale(pygame.image.load("pics/Lava_Floor_3.png"), (1280, 60))]
lavaCount = 0

# Sound and Music Settings
jumping_sound = pygame.mixer.Sound("sounds_and_musics/character_jump.wav")
menu_music = mixer.music.load("sounds_and_musics/menu_song.mp3")
game_music = pygame.mixer.Sound("sounds_and_musics/game_music.ogg")
sound_level = 0.5
music_playing = True
is_sound_effect = False
is_sound_on = True
is_music_on = True
mixer.music.set_volume(sound_level)

# Story Settings
special_font = pygame.font.Font("font and license/ParchmentMf.ttf",42) 
score_font = pygame.font.Font("font and license/ParchmentMf.ttf",80) 
story_text = ("\"According to legend,\na female knight and the kingdom's prince\ndefied the rigid laws of their realm,\nbound together by a forbidden love.\n"
    "Their passion, however, invoked betrayal and divine wrath.\nAccused of treason and sentenced to death,\nthey vowed to reunite no matter the cost.\n"
    "But the gods, enraged, cast them apart for eternity:\nthe knight to the depths of hell,\nand the prince to the heights of heaven.\n"
    "Now, the knight leaps across fiery platforms,\neach jump fueled by the hope of reaching her beloved.\n"
    "Will her escape from hell?\nbecome a testament to the power of their love,\nor is she doomed to eternal torment?\n"
    "One thing is certain:love can defy even the flames of hell.\""
)
end_story_text = ("\"Against all odds, the knight's resolve shone brighter than the infernal flames that sought to consume her.\n"
      "With each leap, she defied the despair of hell, fueled by the promise of reuniting with her prince.\n"
       "The platforms crumbled beneath her feet, but her determination never wavered.\n"
       "Finally, with one last leap,\nshe reached the threshold of hell—a glowing portal radiating a light that pierced the suffocating darkness.\n"
        "As she stepped through, the searing heat gave way to an otherworldly stillness.\n"
        "She found herself in the shadowed realm of limbo,\nwhere time stood still and souls lingered between salvation and damnation.\n"
        "Collapsing to her knees, she gazed at the expanse of the void.\nHer battle had ended, but her journey was far from over.\n"
        "A voice, faint yet achingly familiar, whispered through the stillness: 'I'll find you, my love.'\n"
        "With a faint smile, she rose and whispered back, 'I'll be waiting.' \"\n"
        "                   To be continued…                                         PRESS ESC TO RETURN TO MENU")
lines = end_story_text.split("\n")
end_background =pygame.image.load("pics/story_background.jpg")
end_background = pygame.transform.scale(end_background,(1280,720))
# statue
statue = [  pygame.transform.scale(pygame.image.load("pics/Character/I1.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I2.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I3.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I4.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I5.png"), (933, 700)).convert_alpha(),
            pygame.transform.scale(pygame.image.load("pics/Character/I6.png"), (933, 700)).convert_alpha()]

animation = 0

# Animations
falling = [pygame.transform.scale(pygame.image.load("pics/character/F1.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/F2.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/F3.png"), (128, 96))]
jumping = [pygame.transform.scale(pygame.image.load("pics/character/J1.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/J2.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/J3.png"), (128, 96))]
walking = [pygame.transform.scale(pygame.image.load("pics/character/W1.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W2.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W3.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W4.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W5.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W6.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W7.png"), (128, 96)),
           pygame.transform.scale(pygame.image.load("pics/character/W8.png"), (128, 96))]
standing = [pygame.transform.scale(pygame.image.load("pics/character/I1.png"), (128, 96)),
            pygame.transform.scale(pygame.image.load("pics/character/I2.png"), (128, 96)),
            pygame.transform.scale(pygame.image.load("pics/character/I3.png"), (128, 96)),
            pygame.transform.scale(pygame.image.load("pics/character/I4.png"), (128, 96)),
            pygame.transform.scale(pygame.image.load("pics/character/I5.png"), (128, 96)),
            pygame.transform.scale(pygame.image.load("pics/character/I6.png"), (128, 96))]

# Fonts and Colors
font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 50)
white = (255, 255, 255)
red = (200, 0, 0)

# Character Settings
character = pygame.transform.scale(pygame.image.load("pics/character/I1.png"), (128, 96))
char_pos = character.get_rect()
character_width = 64
character_height = 110
character_x_position = 300
character_y_position = 300
char_pos.topleft = (character_x_position, character_y_position)

falling_speed = 5
speed = 8  #14
gravity = 0.3  #0.3
jump_speed = -17  #-20
character_y_velocity = 0  #30
is_jumping = False
is_falling = False
is_walking = False
walkCount = 0
can_air_jump = True  # New flag for air jump

platforms = []
platformSpeed = 10.0
platform_texture = pygame.image.load("pics/platform.png")
platform_texture_width = 96
platform_texture_height = 32

''' Power-Up Settings '''
# Shield power-up
shield_power_ups = []
shield_power_up_texture = pygame.transform.scale(pygame.image.load("pics/shield.png").convert_alpha(),(56,56))
shield_power_up_texture.set_colorkey((255, 255, 255))
shield_start_time = time.time()
shield_power_up_duration = 0
is_shield_power_up_on = False
shieldSpeed = 7

# 2X power-up
coin_power_ups = []
coin_power_up_texture = pygame.transform.scale(pygame.image.load("pics/coin.png").convert_alpha(),(56,56))
coin_power_up_texture.set_colorkey((255, 255, 255))
coin_start_time = time.time()
coin_power_up_duration = 0
is_coin_power_up_on = False
coinSpeed = 9

# Uwu power-up
switch_power_ups = []
switch_power_up_texture = pygame.transform.scale(pygame.image.load("pics/uwu.png").convert_alpha(),(112,56))
switch_power_up_texture.set_colorkey((255, 255, 255))
switch_start_time = time.time()
switch_power_up_duration = 0
is_switch_power_up_on = False
switchSpeed = 12

# Death power-up
death_power_ups = []
death_power_up_texture = pygame.transform.scale(pygame.image.load("pics/death.png").convert_alpha(),(56,56))
death_power_up_texture.set_colorkey((255,255,255))
death_start_time = time.time()
is_death_power_up_on = False
deathSpeed = 15

# Slow power-up
slow_power_ups = []
slow_power_up_texture = pygame.transform.scale(pygame.image.load("pics/slow.png").convert_alpha(),(56,56))
slow_power_up_texture.set_colorkey((255,255,255))
slow_start_time = time.time()
is_slow_power_up_on = False
slowSpeed = 8

# Time and Fps Settings
start_time = pygame.time.get_ticks()  # Milisaniye, başlangıç zamanı
stime = time.time()
#fps = int(clip.fps)
clock = pygame.time.Clock()

# Oyun döngüsü
running = True
is_fullscreen = True
is_story_on = False
game_state = "menu"
screen_copy = None
#score_table = pygame.image.load("pics/Score.webp")
score = 0

# Functions
def play_menu_music():
    global music_playing
    if music_playing and not mixer.music.get_busy():
        mixer.music.play(-1, 0.0)  # Sonsuz döngüde çalsın
        
def play_jump_sound():
    mixer.music.stop()  # Menu müziğini durdur
    jumping_sound.play()

def create_platform(x, y, width):
    rect = pygame.Rect(x, y, width, 20)
    return rect

def create_shield_power_up(x,y):
    shield = pygame.Rect(x,y,64,64)
    return shield

def create_coin_power_up(x,y):
    coin = pygame.Rect(x,y,64,64)
    return coin

def create_death_power_up(x,y):
    death = pygame.Rect(x,y,64,64)
    return death

def create_switch_power_up(x,y):
    switch = pygame.Rect(x,y,64,64)
    return switch

def create_slow_power_up(x,y):
    slow = pygame.Rect(x,y,64,64)
    return slow

def draw_text_with_strike(surface, text, font, color, x, y):
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))
    # Çizgi çizmek için
    text_width, text_height = font.size(text)
    pygame.draw.line(surface, color, (x, y + text_height // 2), (x + text_width, y + text_height // 2), 2)

def draw_text(surface, text, font, color, x, y):
    font = pygame.font.Font("Edit Undo BRK", 60)
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))

def textCenter(text, font, size, color, x, y):
    write = pygame.font.SysFont(font, size).render(text, True, color)
    write_pos = write.get_rect()
    write_pos.center = (x, y)
    screen.blit(write, write_pos)

def Draw_Lava():
    global lavaCount
    if lavaCount >= 30:
        lavaCount = 0
    screen.blit(lava[lavaCount//10], (0,670))
    lavaCount += 1

def buttonCenter(width, height, color, x, y):
    pygame.draw.rect(screen, color, [x-(width/2), y, width, height])

def draw_menu():
    '''
    buttonColor = (255, 255, 255)
    fontColor = (0, 0, 0)
    textCenter("Runner Forever!", "Edit Undo BRK", 120, (158, 0, 0), 640, 150)

    # Play Button
    buttonCenter(220, 64, buttonColor, 640, 300)
    textCenter("PLAY", "Edit Undo BRK", 60, fontColor, 640, 332)

    # Credit Button
    buttonCenter(220, 64, buttonColor, 640, 374)
    textCenter("CREDIT", "Edit Undo BRK", 60, fontColor, 640, 406)

    # Exit Button
    buttonCenter(220, 64, buttonColor, 640, 448)
    textCenter("EXIT", "Edit Undo BRK", 60, (0, 0, 0),640, 480)

    buttonCenter(220, 64, buttonColor, 640, 522)
    
    if not is_music_on:
        draw_text_with_strike(screen, "MUSIC", font,(0, 0, 0), 640, 554)
    else:
        textCenter("MUSIC", "Edit Undo BRK", 60, (0, 0, 0), 640, 554)
    '''
    screen.blit(menu,(0,0))
    pygame.display.flip()    

def draw_story():
    global animation
    mixer.music.pause()
    screen.fill((0, 0, 0))
    pos_x = pygame.display.get_window_size()[0] - statue[0].get_width() + 180
    screen.blit(pygame.image.load("pics/story.png"), (100, 0))
    screen.blit(special_font.render(("PRESS ESC TO RETURN TO MENU"),True,(255,255,255)),(700,20) )
    if animation + 1 >= 36:
        animation = 0
    screen.blit(statue[animation//12], (pos_x, 0))
    animation += 1     
    pygame.display.flip()

def draw_end():
    global lines
    y_offset = 0
    mixer.music.pause()    
    screen.fill((0,0,0))
    screen.blit(end_background,(0,0))
    for line in lines:
        rendered_line = special_font.render(line, True, (0, 0, 0))
        screen.blit(rendered_line, (10, 10 + y_offset))  # x = 50, y offset = 50 + artış
        y_offset += rendered_line.get_height() + 10
    pygame.display.flip()

def draw_over():
    global is_sound_effect  # Burada global olarak belirtiyoruz
    screen.fill("white")
    #screen.blit(score_table, (10, 10))
    screen.blit(score_font.render("SCORE: " + str(score), True, (0, 0, 0)), (10, 10))
    buttonColor = (128,128,128)
    fontColor = (0, 0, 0)
    
    # "GAME OVER" yazısını merkezle
    textCenter("YOU ARE DEAD!", "Edit Undo BRK", 120, (0, 0, 0), 640, 230)
    # Play Again Button
    buttonCenter(250, 80, buttonColor, 640, 360)
    textCenter("PLAY AGAIN", "Edit Undo BRK", 60, fontColor, 640, 400)

    # Exit Button
    buttonCenter(250, 80, buttonColor, 640, 500)
    textCenter("MENU", "Edit Undo BRK", 60, fontColor, 640, 540)

    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    # Butonlar üzerine gelince ses ve renk değişimi
    if (520 < mouse_x < 760) and (360 < mouse_y < 440):
        textCenter("PLAY AGAIN", "Edit Undo BRK", 60, (255,255,255), 640, 395)  # Renk beyaz, ana menüdeki yazı rengiyle aynı
        if not is_sound_effect:
            pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
            is_sound_effect = True

    elif (520 < mouse_x < 760) and (500 < mouse_y < 580):
        textCenter("MENU", "Edit Undo BRK", 60, (255,255,255), 640, 535)  # Renk beyaz, ana menüdeki yazı rengiyle aynı
        if not is_sound_effect:
            pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
            is_sound_effect = True
    else:
        is_sound_effect = False

def draw_pause():
    global is_sound_effect  # Burada global olarak belirtiyoruz
    screen.fill("white")
    #screen.blit(score_table, (10, 10))
    screen.blit(score_font.render("SCORE: " + str(score), True, (0, 0, 0)), (10, 10))
    buttonColor = (128,128,128)
    fontColor = (0, 0, 0)
    
    # Play Again Button
    buttonCenter(250, 80, buttonColor, 640, 360)
    textCenter("RESUME", "Edit Undo BRK", 60, fontColor, 640, 400)

    # Exit Button
    buttonCenter(250, 80, buttonColor, 640, 500)
    textCenter("MENU", "Edit Undo BRK", 60, fontColor, 640, 540) 

    # Sound button
    pygame.draw.circle(screen, (175, 175, 175), (320, 360), 50, 0)
    screen.blit((pygame.transform.scale(pygame.image.load("pics/Sound_Icon.png"), (70, 70))), (283, 325))
    if not is_sound_on:
        pygame.draw.line(screen, (0, 0, 0), (348, 322), (292, 398), 6)

    # Music button
    pygame.draw.circle(screen, (175, 175, 175), (960, 360), 50, 0)
    screen.blit((pygame.transform.scale(pygame.image.load("pics/Music_Icon.png"), (70, 70))), (920, 325))
    if not is_music_on:
        pygame.draw.line(screen, (0, 0, 0), (988, 322), (932, 398), 6)

    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    # Butonlar üzerine gelince ses ve renk değişimi
    if (520 < mouse_x < 760) and (360 < mouse_y < 440):
        textCenter("RESUME", "Edit Undo BRK", 60, (255,255,255), 640, 395)  # Renk beyaz, ana menüdeki yazı rengiyle aynı
        if not is_sound_effect:
            pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
            is_sound_effect = True

    elif (520 < mouse_x < 760) and (500 < mouse_y < 580):
        textCenter("MENU", "Edit Undo BRK", 60, (255,255,255), 640, 535)  # Renk beyaz, ana menüdeki yazı rengiyle aynı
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

def reset_game():
    global character_x_position, character_y_position, speed,character_y_velocity, is_jumping, platforms, stime, screen_copy, score,platformSpeed,is_death_power_up_on,switch_power_up_duration,shield_start_time,coin_start_time,death_start_time,switch_start_time,slow_start_time,shieldSpeed,coinSpeed,switchSpeed
    # Karakterin başlangıç konumunu sıfırla
    character_x_position = 300
    character_y_position = 300
    char_pos.topleft = (character_x_position,character_y_position)
    character_y_velocity = 0
    is_jumping = False
    # Platformları sıfırla
    platforms.clear()
    coin_power_ups.clear()
    shield_power_ups.clear()
    death_power_ups.clear()
    switch_power_ups.clear()
    slow_power_ups.clear()
    is_death_power_up_on = False
    switch_power_up_duration = 0
    shield_start_time = time.time()
    coin_start_time = time.time()
    death_start_time = time.time()
    switch_start_time = time.time()
    slow_start_time = time.time()
    stime = time.time()
    score = 0
    platformSpeed = 10
    shieldSpeed = 7
    coinSpeed = 9
    switchSpeed = 12
    speed = 8

def DrawCharacter():
    global walkCount,is_shield_power_up_on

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
    # pygame.draw.rect(screen, (255, 0, 0), (char_pos), 2)
    if (is_shield_power_up_on == True) and (shield_power_up_duration >0):
        pygame.draw.circle(screen, (240, 240, 240), (char_pos.centerx-5, char_pos.centery),48,3)       

while running:
    if game_state != "over":
        screen.blit(background, (0, 0))       

    if score >= 1000000:
        game_state = "end"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                if is_fullscreen:
                    screen = pygame.display.set_mode((1280, 720))  # Küçük ekran moduna geç
                    is_fullscreen = False
                else:
                    screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)  # Tam ekran moduna geç
                    is_fullscreen = True
                pygame.display.flip()

        if game_state == "menu":
            if is_music_on == True:
                play_menu_music()
            draw_menu()  
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if (530 < pygame.mouse.get_pos()[0] < 750) and (322 < pygame.mouse.get_pos()[1] < 386):
                        reset_game()
                        game_state = "play"

                    elif (530 < pygame.mouse.get_pos()[0] < 730) and (407 < pygame.mouse.get_pos()[1] < 471):
                        game_state = "story"
                        #is_story_on = True

                    elif (530 < pygame.mouse.get_pos()[0] < 736) and (487 < pygame.mouse.get_pos()[1] < 551):
                        if is_music_on:
                            mixer.music.pause() # Stop the music
                            is_music_on = False  # Toggle music off
                        else:
                            mixer.music.unpause()  # Restart the music in loop
                            is_music_on = True  # Toggle music on

                    elif (530 < pygame.mouse.get_pos()[0] < 730) and (568 < pygame.mouse.get_pos()[1] < 632):
                        print("Credits Printed")    

                    elif (530 < pygame.mouse.get_pos()[0] < 730) and (650 < pygame.mouse.get_pos()[1] < 714):
                        running = False   

            if (530 < pygame.mouse.get_pos()[0] < 750) and (322 < pygame.mouse.get_pos()[1] < 386):
                textCenter("PLAY", "Edit Undo BRK", 60, (0, 0, 0), 630, 354)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True

            elif (530 < pygame.mouse.get_pos()[0] < 730) and (407 < pygame.mouse.get_pos()[1] < 471):
                textCenter("STORY", "Edit Undo BRK", 60, (0, 0, 0), 630, 439)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True

            elif (530 < pygame.mouse.get_pos()[0] < 736) and (487 < pygame.mouse.get_pos()[1] < 551):
                textCenter("MUSIC", "Edit Undo BRK", 60, (0, 0, 0), 633, 519)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True

            elif (530 < pygame.mouse.get_pos()[0] < 730) and (568 < pygame.mouse.get_pos()[1] < 632):
                textCenter("CREDITS", "Edit Undo BRK", 60, (0, 0, 0), 630, 600)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True 

            elif (530 < pygame.mouse.get_pos()[0] < 730) and (650 < pygame.mouse.get_pos()[1] < 714):
                textCenter("EXIT", "Edit Undo BRK", 60, (0, 0, 0), 628, 682)
                if not is_sound_effect:
                    pygame.mixer.Sound("sounds_and_musics/buttonCheck.wav").play()
                is_sound_effect = True       

            else:
                is_sound_effect = False

        # Ekranı güncelleme
            pygame.display.flip()
            clock.tick(60)

        if game_state == "story":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"

            draw_story()

        if game_state == "end":
            draw_end()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    reset_game()
                    game_state = "menu"

        if game_state == "over":
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Play Again Button
                if 520 < mouse_x < 760 and 360 < mouse_y < 440:
                    reset_game()
                    game_state = "play"
                # Quit Button
                if 520 < mouse_x < 760 and 500 < mouse_y < 580:
                    game_state = "menu"  # Ana menüye dön
                    reset_game()

        if game_state == "pause": 
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 520 < mouse_x < 760 and 360 < mouse_y < 440:
                    game_state = "play"
                elif 520 < mouse_x < 760 and 500 < mouse_y < 580:
                    game_state = "menu"  # Ana menüye dön
                    reset_game()
                
                elif ((mouse_x - 320)**2 + (mouse_y - 360)**2) <= 2500:
                    is_sound_on = not is_sound_on

                elif ((mouse_x - 960)**2 + (mouse_y - 360)**2) <= 2500:
                    if is_music_on:
                        pygame.mixer.music.pause()
                        is_music_on = False
                    else:
                        pygame.mixer.music.unpause()
                        is_music_on = True                

    if game_state == "over":
        #if screen_copy:
            #screen.blit(screen_copy, (0, 0))
        pygame.mixer.Sound("sounds_and_musics/death.wav")
        draw_over()
        pygame.display.flip()    
        continue

    if game_state == "pause":
        draw_pause()
        pygame.display.flip()
        continue

    if game_state == "play":
        #print(platformSpeed)
        DrawCharacter()
        mixer.music.stop()

        # Score sistemi
        current_time = pygame.time.get_ticks()  # Milisaniye olarak geçen zaman
        elapsed_time = (current_time - start_time) / 1000  # Saniyeye çevirir

        if (elapsed_time >= 0.1) and (coin_power_up_duration >0):
            score += 20
            start_time = current_time
            shield_power_up_duration -= 0.1
            coin_power_up_duration -= 0.1
            switch_power_up_duration -= 0.1  

        elif (elapsed_time >= 0.1):
            score +=10
            start_time = current_time
            shield_power_up_duration -= 0.1
            coin_power_up_duration -= 0.1
            switch_power_up_duration -= 0.1        
        
        #screen.blit(score_table, (10, 10))
        screen.blit(score_font.render("SCORE: " + str(score), True, (255, 255, 255)), (10, 10))

        if score > 50 and score % 100 == 0:
            platformSpeed = min(platformSpeed * 1.002, 25)  # Limit the speed increment to prevent it from becoming unplayable.
            shieldSpeed = min(shieldSpeed * 1.002,12)
            coinSpeed = min(coinSpeed* 1.003,15)
            switchSpeed = min(switchSpeed * 1.001,15)
            speed = min(speed * 1.001, 12)

        # Yeni platform ekleme
        etime = time.time()
        if int(etime) - int(stime) >= 1 and len(platforms) <=2:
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
            platform_scaled_texture = pygame.transform.scale(platform_texture, (rect.width, platform_texture_height))
            screen.blit(platform_scaled_texture, (rect.x, rect.y))

        shield_end_time = time.time()
        if int(shield_end_time) - int(shield_start_time) >= 5:
            random_x = random.randint(1280, 1380)
            random_y = random.randint(250, 600)
            shield_power_ups.append(create_shield_power_up(random_x, random_y))
            shield_start_time = time.time()

        for shield in shield_power_ups[:]:
            shield.x -= shieldSpeed
            if shield.right < 0:  # Platform ekran dışına çıkmışsa
                shield_power_ups.remove(shield)
            screen.blit(shield_power_up_texture, (shield.x, shield.y))  
            #print(f"Shield position: ({shield.x}, {shield.y})")

        coin_end_time = time.time()
        if int(coin_end_time) - int(coin_start_time) >= 3:
            random_x = random.randint(1280, 1380)
            random_y = random.randint(250, 600)
            coin_power_ups.append(create_coin_power_up(random_x, random_y))
            coin_start_time = time.time()

        for coin in coin_power_ups[:]:
            coin.x -= coinSpeed
            if coin.right < 0:  # Platform ekran dışına çıkmışsa
                coin_power_ups.remove(coin)
            screen.blit(coin_power_up_texture, (coin.x, coin.y))  
            #print(f"coin position: ({coin.x}, {coin.y})")

        death_end_time = time.time()
        if int(death_end_time) - int(death_start_time) >= 20:
            random_x = random.randint(1280, 1380)
            random_y = random.randint(0, 500)
            death_power_ups.append(create_death_power_up(random_x, random_y))
            death_start_time = time.time()

        for death in death_power_ups[:]:
            death.x -= deathSpeed
            if death.right < 0:  # Platform ekran dışına çıkmışsa
                death_power_ups.remove(death)
            screen.blit(death_power_up_texture, (death.x, death.y))  
            #print(f"death position: ({death.x}, {death.y})")

        switch_end_time = time.time()
        if int(switch_end_time) - int(switch_start_time) >= 6:
            random_x = random.randint(1280, 1380)
            random_y = random.randint(250, 600)
            switch_power_ups.append(create_switch_power_up(random_x, random_y))
            switch_start_time = time.time()

        for switch in switch_power_ups[:]:
            switch.x -= switchSpeed
            if switch.right < 0:  # Platform ekran dışına çıkmışsa
                switch_power_ups.remove(switch)
            screen.blit(switch_power_up_texture, (switch.x, switch.y))  
            #print(f"switch position: ({switch.x}, {switch.y})")  

        slow_end_time = time.time()
        if int(slow_end_time) - int(slow_start_time) >= 10:
            random_x = random.randint(1280, 1380)
            random_y = random.randint(0, 500)
            slow_power_ups.append(create_slow_power_up(random_x, random_y))
            slow_start_time = time.time()

        for slow in slow_power_ups[:]:
            slow.x -= slowSpeed
            if slow.right < 0:  # Platform ekran dışına çıkmışsa
                slow_power_ups.remove(slow)
            screen.blit(slow_power_up_texture, (slow.x, slow.y))  
            #print(f"slow position: ({slow.x}, {slow.y})")              
     
        # Karakter hareketi
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT])and (char_pos.x < screen.get_width() - (character_width + 10)) and (switch_power_up_duration > 0):
            char_pos.x += speed
            is_walking = True
        elif (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and (char_pos.x > -40) and (switch_power_up_duration >0):
            char_pos.x -= speed
            is_walking = True
        elif (keys[pygame.K_a] or keys[pygame.K_LEFT]) and char_pos.x > -40:
            char_pos.x -= speed
            is_walking = True
        elif (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and char_pos.x < screen.get_width() - (character_width + 10):
            char_pos.x += speed
            is_walking = True
        elif (keys[pygame.K_s] or keys[pygame.K_DOWN] ) and is_falling:
            char_pos.y += falling_speed
        elif keys[pygame.K_ESCAPE]:
            game_state = "pause"    
        else:
            is_walking = False

        # Zıplama işlemi
        if keys[pygame.K_SPACE]:
            if not is_jumping and is_sound_on:
                play_jump_sound()
            if not is_jumping and not is_falling:
                character_y_velocity = jump_speed
                is_jumping = True
                is_walking = False
            elif can_air_jump:  # Allow air jump
                character_y_velocity = jump_speed
                is_jumping = True
                can_air_jump = False

        if character_y_velocity > 0:
            is_falling = True
        else:
            is_falling = False

        if char_pos.bottom > 690:
                if shield_power_up_duration >0:
                    if is_sound_on:
                        play_jump_sound()
                    character_y_velocity = jump_speed
                    is_jumping = True
                    is_falling = False
                    is_shield_power_up_on = False
                    shield_power_up_duration = 0
                else:
                    if is_sound_on:
                        pygame.mixer.Sound("sounds_and_musics/death.wav").play()    
                    game_state = "over"
                    draw_over() 
        elif is_death_power_up_on:
            game_state = "over"
            draw_over()             

        # Yerçekimi etkisi
        character_y_velocity += gravity
        char_pos.y += character_y_velocity

        # Collusion Settings
        for platform in platforms:
            if (char_pos.bottom > (platform.top - 3) and char_pos.bottom < (platform.top + 17)) and (char_pos.right >= platform.left) and (char_pos.left <= platform.right):
                is_jumping = False
                is_falling = False
                character_y_velocity = 0
                can_air_jump = True  # Reset air jump ability

        for shield in shield_power_ups:
            if(char_pos.colliderect(shield)):
                if is_sound_on:
                    pygame.mixer.Sound("sounds_and_musics/power_up.wav").play()
                shield_power_ups.remove(shield)
                is_shield_power_up_on = True
                shield_power_up_duration = 10

        for coin in coin_power_ups:
            if(char_pos.colliderect(coin)):
                if is_sound_on:
                    pygame.mixer.Sound("sounds_and_musics/power_up.wav").play()
                coin_power_ups.remove(coin)
                is_coin_power_up_on = True
                coin_power_up_duration = 10

        for death in death_power_ups:
            if(char_pos.colliderect(death)):
                if is_sound_on:
                    pygame.mixer.Sound("sounds_and_musics/death.wav").play()
                death_power_ups.remove(death)
                is_death_power_up_on = True
                is_shield_power_up_on = False
                shield_power_up_duration = 0 

        for switch in switch_power_ups:
            if(char_pos.colliderect(switch)):
                if is_sound_on:
                    pygame.mixer.Sound("sounds_and_musics/power_up.wav").play()
                switch_power_ups.remove(switch)
                is_switch_power_up_on = True
                switch_power_up_duration = 10  

        for slow in slow_power_ups:
            if(char_pos.colliderect(slow)):
                if is_sound_on:
                    pygame.mixer.Sound("sounds_and_musics/power_up.wav").play()
                slow_power_ups.remove(slow)
                platformSpeed = 10   
                shieldSpeed = 7
                coinSpeed = 9
                switchSpeed = 12  
                speed = 8           

        Draw_Lava()        
        # Karakter yere inince zıplamayı durdur
        if char_pos.y >= screen.get_height() - character_height:
            char_pos.y = screen.get_height() - character_height
            is_jumping = False
            character_y_velocity = 0
            can_air_jump = True  # Reset air jump ability

        # Ekranı güncelleme
        pygame.display.flip()
        clock.tick(60)
pygame.quit()
sys.exit()