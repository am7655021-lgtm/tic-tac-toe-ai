from game_logic import (
    PLAYER_O,
    PLAYER_X,
    check_winner,
    create_board,
    is_terminal,
    make_move,
)
from ai_algorithms import (
    choose_alphabeta_move,
    choose_minimax_move,
    random_move,
)


def compare_algorithms_on_empty_board(max_depth=None):
    board_mm = create_board()
    move_mm, stats_mm = choose_minimax_move(
        board_mm, PLAYER_X, PLAYER_O, max_depth=max_depth
    )

    board_ab = create_board()
    move_ab, stats_ab = choose_alphabeta_move(
        board_ab, PLAYER_X, PLAYER_O, max_depth=max_depth
    )

    return {
        "minimax": {"move": move_mm, **stats_mm},
        "alphabeta": {"move": move_ab, **stats_ab},
    }


def _pick_ai_move(board, algo_name, ai_player, human_player, max_depth=None):
    if algo_name == "random":
        return random_move(board), {"expanded_nodes": 0, "running_time": 0.0}
    if algo_name == "minimax":
        return choose_minimax_move(board, ai_player, human_player, max_depth=max_depth)
    if algo_name == "alphabeta":
        return choose_alphabeta_move(board, ai_player, human_player, max_depth=max_depth)
    raise ValueError(f"Unknown algorithm: {algo_name}")


def run_ai_vs_ai_simulation(
    num_games=100,
    algo_x="alphabeta",
    algo_o="random",
    depth_x=None,
    depth_o=None,
):
    x_wins = 0
    o_wins = 0
    draws = 0

    total_nodes_x = 0
    total_time_x = 0.0
    moves_x = 0

    total_nodes_o = 0
    total_time_o = 0.0
    moves_o = 0

    for game_idx in range(num_games):
        board = create_board()
        # Alternate starting player so stats are balanced
        current_player = PLAYER_X if game_idx % 2 == 0 else PLAYER_O

        while not is_terminal(board):
            if current_player == PLAYER_X:
                move, stats = _pick_ai_move(
                    board, algo_x, PLAYER_X, PLAYER_O, max_depth=depth_x
                )
                if move is not None:
                    make_move(board, move[0], move[1], PLAYER_X)
                    total_nodes_x += stats["expanded_nodes"]
                    total_time_x += stats["running_time"]
                    moves_x += 1
                current_player = PLAYER_O
            else:
                move, stats = _pick_ai_move(
                    board, algo_o, PLAYER_O, PLAYER_X, max_depth=depth_o
                )
                if move is not None:
                    make_move(board, move[0], move[1], PLAYER_O)
                    total_nodes_o += stats["expanded_nodes"]
                    total_time_o += stats["running_time"]
                    moves_o += 1
                current_player = PLAYER_X

        winner = check_winner(board)
        if winner == PLAYER_X:
            x_wins += 1
        elif winner == PLAYER_O:
            o_wins += 1
        else:
            draws += 1

    return {
        "games": num_games,
        "algo_x": algo_x,
        "algo_o": algo_o,
        "x_wins": x_wins,
        "o_wins": o_wins,
        "draws": draws,
        "avg_nodes_x": total_nodes_x / moves_x if moves_x else 0,
        "avg_time_x": total_time_x / moves_x if moves_x else 0,
        "avg_nodes_o": total_nodes_o / moves_o if moves_o else 0,
        "avg_time_o": total_time_o / moves_o if moves_o else 0,
    }


def print_simulation_report(sim):
    print(f"=== AI vs AI Simulation ({sim['games']} Games) ===")
    print(f"Player X ({sim['algo_x']}): {sim['x_wins']} wins")
    print(f"Player O ({sim['algo_o']}): {sim['o_wins']} wins")
    print(f"Draws: {sim['draws']}")
    print(
        f"Avg Nodes -> X: {sim['avg_nodes_x']:.1f} | O: {sim['avg_nodes_o']:.1f}"
    )
    print(
        f"Avg Time  -> X: {sim['avg_time_x']:.6f}s | O: {sim['avg_time_o']:.6f}s"
    )


if __name__ == "__main__":
    comp = compare_algorithms_on_empty_board(max_depth=None)
    print("=== Empty Board First Move Comparison ===")
    print(
        f"Minimax    -> move={comp['minimax']['move']}, "
        f"nodes={comp['minimax']['expanded_nodes']}, "
        f"time={comp['minimax']['running_time']:.6f}s"
    )
    print(
        f"Alpha-Beta -> move={comp['alphabeta']['move']}, "
        f"nodes={comp['alphabeta']['expanded_nodes']}, "
        f"time={comp['alphabeta']['running_time']:.6f}s"
    )
    print()

    sim_result = run_ai_vs_ai_simulation(
        num_games=100, algo_x="alphabeta", algo_o="random"
    )
    print_simulation_report(sim_result)