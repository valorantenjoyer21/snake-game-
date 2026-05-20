import pygame
import random
import sys

# Configuración
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
FPS = 10 # Se ajustará según habilidades

# Colores
BLACK = (10, 10, 15)
WHITE = (240, 240, 240)
GREEN = (50, 200, 50)
RED = (230, 50, 50)
PURPLE = (180, 50, 230)
CYAN = (50, 230, 230)
GOLD = (255, 215, 0)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Culebrita con Habilidades")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 30, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 18)
        self.reset_game()

    def reset_game(self):
        self.snake = [(300, 300), (280, 300), (260, 300)]
        self.direction = (CELL_SIZE, 0)
        self.score = 0
        self.items = [] # (pos, tipo)
        self.abilities = {"speed": 0, "ghost": 0} # segundos restantes
        self.game_over = False
        self.state = "START" # START, PLAYING, OVER
        self.spawn_item()

    def spawn_item(self):
        # 1: Normal (Rojo), 2: Veloz (Púrpura), 3: Fantasma (Cian)
        tipo = random.choices([1, 2, 3], weights=[70, 15, 15])[0]
        x = random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        y = random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        self.items = [((x, y), tipo)]

    def draw_start_screen(self):
        self.screen.fill(BLACK)
        title = self.font.render("CULEBRITA PRO", True, GREEN)
        start_txt = self.font.render("Presiona ENTER para Empezar", True, WHITE)
        
        # Leyenda de habilidades
        h1 = self.small_font.render("- Manzana Roja: Crecer +10 pts", True, RED)
        h2 = self.small_font.render("- Uva Púrpura: Super Velocidad", True, PURPLE)
        h3 = self.small_font.render("- Moria Cian: Modo Fantasma (Paredes)", True, CYAN)
        
        self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))
        self.screen.blit(start_txt, (WIDTH//2 - start_txt.get_width()//2, 250))
        self.screen.blit(h1, (100, 350))
        self.screen.blit(h2, (100, 380))
        self.screen.blit(h3, (100, 410))
        pygame.display.flip()

    def update(self):
        if self.state != "PLAYING": return

        # Actualizar habilidades
        for key in self.abilities:
            if self.abilities[key] > 0:
                self.abilities[key] -= 1/FPS

        # Mover cabeza
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])

        # Habilidad Fantasma (Atravesar paredes)
        if self.abilities["ghost"] > 0:
            new_head = (new_head[0] % WIDTH, new_head[1] % HEIGHT)
        else:
            if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
                self.state = "OVER"
                return

        # Colisión con sí misma
        if new_head in self.snake and self.abilities["ghost"] <= 0:
            self.state = "OVER"
            return

        self.snake.insert(0, new_head)

        # Comer item
        item_pos, item_tipo = self.items[0]
        if new_head == item_pos:
            self.score += 10
            if item_tipo == 2: # Velocidad
                self.abilities["speed"] = 5
            elif item_tipo == 3: # Fantasma
                self.abilities["ghost"] = 5
            self.spawn_item()
        else:
            self.snake.pop()

    def draw(self):
        self.screen.fill(BLACK)
        
        # Dibujar serpiente
        color = CYAN if self.abilities["ghost"] > 0 else GREEN
        for i, pos in enumerate(self.snake):
            pygame.draw.rect(self.screen, color, (pos[0], pos[1], CELL_SIZE-2, CELL_SIZE-2), border_radius=4)

        # Dibujar items
        for pos, tipo in self.items:
            item_color = RED if tipo == 1 else (PURPLE if tipo == 2 else CYAN)
            pygame.draw.circle(self.screen, item_color, (pos[0] + CELL_SIZE//2, pos[1] + CELL_SIZE//2), CELL_SIZE//2 - 2)

        # UI
        score_txt = self.small_font.render(f"Puntaje: {self.score}", True, WHITE)
        self.screen.blit(score_txt, (10, 10))
        
        if self.abilities["speed"] > 0:
            pygame.draw.rect(self.screen, PURPLE, (10, 40, int(self.abilities["speed"]*20), 5))
        if self.abilities["ghost"] > 0:
            pygame.draw.rect(self.screen, CYAN, (10, 50, int(self.abilities["ghost"]*20), 5))

        if self.state == "OVER":
            over_txt = self.font.render("GAME OVER", True, RED)
            reset_txt = self.small_font.render("Presiona ENTER para reiniciar", True, WHITE)
            self.screen.blit(over_txt, (WIDTH//2 - over_txt.get_width()//2, HEIGHT//2 - 20))
            self.screen.blit(reset_txt, (WIDTH//2 - reset_txt.get_width()//2, HEIGHT//2 + 30))

        pygame.display.flip()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.KEYDOWN:
                    if self.state == "START" or self.state == "OVER":
                        if event.key == pygame.K_RETURN:
                            self.reset_game()
                            self.state = "PLAYING"
                    
                    if self.state == "PLAYING":
                        if event.key == pygame.K_UP and self.direction != (0, CELL_SIZE):
                            self.direction = (0, -CELL_SIZE)
                        elif event.key == pygame.K_DOWN and self.direction != (0, -CELL_SIZE):
                            self.direction = (0, CELL_SIZE)
                        elif event.key == pygame.K_LEFT and self.direction != (CELL_SIZE, 0):
                            self.direction = (-CELL_SIZE, 0)
                        elif event.key == pygame.K_RIGHT and self.direction != (-CELL_SIZE, 0):
                            self.direction = (CELL_SIZE, 0)

            if self.state == "START":
                self.draw_start_screen()
            else:
                self.update()
                self.draw()
            
            curr_fps = FPS * 2 if self.abilities["speed"] > 0 else FPS
            self.clock.tick(curr_fps)

if __name__ == "__main__":
    SnakeGame().run()
