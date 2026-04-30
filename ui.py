import tkinter as tk
from tkinter import messagebox
from game_logic import SnakeGame


class MainPage:
    def __init__(self, root, on_start_game):
        self.root = root
        self.on_start_game = on_start_game
        self.selected_difficulty = tk.StringVar(value=SnakeGame.EASY)
        self.has_obstacles = tk.BooleanVar(value=False)
        
        self._setup_widgets()

    def _setup_widgets(self):
        self.root.title("贪吃蛇游戏 - 主菜单")
        self.root.geometry("450x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        title_label = tk.Label(
            self.root,
            text="🐍 贪吃蛇游戏",
            font=("Arial", 28, "bold"),
            bg="#2c3e50",
            fg="#2ecc71"
        )
        title_label.pack(pady=30)

        difficulty_label = tk.Label(
            self.root,
            text="选择难度：",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        difficulty_label.pack(pady=10)

        difficulty_frame = tk.Frame(self.root, bg="#2c3e50")
        difficulty_frame.pack(pady=10)

        self._create_difficulty_button(
            difficulty_frame, "简单 (Easy)", SnakeGame.EASY, "#27ae60", 0
        )
        self._create_difficulty_button(
            difficulty_frame, "中等 (Medium)", SnakeGame.MEDIUM, "#f39c12", 1
        )
        self._create_difficulty_button(
            difficulty_frame, "困难 (Hard)", SnakeGame.HARD, "#e74c3c", 2
        )

        self.obstacles_frame = tk.Frame(self.root, bg="#2c3e50")
        self.obstacles_frame.pack(pady=20)

        self.obstacles_label = tk.Label(
            self.obstacles_frame,
            text="是否添加障碍物？",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.obstacles_label.pack(pady=5)

        obstacles_radio_frame = tk.Frame(self.obstacles_frame, bg="#2c3e50")
        obstacles_radio_frame.pack(pady=10)

        self.obstacles_no = tk.Radiobutton(
            obstacles_radio_frame,
            text="否",
            variable=self.has_obstacles,
            value=False,
            font=("Arial", 14),
            bg="#2c3e50",
            fg="white",
            selectcolor="#34495e",
            activebackground="#2c3e50",
            activeforeground="white"
        )
        self.obstacles_no.pack(side=tk.LEFT, padx=30)

        self.obstacles_yes = tk.Radiobutton(
            obstacles_radio_frame,
            text="是",
            variable=self.has_obstacles,
            value=True,
            font=("Arial", 14),
            bg="#2c3e50",
            fg="white",
            selectcolor="#34495e",
            activebackground="#2c3e50",
            activeforeground="white"
        )
        self.obstacles_yes.pack(side=tk.LEFT, padx=30)

        self.desc_frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=15)
        self.desc_frame.pack(pady=15)

        self._update_obstacles_visibility()

        desc_text = (
            "简单：速度较慢，无障碍物\n"
            "中等：速度中等，可选障碍物\n"
            "困难：速度最快，自动添加障碍物"
        )
        desc_label = tk.Label(
            self.desc_frame,
            text=desc_text,
            font=("Arial", 11),
            bg="#34495e",
            fg="#bdc3c7",
            justify=tk.LEFT
        )
        desc_label.pack()

        start_button = tk.Button(
            self.root,
            text="开始游戏",
            font=("Arial", 18, "bold"),
            bg="#3498db",
            fg="white",
            width=15,
            height=1,
            command=self._start_game,
            cursor="hand2"
        )
        start_button.pack(pady=20)

        control_label = tk.Label(
            self.root,
            text="操作：方向键 或 WASD 控制方向",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#95a5a6"
        )
        control_label.pack(side=tk.BOTTOM, pady=10)

    def _create_difficulty_button(self, parent, text, value, color, column):
        btn = tk.Radiobutton(
            parent,
            text=text,
            variable=self.selected_difficulty,
            value=value,
            font=("Arial", 13, "bold"),
            bg=color,
            fg="white",
            selectcolor=color,
            activebackground=color,
            activeforeground="white",
            indicatoron=0,
            width=12,
            height=2,
            cursor="hand2",
            command=self._update_obstacles_visibility
        )
        btn.pack(side=tk.LEFT, padx=5)

    def _update_obstacles_visibility(self):
        difficulty = self.selected_difficulty.get()
        
        if difficulty == SnakeGame.HARD:
            if self.obstacles_frame.winfo_ismapped():
                self.obstacles_frame.pack_forget()
        else:
            if not self.obstacles_frame.winfo_ismapped():
                self.obstacles_frame.pack(pady=20, before=self.desc_frame)
            
            if difficulty == SnakeGame.EASY:
                self.obstacles_yes.config(state=tk.NORMAL)
                self.has_obstacles.set(False)
                self.obstacles_yes.config(state=tk.DISABLED)
                self.obstacles_label.config(text="简单模式无需障碍物")
            else:
                self.obstacles_yes.config(state=tk.NORMAL)
                self.obstacles_no.config(state=tk.NORMAL)
                self.obstacles_label.config(text="是否添加障碍物？")

    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        has_obstacles = self.has_obstacles.get()
        
        if difficulty == SnakeGame.HARD:
            has_obstacles = True
        
        self.on_start_game(difficulty, has_obstacles)

    def destroy(self):
        for widget in self.root.winfo_children():
            widget.destroy()


class GameUI:
    CELL_SIZE = 25
    GRID_WIDTH = 25
    GRID_HEIGHT = 20

    def __init__(self):
        self.root = tk.Tk()
        self.root.resizable(False, False)
        
        self.game = None
        self.is_paused = False
        self.game_loop_id = None
        self.main_page = None
        self.difficulty = SnakeGame.EASY
        self.has_obstacles = False
        self.best_score = 0
        
        self._show_main_page()

    def _show_main_page(self):
        self._stop_game_loop()
        if self.main_page:
            self.main_page.destroy()
        self.main_page = MainPage(self.root, self._start_game_with_settings)

    def _start_game_with_settings(self, difficulty, has_obstacles):
        self.difficulty = difficulty
        self.has_obstacles = has_obstacles
        
        self.game = SnakeGame(
            grid_width=self.GRID_WIDTH,
            grid_height=self.GRID_HEIGHT,
            difficulty=difficulty,
            has_obstacles=has_obstacles
        )
        
        self.main_page.destroy()
        self.main_page = None
        
        self._setup_game_widgets()
        self._bind_keys()
        self._start_new_game()

    def _setup_game_widgets(self):
        canvas_width = self.GRID_WIDTH * self.CELL_SIZE
        canvas_height = self.GRID_HEIGHT * self.CELL_SIZE

        self.root.title(f"贪吃蛇游戏 - {self._get_difficulty_name()}")
        self.root.geometry("")

        top_frame = tk.Frame(self.root, bg="#2c3e50")
        top_frame.pack(fill=tk.X)

        self.score_label = tk.Label(
            top_frame,
            text="分数: 0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.score_label.pack(side=tk.LEFT, padx=15, pady=10)

        self.best_score_label = tk.Label(
            top_frame,
            text=f"最高: {self.best_score}",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="#f39c12"
        )
        self.best_score_label.pack(side=tk.LEFT, padx=10, pady=10)

        self.control_button = tk.Button(
            top_frame,
            text="暂停",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            width=8,
            command=self._toggle_pause
        )
        self.control_button.pack(side=tk.RIGHT, padx=15, pady=10)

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

        self.main_menu_button = tk.Button(
            bottom_frame,
            text="主菜单",
            font=("Arial", 12, "bold"),
            bg="#9b59b6",
            fg="white",
            width=10,
            command=self._show_main_page
        )
        self.main_menu_button.pack(side=tk.LEFT, padx=15, pady=10)

        self.new_game_button = tk.Button(
            bottom_frame,
            text="重新开始",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            width=10,
            command=self._start_new_game
        )
        self.new_game_button.pack(side=tk.LEFT, padx=10, pady=10)

        self.quit_button = tk.Button(
            bottom_frame,
            text="退出游戏",
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            width=10,
            command=self._quit_game
        )
        self.quit_button.pack(side=tk.RIGHT, padx=15, pady=10)

    def _get_difficulty_name(self):
        if self.difficulty == SnakeGame.EASY:
            return "简单模式"
        elif self.difficulty == SnakeGame.MEDIUM:
            return "中等模式"
        else:
            return "困难模式"

    def _bind_keys(self):
        self.root.bind("<Up>", lambda event: self.game.change_direction(SnakeGame.UP) if self.game else None)
        self.root.bind("<Down>", lambda event: self.game.change_direction(SnakeGame.DOWN) if self.game else None)
        self.root.bind("<Left>", lambda event: self.game.change_direction(SnakeGame.LEFT) if self.game else None)
        self.root.bind("<Right>", lambda event: self.game.change_direction(SnakeGame.RIGHT) if self.game else None)
        
        self.root.bind("<w>", lambda event: self.game.change_direction(SnakeGame.UP) if self.game else None)
        self.root.bind("<s>", lambda event: self.game.change_direction(SnakeGame.DOWN) if self.game else None)
        self.root.bind("<a>", lambda event: self.game.change_direction(SnakeGame.LEFT) if self.game else None)
        self.root.bind("<d>", lambda event: self.game.change_direction(SnakeGame.RIGHT) if self.game else None)
        
        self.root.bind("<W>", lambda event: self.game.change_direction(SnakeGame.UP) if self.game else None)
        self.root.bind("<S>", lambda event: self.game.change_direction(SnakeGame.DOWN) if self.game else None)
        self.root.bind("<A>", lambda event: self.game.change_direction(SnakeGame.LEFT) if self.game else None)
        self.root.bind("<D>", lambda event: self.game.change_direction(SnakeGame.RIGHT) if self.game else None)

    def _start_new_game(self):
        if not self.game:
            return
            
        self._stop_game_loop()

        self.game.start_new_game()
        self.is_paused = False
        self.control_button.config(text="暂停", bg="#3498db")
        self.score_label.config(text=f"分数: {self.game.score}")
        self._draw()
        self._game_loop()

    def _toggle_pause(self):
        if not self.game or self.game.is_game_over:
            return

        self.is_paused = not self.is_paused
        if self.is_paused:
            self.control_button.config(text="继续", bg="#f39c12")
        else:
            self.control_button.config(text="暂停", bg="#3498db")
            self._game_loop()

    def _stop_game_loop(self):
        if self.game_loop_id:
            self.root.after_cancel(self.game_loop_id)
            self.game_loop_id = None

    def _game_loop(self):
        if not self.game or self.is_paused or self.game.is_game_over:
            return

        result = self.game.move()
        self.score_label.config(text=f"分数: {self.game.score}")
        
        if self.game.score > self.best_score:
            self.best_score = self.game.score
            self.best_score_label.config(text=f"最高: {self.best_score}")
        
        self._draw()

        if result["status"] == "game_over":
            self._show_game_over()
            return

        delay = self.game.get_game_status().get("move_delay", 150)
        self.game_loop_id = self.root.after(delay, self._game_loop)

    def _draw(self):
        if not self.game:
            return
            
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
        
        for (obs_x, obs_y) in status.get("obstacles", []):
            self._draw_cell(obs_x, obs_y, "#7f8c8d", "#6c7a7d")
        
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
            f"最终得分: {self.game.score}\n"
            f"难度: {self._get_difficulty_name()}\n\n"
            f"是否重新开始？"
        )
        if play_again:
            self._start_new_game()

    def _quit_game(self):
        self._stop_game_loop()
        if messagebox.askyesno("退出", "确定要退出游戏吗？"):
            self.root.destroy()

    def run(self):
        self.root.mainloop()
