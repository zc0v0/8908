import random


class SnakeGame:
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"

    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

    def __init__(self, grid_width=20, grid_height=20, difficulty=EASY, has_obstacles=False):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.difficulty = difficulty
        self.has_obstacles = has_obstacles
        self.snake = []
        self.direction = self.RIGHT
        self.next_direction = self.RIGHT
        self.food = None
        self.obstacles = []
        self.score = 0
        self.is_game_over = False

        self._set_difficulty_params()

    def _set_difficulty_params(self):
        if self.difficulty == self.EASY:
            self.obstacle_count = 0
            self.move_delay = 200
        elif self.difficulty == self.MEDIUM:
            self.obstacle_count = 8 if self.has_obstacles else 0
            self.move_delay = 150
        elif self.difficulty == self.HARD:
            self.obstacle_count = 15
            self.has_obstacles = True
            self.move_delay = 100

    def start_new_game(self):
        start_x = self.grid_width // 4
        start_y = self.grid_height // 2
        self.snake = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]
        self.direction = self.RIGHT
        self.next_direction = self.RIGHT
        self.score = 0
        self.is_game_over = False
        
        self._generate_obstacles()
        self._generate_food()

    def _generate_obstacles(self):
        self.obstacles = []
        if not self.has_obstacles or self.obstacle_count <= 0:
            return

        safe_zone = []
        start_x = self.grid_width // 4
        start_y = self.grid_height // 2
        for i in range(5):
            safe_zone.append((start_x + i, start_y))
            safe_zone.append((start_x + i, start_y - 1))
            safe_zone.append((start_x + i, start_y + 1))

        for _ in range(self.obstacle_count):
            attempts = 0
            while attempts < 100:
                obs_x = random.randint(0, self.grid_width - 1)
                obs_y = random.randint(0, self.grid_height - 1)
                pos = (obs_x, obs_y)
                
                if (pos not in self.snake and 
                    pos not in self.obstacles and 
                    pos not in safe_zone):
                    self.obstacles.append(pos)
                    break
                attempts += 1

    def _generate_food(self):
        while True:
            food_x = random.randint(0, self.grid_width - 1)
            food_y = random.randint(0, self.grid_height - 1)
            pos = (food_x, food_y)
            if pos not in self.snake and pos not in self.obstacles:
                self.food = pos
                break

    def change_direction(self, new_direction):
        if self.is_game_over:
            return

        opposite = {
            self.UP: self.DOWN,
            self.DOWN: self.UP,
            self.LEFT: self.RIGHT,
            self.RIGHT: self.LEFT
        }

        if new_direction != opposite.get(self.direction):
            self.next_direction = new_direction

    def move(self):
        if self.is_game_over:
            return {"status": "game_over", "message": "游戏已结束"}

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        if self.direction == self.UP:
            new_head = (head_x, head_y - 1)
        elif self.direction == self.DOWN:
            new_head = (head_x, head_y + 1)
        elif self.direction == self.LEFT:
            new_head = (head_x - 1, head_y)
        else:
            new_head = (head_x + 1, head_y)

        if self._check_collision(new_head):
            self.is_game_over = True
            return {"status": "game_over", "message": "游戏结束！"}

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self._generate_food()
            return {"status": "ate_food", "message": f"得分: {self.score}"}
        else:
            self.snake.pop()
            return {"status": "moved", "message": "继续移动"}

    def _check_collision(self, head):
        x, y = head
        if x < 0 or x >= self.grid_width or y < 0 or y >= self.grid_height:
            return True
        if head in self.snake:
            return True
        if head in self.obstacles:
            return True
        return False

    def get_game_status(self):
        return {
            "snake": self.snake,
            "food": self.food,
            "obstacles": self.obstacles,
            "score": self.score,
            "direction": self.direction,
            "is_game_over": self.is_game_over,
            "grid_width": self.grid_width,
            "grid_height": self.grid_height,
            "difficulty": self.difficulty,
            "has_obstacles": self.has_obstacles,
            "move_delay": self.move_delay
        }
