import tkinter as tk
from tkinter import messagebox
from game_logic import SnakeGame


class GameUI:
    CELL_SIZE = 25
    GRID_WIDTH = 25
    GRID_HEIGHT = 20
    DELAY = 150

    def __init__(self):
        self.game = SnakeGame(grid_width=self.GRID_WIDTH, grid_height=self.GRID_HEIGHT)
        self.root = tk.Tk()
        self.root.title("贪吃蛇游戏")
        self.root.resizable(False, False)

        canvas_width = self.GRID_WIDTH * self.CELL_SIZE
        canvas_height = self.GRID_HEIGHT * self.CELL_SIZE

        self._setup_widgets(canvas_width, canvas_height)
        self._bind_keys()
        self._start_new_game()

    def _setup_widgets(self, canvas_width, canvas_height):
        top_frame = tk.Frame(self.root, bg="#2c3e50")
        top_frame.pack(fill=tk.X)

        self.score_label = tk.Label(
            top_frame,
            text="分数: 0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.score_label.pack(side=tk.LEFT, padx=20, pady=10)

        self.control_button = tk.Button(
            top_frame,
            text="暂停",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            width=8,
            command=self._toggle_pause
        )
        self.control_button.pack(side=tk.RIGHT, padx=20, pady=10)

        self.canvas = tk.Canvas(
            self.root,
            width=canvas_width,
            height=canvas_height,
            bg="#ecf0f1",
            highlightthickness=2,
            highlightbackground="#34495e"
        )
        self.canvas.pack()

        bottom_frame = tk.Frame(self.root, bg="#2c3e50")
        bottom_frame.pack(fill=tk.X)

        self.new_game_button = tk.Button(
            bottom_frame,
            text="重新开始",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            width=10,
            command=self._start_new_game
        )
        self.new_game_button.pack(side=tk.LEFT, padx=20, pady=10)

        self.quit_button = tk.Button(
            bottom_frame,
            text="退出游戏",
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            width=10,
            command=self._quit_game
        )
        self.quit_button.pack(side=tk.RIGHT, padx=20, pady=10)

        self.is_paused = False
        self.game_loop_id = None

    def _bind_keys(self):
        self.root.bind("<Up>", lambda event: self.game.change_direction(SnakeGame.UP))
        self.root.bind("<Down>", lambda event: self.game.change_direction(SnakeGame.DOWN))
        self.root.bind("<Left>", lambda event: self.game.change_direction(SnakeGame.LEFT))
        self.root.bind("<Right>", lambda event: self.game.change_direction(SnakeGame.RIGHT))
        
        self.root.bind("<w>", lambda event: self.game.change_direction(SnakeGame.UP))
        self.root.bind("<s>", lambda event: self.game.change_direction(SnakeGame.DOWN))
        self.root.bind("<a>", lambda event: self.game.change_direction(SnakeGame.LEFT))
        self.root.bind("<d>", lambda event: self.game.change_direction(SnakeGame.RIGHT))
        
        self.root.bind("<W>", lambda event: self.game.change_direction(SnakeGame.UP))
        self.root.bind("<S>", lambda event: self.game.change_direction(SnakeGame.DOWN))
        self.root.bind("<A>", lambda event: self.game.change_direction(SnakeGame.LEFT))
        self.root.bind("<D>", lambda event: self.game.change_direction(SnakeGame.RIGHT))

    def _start_new_game(self):
        if self.game_loop_id:
            self.root.after_cancel(self.game_loop_id)
            self.game_loop_id = None

        self.game.start_new_game()
        self.is_paused = False
        self.control_button.config(text="暂停", bg="#3498db")
        self.score_label.config(text=f"分数: {self.game.score}")
        self._draw()
        self._game_loop()

    def _toggle_pause(self):
        if self.game.is_game_over:
            return

        self.is_paused = not self.is_paused
        if self.is_paused:
            self.control_button.config(text="继续", bg="#f39c12")
        else:
            self.control_button.config(text="暂停", bg="#3498db")
            self._game_loop()

    def _game_loop(self):
        if self.is_paused or self.game.is_game_over:
            return

        result = self.game.move()
        self.score_label.config(text=f"分数: {self.game.score}")
        self._draw()

        if result["status"] == "game_over":
            self._show_game_over()
            return

        self.game_loop_id = self.root.after(self.DELAY, self._game_loop)

    def _draw(self):
        self.canvas.delete("all")
        
        for i in range(self.GRID_WIDTH):
            x = i * self.CELL_SIZE
            self.canvas.create_line(x, 0, x, self.GRID_HEIGHT * self.CELL_SIZE, 
                                     fill="#bdc3c7", width=1)
        for i in range(self.GRID_HEIGHT):
            y = i * self.CELL_SIZE
            self.canvas.create_line(0, y, self.GRID_WIDTH * self.CELL_SIZE, y, 
                                     fill="#bdc3c7", width=1)

        status = self.game.get_game_status()
        
        food_x, food_y = status["food"]
        self._draw_cell(food_x, food_y, "#e74c3c", "#c0392b")

        snake = status["snake"]
        for i, (x, y) in enumerate(snake):
            if i == 0:
                self._draw_cell(x, y, "#27ae60", "#1e8449")
            else:
                self._draw_cell(x, y, "#2ecc71", "#27ae60")

    def _draw_cell(self, x, y, fill, outline):
        x1 = x * self.CELL_SIZE + 1
        y1 = y * self.CELL_SIZE + 1
        x2 = (x + 1) * self.CELL_SIZE - 1
        y2 = (y + 1) * self.CELL_SIZE - 1
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline=outline, width=2)

    def _show_game_over(self):
        play_again = messagebox.askyesno(
            "游戏结束",
            f"最终得分: {self.game.score}\n\n是否重新开始？"
        )
        if play_again:
            self._start_new_game()

    def _quit_game(self):
        if self.game_loop_id:
            self.root.after_cancel(self.game_loop_id)
        if messagebox.askyesno("退出", "确定要退出游戏吗？"):
            self.root.destroy()

    def run(self):
        self.root.mainloop()
