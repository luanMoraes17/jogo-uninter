import pygame
import random
import os
import traceback

pygame.init()

# Configurações da tela
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender - Demo")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Carregar imagens a partir do diretório do script (evita problema de cwd)
script_dir = os.path.dirname(__file__)
assets_dir = os.path.join(script_dir, "assets")
try:
    player_img = pygame.image.load(os.path.join(assets_dir, "player.png"))
except Exception as e:
    print("Aviso: não foi possível carregar assets/player.png:", e)
    player_img = pygame.Surface((60, 60))
    player_img.fill((0, 255, 0))
try:
    enemy_img = pygame.image.load(os.path.join(assets_dir, "enemy.png"))
except Exception as e:
    print("Aviso: não foi possível carregar assets/enemy.png:", e)
    enemy_img = pygame.Surface((50, 50))
    enemy_img.fill((255, 0, 0))
try:
    background_img = pygame.image.load(
        os.path.join(assets_dir, "background.png"))
except Exception as e:
    print("Aviso: não foi possível carregar assets/background.png:", e)
    background_img = pygame.Surface((WIDTH, HEIGHT))
    background_img.fill((0, 0, 0))

# Redimensionar imagens
player_img = pygame.transform.scale(player_img, (60, 60))
enemy_img = pygame.transform.scale(enemy_img, (50, 50))
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))

# Player
player = pygame.Rect(WIDTH//2 - 30, HEIGHT - 80, 60, 60)
player_speed = 7

# Balas
bullets = []
bullet_speed = 10

# Inimigos
enemies = []
enemy_speed = 4
spawn_timer = 0

score = 0
game_state = "menu"


def draw_text(text, x, y):
    render = font.render(text, True, (255, 255, 255))
    screen.blit(render, (x, y))


while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if game_state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = "game"

        elif game_state == "game":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    bullets.append(pygame.Rect(
                        player.x + 25, player.y, 10, 20))

        elif game_state == "gameover":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = "menu"
                    score = 0
                    enemies.clear()
                    bullets.clear()
                    player.x = WIDTH//2 - 30

    screen.blit(background_img, (0, 0))

    if game_state == "menu":
        draw_text("SPACE DEFENDER", 250, 180)
        draw_text("Controles:", 330, 240)
        draw_text("A / D - Mover", 300, 280)
        draw_text("SHIFT - Atirar", 300, 310)
        draw_text("ENTER - Iniciar", 270, 380)

    elif game_state == "game":

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and player.x > 0:
            player.x -= player_speed
        if keys[pygame.K_d] and player.x < WIDTH - 60:
            player.x += player_speed

        spawn_timer += 1
        if spawn_timer > 40:
            enemies.append(pygame.Rect(
                random.randint(0, WIDTH - 50), 0, 50, 50))
            spawn_timer = 0

        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.y < 0:
                bullets.remove(bullet)

        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.y > HEIGHT:
                game_state = "gameover"

            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 1
                    break

            if enemy.colliderect(player):
                game_state = "gameover"

        screen.blit(player_img, player)

        for bullet in bullets:
            pygame.draw.rect(screen, (255, 255, 255), bullet)

        for enemy in enemies:
            screen.blit(enemy_img, enemy)

        draw_text(f"Pontos: {score}", 10, 10)

    elif game_state == "gameover":
        draw_text("GAME OVER", 300, 250)
        draw_text(f"Pontuação: {score}", 310, 300)
        draw_text("Pressione ENTER para voltar", 230, 350)

    pygame.display.flip()
