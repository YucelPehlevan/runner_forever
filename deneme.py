import pygame
import random

pygame.init()

# Ekran boyutları
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Renkler
BLACK = (0, 0, 0)
LAVA_COLOR = (255, 69, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Karakter
character = pygame.Rect(400, 200, 40, 40)  # Başlangıç pozisyonu
gravity = 0.5  # Yerçekimi
velocity_y = 0  # Düşüş hızı
on_ground = False  # Zeminde mi?

# Parçacık sınıfı
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.dx = random.uniform(-3, 3)  # Rastgele yönlerde hareket
        self.dy = random.uniform(-3, -1)  # Yukarı doğru hareket
        self.size = random.randint(3, 6)  # Rastgele boyut
        self.life = random.randint(20, 40)  # Ömrü

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.dy += 0.2  # Yerçekimi etkisi
        self.life -= 0.5  # Daha yavaş kaybolsun
        if self.size > 0:
            self.size -= 0.05  # Yavaşça küçülme efekti

    def draw(self, surface):
        if self.size > 0 and self.life > 0:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y-50)), int(self.size))  # DAİRE KULLANDIK!

# Parçacık listesi
particles = []

def create_particles(x, y):
    print("Parçacıklar oluşturuluyor!")  # Debug
    for _ in range(50):  # 50 parçacık oluştur
        particles.append(Particle(x + random.randint(-10, 10), y + random.randint(-10, 10), WHITE)) 

running = True
while running:
    screen.fill(BLACK)

    # Olayları kontrol et
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Hareket kontrolü
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        character.x -= 5
    if keys[pygame.K_RIGHT]:
        character.x += 5
    
    # Yerçekimi uygulama
    if not on_ground:
        velocity_y += gravity
        character.y += velocity_y

    # Lava düştü mü?
    if character.y > HEIGHT - 50:
        create_particles(character.x + 20, character.y + 20)  # Pikseller saçılacak
        character.y = 200  # Karakteri yukarı sıfırla
        velocity_y = 0

    # Parçacıkları güncelle ve çiz
    for particle in particles[:]:
        particle.update()
        if particle.life <= 0:
            particles.remove(particle)
        else:
            particle.draw(screen)

    # Karakteri ve lavayı çiz
    pygame.draw.rect(screen, BLUE, character)
    pygame.draw.rect(screen, LAVA_COLOR, (0, HEIGHT - 50, WIDTH, 50))  # Lava

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
