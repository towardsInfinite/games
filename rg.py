import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 700
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Blocks")

WHITE = (255, 255, 255)
PURPLE = (128, 0, 140)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont("arial", 30)


class GameObject:
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


class Player(GameObject):
    def __init__(self):
        super().__init__(WIDTH // 2, HEIGHT - 80, 60, 30, PURPLE)
        self.speed = 7

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        self.rect.x = max(0, min(WIDTH - self.rect.width, self.rect.x))


class FallingBlock(GameObject):
    def __init__(self):
        x = random.randint(0, WIDTH - 30)
        super().__init__(x, 0, 30, 30, BLUE)
        self.speed = random.randint(4, 7)

    def update(self):
        self.rect.y += self.speed

    def reset(self):
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = 0
        self.speed = random.randint(4, 7)


class Game:
    def __init__(self):
        self.player = Player()
        self.blocks = [FallingBlock() for _ in range(3)]
        self.score = 0
        self.lives = 3
        self.running = True

    def draw_text(self, text, x, y, color=PURPLE):
        label = FONT.render(text, True, color)
        SCREEN.blit(label, (x, y))

    def check_collisions(self):
        for block in self.blocks:
            if self.player.rect.colliderect(block.rect):
                self.score += 1
                block.reset()

            elif block.rect.top > HEIGHT:
                self.lives -= 1
                block.reset()

    def update(self):
        keys = pygame.key.get_pressed()
        self.player.move(keys)

        for block in self.blocks:
            block.update()

        self.check_collisions()

        if self.lives <= 0:
            self.running = False

    def draw(self):
        SCREEN.fill(WHITE)

        self.player.draw(SCREEN)

        for block in self.blocks:
            block.draw(SCREEN)

        self.draw_text(f"Score: {self.score}", 20, 20)
        self.draw_text(f"Lives: {self.lives}", 20, 60)

        pygame.display.update()

    def game_over_screen(self):
        SCREEN.fill(WHITE)
        self.draw_text("Game Over!", WIDTH // 2 - 90, HEIGHT // 2 - 50, BLUE)
        self.draw_text(f"Final Score: {self.score}", WIDTH // 2 - 100, HEIGHT // 2, PURPLE)
        self.draw_text("Press any key to exit", WIDTH // 2 - 130, HEIGHT // 2 + 50, GREEN)
        pygame.display.update()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    waiting = False

    def run(self):
        while self.running:
            CLOCK.tick(90)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.update()
            self.draw()

        self.game_over_screen()
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()