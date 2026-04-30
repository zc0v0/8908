import random


class SnakeGame:
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"

    def __init__(self, grid_width=20, grid_height=20):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.snake = []
        self.direction = self.RIGHT
        self.next_direction = self.RIGHT
        self.food = None
        self.score = 0
        self.is_game_over = False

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
        self._generate_food()

    def _generate_food(self):
        while True:
            food_x = random.randint(0, self.grid_width - 1)
            food_y = random.randint(0, self.grid_height - 1)
            if (food_x, food_y) not in self.snake:
                self.food = (food_x, food_y)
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
        return False

    def get_game_status(self):
        return {
            "snake": self.snake,
            "food": self.food,
            "score": self.score,
            "direction": self.direction,
            "is_game_over": self.is_game_over,
            "grid_width": self.grid_width,
            "grid_height": self.grid_height
        }
