import pygame


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 480))
        pygame.display.set_caption("My lil game")
        self.clock = pygame.time.Clock()
        self.x = 120
        self.y = 120
        self.running = True

    def Input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            self.running = False
        if keys[pygame.K_RIGHT]:
            self.x += 10
        if keys[pygame.K_LEFT]:
            self.x -= 10
        if keys[pygame.K_DOWN]:
            self.y += 10
        if keys[pygame.K_UP]:
            self.y -= 10


    def update(self):
        pass


    def render(self):
        self.window.fill((0,0,0))
        pygame.draw.rect(self.window, (50, 100, 200), (self.x, self.y, 40, 40))
        pygame.display.update()

    def run(self):
        while self.running:
            self.Input()
            self.render()
            self.clock.tick(60)

game = Game()
game.run()
pygame.quit()