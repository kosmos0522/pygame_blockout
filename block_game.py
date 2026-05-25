import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ブロック崩し")

running = True

# ===== ボール =====
bal_pos = [WIDTH // 2, HEIGHT // 2]
bal_size = 8
bal_color = WHITE
bal_spd = [5, 3]

# ===== パッド =====
pad_width = 120
pad_height = 15
pad_color = WHITE

pad_x = WIDTH // 2 - pad_width // 2
pad_y = HEIGHT - 40

pad_speed = 8

# ===== ブロック =====
block_width = 70
block_height = 25
block_color = WHITE

blocks = []

rows = 5
cols = 10

for row in range(rows):
    for col in range(cols):

        block_x = col * (block_width + 10) + 10
        block_y = row * (block_height + 10) + 50

        rect = pygame.Rect(
            block_x,
            block_y,
            block_width,
            block_height
        )

        blocks.append(rect)

clock = pygame.time.Clock()

while running:

    # ===== イベント =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ===== キー入力 =====
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        pad_x -= pad_speed

    if keys[pygame.K_RIGHT]:
        pad_x += pad_speed

    # ===== パッド画面外防止 =====
    if pad_x < 0:
        pad_x = 0

    if pad_x + pad_width > WIDTH:
        pad_x = WIDTH - pad_width

    # ===== ボール移動 =====
    bal_pos[0] += bal_spd[0]
    bal_pos[1] += bal_spd[1]

    # ===== 壁反射 =====
    if bal_pos[0] - bal_size <= 0 or bal_pos[0] + bal_size >= WIDTH:
        bal_spd[0] *= -1

    if bal_pos[1] - bal_size <= 0:
        bal_spd[1] *= -1

    # ===== パッド反射 =====
    if (
        pad_x <= bal_pos[0] <= pad_x + pad_width
        and pad_y <= bal_pos[1] + bal_size <= pad_y + pad_height
    ):
        bal_spd[1] *= -1

    # ===== ブロック衝突 =====
    ball_rect = pygame.Rect(
        bal_pos[0] - bal_size,
        bal_pos[1] - bal_size,
        bal_size * 2,
        bal_size * 2
    )

    for block in blocks:

        if ball_rect.colliderect(block):

            blocks.remove(block)

            bal_spd[1] *= -1

            break

    # ===== 描画 =====
    screen.fill(BLACK)

    # ブロック描画
    for block in blocks:
        pygame.draw.rect(screen, block_color, block)

    # ボール描画
    pygame.draw.circle(
        screen,
        bal_color,
        bal_pos,
        bal_size
    )

    # パッド描画
    pygame.draw.rect(
        screen,
        pad_color,
        (pad_x, pad_y, pad_width, pad_height)
    )

    # ===== 画面更新 =====
    pygame.display.flip()

    clock.tick(60)

pygame.quit()