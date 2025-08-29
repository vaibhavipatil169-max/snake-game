import pygame
import random
import os
from datetime import datetime
from openpyxl import Workbook, load_workbook

# --- Game Class ---
class SnakeGame:
    """
    An enhanced version of the classic Snake game.

    This version includes features such as a full-screen display, dynamic level
    progression with increasing obstacles, and real-time score logging to
    Excel files for both live progress and final game summaries.
    """
    def __init__(self):
        """Initializes the game window, game state, and Excel files."""
        pygame.init()

        # --- Screen and Display Setup ---
        # Set up a full-screen display
        self.info = pygame.display.Info()
        self.screen_width = self.info.current_w
        self.screen_height = self.info.current_h
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height), pygame.FULLSCREEN)
        pygame.display.set_caption("Endless Snake")

        # --- Game Constants ---
        self.cell_size = 25
        self.fps = 10

        # --- Colors ---
        self.bg_light_green = (169, 215, 81)
        self.bg_dark_green = (173, 221, 88)
        self.food_color = (255, 0, 0)
        self.snake_head_color = (70, 111, 232)
        self.eye_color = (255, 255, 255)
        self.obstacle_color = (128, 128, 128)
        self.text_color = (255, 255, 255)
        self.level_colors = [
            (152, 251, 152),  # PaleGreen
            (135, 206, 250),  # LightSkyBlue
            (255, 182, 193),  # LightPink
            (240, 230, 140),  # Khaki
            (255, 99, 71),    # Tomato
            (218, 112, 214),  # Orchid
            (255, 165, 0)     # Orange
        ]

        # --- Fonts and Clock ---
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Impact', 28)

        # --- Excel File Setup ---
        self.live_score_file = 'live_score_record.xlsx'
        self.final_score_file = 'final_score_record.xlsx'
        self.setup_excel_files()

        self.reset_game()

    def setup_excel_files(self):
        """Creates Excel files with headers if they don't exist."""
        if not os.path.exists(self.live_score_file):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Live Scores"
            sheet.append(["Timestamp", "Score", "Level"])
            workbook.save(self.live_score_file)

        if not os.path.exists(self.final_score_file):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Final Scores"
            sheet.append(["Date", "Time", "Final Score", "Level Reached"])
            workbook.save(self.final_score_file)

    def log_live_score(self):
        """Logs the current score, level, and timestamp to the live Excel file."""
        try:
            workbook = load_workbook(self.live_score_file)
            sheet = workbook.active
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            sheet.append([timestamp, self.score, self.level])
            workbook.save(self.live_score_file)
        except Exception as e:
            print(f"Error logging live score: {e}")

    def log_final_score(self):
        """Logs the final score and other game details to the final record Excel file."""
        try:
            workbook = load_workbook(self.final_score_file)
            sheet = workbook.active
            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")
            sheet.append([date, time, self.score, self.level])
            workbook.save(self.final_score_file)
        except Exception as e:
            print(f"Error logging final score: {e}")


    def reset_game(self):
        """Resets the game state for a new round."""
        self.score = 0
        self.level = 1
        # Start snake in the center of the screen
        start_x = (self.screen_width // 2 // self.cell_size) * self.cell_size
        start_y = (self.screen_height // 2 // self.cell_size) * self.cell_size
        self.snake = [(start_x, start_y)]
        self.direction = (0, -self.cell_size) # Start moving up
        self.obstacles = []
        self.food = self.spawn_food()
        self.game_over = False
        self.final_score_logged = False
        self.speed = self.fps
        self.current_snake_color = self.level_colors[0]
        # Clear live score file for the new game
        if os.path.exists(self.live_score_file):
            os.remove(self.live_score_file)
        self.setup_excel_files()


    def spawn_item(self, existing_items):
        """Helper function to spawn an item (food/obstacle) at a valid random location."""
        while True:
            x = random.randrange(0, self.screen_width // self.cell_size) * self.cell_size
            y = random.randrange(0, self.screen_height // self.cell_size) * self.cell_size
            # Ensure spawn location is not inside the snake or other items
            if (x, y) not in self.snake and (x, y) not in existing_items:
                return (x, y)

    def spawn_food(self):
        """Spawns a new food item."""
        obstacle_positions = [obs.topleft for obs in self.obstacles]
        return self.spawn_item(obstacle_positions)

    def add_obstacle(self):
        """Adds a new obstacle to the game."""
        obstacle_positions = [obs.topleft for obs in self.obstacles]
        obstacle_pos = self.spawn_item(obstacle_positions + [self.food])
        self.obstacles.append(pygame.Rect(obstacle_pos[0], obstacle_pos[1], self.cell_size, self.cell_size))

    def change_level(self):
        """Increases the level, game speed, changes snake color, and adds an obstacle."""
        self.level += 1
        self.speed += 1 # Gradually increase speed
        color_index = (self.level - 1) % len(self.level_colors)
        self.current_snake_color = self.level_colors[color_index]
        self.add_obstacle()

    def handle_input(self):
        """Handles user input to change the snake's direction or quit."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction[1] == 0:
                    self.direction = (0, -self.cell_size)
                elif event.key == pygame.K_DOWN and self.direction[1] == 0:
                    self.direction = (0, self.cell_size)
                elif event.key == pygame.K_LEFT and self.direction[0] == 0:
                    self.direction = (-self.cell_size, 0)
                elif event.key == pygame.K_RIGHT and self.direction[0] == 0:
                    self.direction = (self.cell_size, 0)
                elif event.key == pygame.K_r and self.game_over:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

    def update_game_state(self):
        """Updates snake position, checks for collisions, and handles food eating."""
        if self.game_over:
            return

        # Move the snake
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        self.snake.insert(0, new_head)

        # Check for food collision
        if new_head == self.food:
            self.score += 1
            self.log_live_score()
            self.food = self.spawn_food()
            # Check for level up every 5 points
            if self.score > 0 and self.score % 5 == 0:
                self.change_level()
        else:
            self.snake.pop()

        # --- Collision Checks ---
        head_rect = pygame.Rect(new_head[0], new_head[1], self.cell_size, self.cell_size)

        # Boundary collision
        if (new_head[0] < 0 or new_head[0] >= self.screen_width or
            new_head[1] < 0 or new_head[1] >= self.screen_height):
            self.game_over = True

        # Self-collision
        if len(self.snake) > 1 and new_head in self.snake[1:]:
            self.game_over = True
            
        # Obstacle collision
        for obstacle in self.obstacles:
            if head_rect.colliderect(obstacle):
                self.game_over = True

        # Log final score once when game ends
        if self.game_over and not self.final_score_logged:
            self.log_final_score()
            self.final_score_logged = True

    def draw_elements(self):
        """Draws all game elements on the screen."""
        # Draw checkered background
        for x in range(0, self.screen_width, self.cell_size):
            for y in range(0, self.screen_height, self.cell_size):
                color = self.bg_light_green if (x // self.cell_size + y // self.cell_size) % 2 == 0 else self.bg_dark_green
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size, self.cell_size))

        # Draw snake body
        for segment in self.snake[1:]:
            pygame.draw.rect(self.screen, self.current_snake_color, (segment[0], segment[1], self.cell_size, self.cell_size))
            pygame.draw.rect(self.screen, (0,0,0), (segment[0], segment[1], self.cell_size, self.cell_size), 1) # Outline

        # Draw snake head
        head = self.snake[0]
        pygame.draw.rect(self.screen, self.snake_head_color, (head[0], head[1], self.cell_size, self.cell_size))

        # Draw eyes
        eye_size = 3
        cx, cy = head[0] + self.cell_size / 2, head[1] + self.cell_size / 2
        if self.direction[0] > 0: # Right
            eye_1 = (cx + self.cell_size/4, cy - self.cell_size/4)
            eye_2 = (cx + self.cell_size/4, cy + self.cell_size/4)
        elif self.direction[0] < 0: # Left
            eye_1 = (cx - self.cell_size/4, cy - self.cell_size/4)
            eye_2 = (cx - self.cell_size/4, cy + self.cell_size/4)
        elif self.direction[1] > 0: # Down
            eye_1 = (cx - self.cell_size/4, cy + self.cell_size/4)
            eye_2 = (cx + self.cell_size/4, cy + self.cell_size/4)
        else: # Up
            eye_1 = (cx - self.cell_size/4, cy - self.cell_size/4)
            eye_2 = (cx + self.cell_size/4, cy - self.cell_size/4)
        pygame.draw.circle(self.screen, self.eye_color, eye_1, eye_size)
        pygame.draw.circle(self.screen, self.eye_color, eye_2, eye_size)


        # Draw food as a stylized apple
        pygame.draw.circle(self.screen, self.food_color, (self.food[0] + self.cell_size // 2, self.food[1] + self.cell_size // 2), self.cell_size // 2 - 2)
        pygame.draw.rect(self.screen, (139, 69, 19), (self.food[0] + self.cell_size // 2 - 2, self.food[1], 4, self.cell_size // 4))
        
        # Draw obstacles
        for obstacle in self.obstacles:
            pygame.draw.rect(self.screen, self.obstacle_color, obstacle)
            pygame.draw.rect(self.screen, (0,0,0), obstacle, 2) # Outline

        # Draw score and level
        score_text = self.font.render(f"Score: {self.score}", True, self.text_color)
        level_text = self.font.render(f"Level: {self.level}", True, self.text_color)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(level_text, (10, 40))

        # Game over screen
        if self.game_over:
            font_go = pygame.font.SysFont('Impact', 80)
            font_restart = pygame.font.SysFont('Arial', 35)
            game_over_text = font_go.render("Game Over!", True, self.text_color)
            restart_text = font_restart.render("Press 'R' to Restart or ESC to Quit", True, self.text_color)
            
            text_rect = game_over_text.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 60))
            restart_rect = restart_text.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 30))

            # Add a semi-transparent overlay
            overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            self.screen.blit(overlay, (0, 0))

            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)

    def run(self):
        """Main game loop."""
        running = True
        while running:
            self.handle_input()
            self.update_game_state()
            self.draw_elements()
            pygame.display.flip()
            self.clock.tick(self.speed)

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
