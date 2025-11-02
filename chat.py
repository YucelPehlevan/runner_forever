import pygame

# Pygame'i başlat
pygame.init()

# Mixer modülünü başlat
pygame.mixer.init()

# Menü müziği yükle ve başlat
pygame.mixer.music.load("sounds_and_musics/menu_song.mp3")
pygame.mixer.music.play(-1)  # Menü müziği sonsuz döngüde çalıyor

# Oyun müziği ve zıplama sesi yükle
game_music = pygame.mixer.Sound("sounds_and_musics/game_music.ogg")
jump_sound = pygame.mixer.Sound("sounds_and_musics/character_jump.wav")

# Oyun müziği için bir kanal ayır
game_music_channel = pygame.mixer.Channel(1)

# Ekran ve temel ayarlar
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Menu and Game Music Example")
clock = pygame.time.Clock()

# Durumlar
in_game = False

# Oyun döngüsü
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Oyuna geçiş (örneğin bir tuşa basıldığında)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:  # Boşluk tuşuna basılırsa
                if not in_game:
                    # Menü müziğini durdur
                    pygame.mixer.music.stop()
                    # Oyun müziğini ayrı bir kanalda başlat
                    game_music_channel.play(game_music, loops=-1)  # Sonsuz döngü
                    in_game = True
                else:
                    # Oyun müziğini durdur ve menüye dön
                    game_music_channel.stop()
                    pygame.mixer.music.play(-1)  # Menü müziğini yeniden başlat
                    in_game = False

            # Zıplama sesi (örnek)
            if event.key == pygame.K_UP:  # Yukarı ok tuşu
                jump_sound.play()  # Zıplama sesi çal

    # Ekranı doldur
    screen.fill((30, 30, 30) if in_game else (100, 100, 100))  # Duruma göre renk değiştir
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
