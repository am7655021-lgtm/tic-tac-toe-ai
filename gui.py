import tkinter as tk
from tkinter import messagebox, ttk
from game_logic import (
    PLAYER_O,
    PLAYER_X,
    check_winner,
    create_board,
    is_terminal,
    is_valid_move,
    make_move,
)
from ai_algorithms import (
    choose_alphabeta_move,
    choose_minimax_move,
    random_move,
)
from simulation import (
    compare_algorithms_on_empty_board,
    run_ai_vs_ai_simulation,
)


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe AI - Minimax vs Alpha-Beta")
        self.root.geometry("820x620")
        self.root.minsize(760, 580)
        self.root.configure(bg="#1e1e2e")

        self.board = create_board()
        self.game_over = False
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.difficulty_var = tk.StringVar(value="Hard (Alpha-Beta Full)")
        self.algo_x_var = tk.StringVar(value="alphabeta")
        self.algo_o_var = tk.StringVar(value="random")

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(
            self.root,
            text="Tic-Tac-Toe AI Project",
            font=("Segoe UI", 18, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title.pack(pady=(12, 8))

        main_frame = tk.Frame(self.root, bg="#1e1e2e")
        main_frame.pack(fill="both", expand=True, padx=16, pady=8)

        # Left side: 3x3 Board & New Game button
        left_frame = tk.Frame(main_frame, bg="#1e1e2e")
        left_frame.pack(side="left", padx=(0, 16), fill="y")

        board_frame = tk.Frame(left_frame, bg="#313244", padx=6, pady=6)
        board_frame.pack()

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame,
                    text="",
                    font=("Segoe UI", 28, "bold"),
                    width=4,
                    height=2,
                    bg="#45475a",
                    fg="#ffffff",
                    activebackground="#585b70",
                    relief="flat",
                    command=lambda row=r, col=c: self.on_cell_click(row, col),
                )
                btn.grid(row=r, column=c, padx=4, pady=4)
                self.buttons[r][c] = btn

        self.status_label = tk.Label(
            left_frame,
            text="Your Turn (X)",
            font=("Segoe UI", 12, "bold"),
            bg="#1e1e2e",
            fg="#a6e3a1",
        )
        self.status_label.pack(pady=(10, 8))

        tk.Button(
            left_frame,
            text="New Game / Restart",
            font=("Segoe UI", 11, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            relief="flat",
            padx=18,
            pady=8,
            command=self.reset_game,
        ).pack()

        # Right side: Controls & Metrics
        right_frame = tk.Frame(main_frame, bg="#313244", padx=14, pady=12)
        right_frame.pack(side="right", fill="both", expand=True)

        tk.Label(
            right_frame,
            text="Human vs AI Difficulty",
            font=("Segoe UI", 11, "bold"),
            bg="#313244",
            fg="#cdd6f4",
        ).pack(anchor="w")

        diff_menu = ttk.Combobox(
            right_frame,
            textvariable=self.difficulty_var,
            state="readonly",
            values=[
                "Easy (Random)",
                "Medium (Minimax Depth 2)",
                "Hard (Minimax Full)",
                "Hard (Alpha-Beta Full)",
            ],
            width=30,
        )
        diff_menu.pack(anchor="w", pady=(4, 10))

        self.move_stats_label = tk.Label(
            right_frame,
            text="Last AI Move Stats:\nNodes: - | Time: -",
            font=("Segoe UI", 10),
            justify="left",
            bg="#1e1e2e",
            fg="#f9e2af",
            padx=10,
            pady=8,
            width=38,
        )
        self.move_stats_label.pack(anchor="w", pady=(0, 12))

        tk.Button(
            right_frame,
            text="Compare Minimax vs Alpha-Beta (First Move)",
            font=("Segoe UI", 10, "bold"),
            bg="#cba6f7",
            fg="#11111b",
            relief="flat",
            padx=10,
            pady=6,
            command=self.run_first_move_comparison,
        ).pack(fill="x", pady=(0, 12))

        tk.Label(
            right_frame,
            text="AI vs AI Simulation (100 Games)",
            font=("Segoe UI", 11, "bold"),
            bg="#313244",
            fg="#cdd6f4",
        ).pack(anchor="w")

        sim_select_frame = tk.Frame(right_frame, bg="#313244")
        sim_select_frame.pack(anchor="w", pady=4)

        tk.Label(sim_select_frame, text="X:", bg="#313244", fg="#cdd6f4").pack(side="left")
        ttk.Combobox(
            sim_select_frame,
            textvariable=self.algo_x_var,
            state="readonly",
            values=["alphabeta", "minimax", "random"],
            width=10,
        ).pack(side="left", padx=(4, 12))

        tk.Label(sim_select_frame, text="O:", bg="#313244", fg="#cdd6f4").pack(side="left")
        ttk.Combobox(
            sim_select_frame,
            textvariable=self.algo_o_var,
            state="readonly",
            values=["random", "alphabeta", "minimax"],
            width=10,
        ).pack(side="left", padx=4)

        tk.Button(
            right_frame,
            text="Run 100-Game Simulation",
            font=("Segoe UI", 10, "bold"),
            bg="#a6e3a1",
            fg="#11111b",
            relief="flat",
            padx=10,
            pady=6,
            command=self.run_100_simulation,
        ).pack(fill="x", pady=(6, 10))

        self.output_box = tk.Text(
            right_frame,
            height=8,
            font=("Consolas", 9),
            bg="#1e1e2e",
            fg="#cdd6f4",
            relief="flat",
            padx=8,
            pady=8,
        )
        self.output_box.pack(fill="both", expand=True)

    def reset_game(self):
        self.board = create_board()
        self.game_over = False
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", state="normal", fg="#ffffff")
        self.status_label.config(text="Your Turn (X)", fg="#a6e3a1")
        self.move_stats_label.config(text="Last AI Move Stats:\nNodes: - | Time: -")

    def on_cell_click(self, row, col):
        if self.game_over or not is_valid_move(self.board, row, col):
            return

        make_move(self.board, row, col, PLAYER_X)
        self.buttons[row][col].config(text=PLAYER_X, fg="#89b4fa")

        if self._check_end_state():
            return

        self.status_label.config(text="AI Thinking (O)...", fg="#f9e2af")
        self.root.update_idletasks()
        self._ai_turn()

    def _ai_turn(self):
        diff = self.difficulty_var.get()

        if "Easy" in diff:
            move = random_move(self.board)
            stats = {"expanded_nodes": 0, "running_time": 0.0}
        elif "Medium" in diff:
            move, stats = choose_minimax_move(
                self.board, PLAYER_O, PLAYER_X, max_depth=2
            )
        elif "Minimax Full" in diff:
            move, stats = choose_minimax_move(
                self.board, PLAYER_O, PLAYER_X, max_depth=None
            )
        else:
            move, stats = choose_alphabeta_move(
                self.board, PLAYER_O, PLAYER_X, max_depth=None
            )

        if move is not None:
            make_move(self.board, move[0], move[1], PLAYER_O)
            self.buttons[move[0]][move[1]].config(text=PLAYER_O, fg="#f38ba8")

        self.move_stats_label.config(
            text=(
                f"Last AI Move Stats ({diff.split('(')[0].strip()}):\n"
                f"Nodes: {stats['expanded_nodes']} | Time: {stats['running_time']:.6f}s"
            )
        )

        if not self._check_end_state():
            self.status_label.config(text="Your Turn (X)", fg="#a6e3a1")

    def _check_end_state(self):
        if not is_terminal(self.board):
            return False

        self.game_over = True
        winner = check_winner(self.board)
        if winner == PLAYER_X:
            self.status_label.config(text="You Win! (X)", fg="#a6e3a1")
            result_msg = "You Win! (X)"
        elif winner == PLAYER_O:
            self.status_label.config(text="AI Wins! (O)", fg="#f38ba8")
            result_msg = "AI Wins! (O)"
        else:
            self.status_label.config(text="It's a Draw!", fg="#f9e2af")
            result_msg = "It's a Draw!"

        play_again = messagebox.askyesno(
            "Game Over", f"{result_msg}\n\nDo you want to start a new game?"
        )
        if play_again:
            self.reset_game()
        return True

    def run_first_move_comparison(self):
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, "Running comparison on empty board...\n")
        self.root.update_idletasks()

        comp = compare_algorithms_on_empty_board(max_depth=None)
        mm = comp["minimax"]
        ab = comp["alphabeta"]

        report = (
            "=== First Move Comparison ===\n"
            f"Minimax    -> Move {mm['move']}\n"
            f"  Nodes: {mm['expanded_nodes']} | Time: {mm['running_time']:.6f}s\n"
            f"Alpha-Beta -> Move {ab['move']}\n"
            f"  Nodes: {ab['expanded_nodes']} | Time: {ab['running_time']:.6f}s\n"
        )
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, report)

    def run_100_simulation(self):
        algo_x = self.algo_x_var.get()
        algo_o = self.algo_o_var.get()

        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(
            tk.END, f"Running 100 games ({algo_x} vs {algo_o})...\n"
        )
        self.root.update_idletasks()

        res = run_ai_vs_ai_simulation(
            num_games=100, algo_x=algo_x, algo_o=algo_o
        )
        report = (
            f"=== 100 Games ({algo_x} vs {algo_o}) ===\n"
            f"X ({algo_x}) Wins: {res['x_wins']}\n"
            f"O ({algo_o}) Wins: {res['o_wins']}\n"
            f"Draws: {res['draws']}\n"
            f"Avg Nodes -> X: {res['avg_nodes_x']:.1f} | O: {res['avg_nodes_o']:.1f}\n"
            f"Avg Time  -> X: {res['avg_time_x']:.6f}s | O: {res['avg_time_o']:.6f}s\n"
        )
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, report)


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()