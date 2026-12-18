import random
import time
from game_logic import (
    EMPTY,
    evaluate_terminal,
    get_available_moves,
    is_terminal,
)


def random_move(board):
    moves = get_available_moves(board)
    return random.choice(moves) if moves else None


def _minimax_recursive(board, depth, max_depth, is_maximizing, ai_player, human_player, stats):
    stats["expanded_nodes"] += 1

    if is_terminal(board):
        return evaluate_terminal(board, ai_player, human_player, depth)

    if max_depth is not None and depth >= max_depth:
        return 0

    moves = get_available_moves(board)

    if is_maximizing:
        best_score = float("-inf")
        for row, col in moves:
            board[row][col] = ai_player
            score = _minimax_recursive(
                board, depth + 1, max_depth, False, ai_player, human_player, stats
            )
            board[row][col] = EMPTY
            if score > best_score:
                best_score = score
        return best_score
    else:
        best_score = float("inf")
        for row, col in moves:
            board[row][col] = human_player
            score = _minimax_recursive(
                board, depth + 1, max_depth, True, ai_player, human_player, stats
            )
            board[row][col] = EMPTY
            if score < best_score:
                best_score = score
        return best_score


def choose_minimax_move(board, ai_player, human_player, max_depth=None):
    start_time = time.perf_counter()
    stats = {"expanded_nodes": 0}
    moves = get_available_moves(board)

    best_score = float("-inf")
    best_move = None

    for row, col in moves:
        board[row][col] = ai_player
        score = _minimax_recursive(
            board, 1, max_depth, False, ai_player, human_player, stats
        )
        board[row][col] = EMPTY
        if score > best_score:
            best_score = score
            best_move = (row, col)

    elapsed_time = time.perf_counter() - start_time
    return best_move, {
        "score": best_score,
        "expanded_nodes": stats["expanded_nodes"],
        "running_time": elapsed_time,
    }


def _alphabeta_recursive(
    board, depth, max_depth, alpha, beta, is_maximizing, ai_player, human_player, stats
):
    stats["expanded_nodes"] += 1

    if is_terminal(board):
        return evaluate_terminal(board, ai_player, human_player, depth)

    if max_depth is not None and depth >= max_depth:
        return 0

    moves = get_available_moves(board)

    if is_maximizing:
        best_score = float("-inf")
        for row, col in moves:
            board[row][col] = ai_player
            score = _alphabeta_recursive(
                board, depth + 1, max_depth, alpha, beta, False, ai_player, human_player, stats
            )
            board[row][col] = EMPTY
            if score > best_score:
                best_score = score
            if best_score > alpha:
                alpha = best_score
            if beta <= alpha:
                break
        return best_score
    else:
        best_score = float("inf")
        for row, col in moves:
            board[row][col] = human_player
            score = _alphabeta_recursive(
                board, depth + 1, max_depth, alpha, beta, True, ai_player, human_player, stats
            )
            board[row][col] = EMPTY
            if score < best_score:
                best_score = score
            if best_score < beta:
                beta = best_score
            if beta <= alpha:
                break
        return best_score


def choose_alphabeta_move(board, ai_player, human_player, max_depth=None):
    start_time = time.perf_counter()
    stats = {"expanded_nodes": 0}
    moves = get_available_moves(board)

    best_score = float("-inf")
    best_move = None
    alpha = float("-inf")
    beta = float("inf")

    for row, col in moves:
        board[row][col] = ai_player
        score = _alphabeta_recursive(
            board, 1, max_depth, alpha, beta, False, ai_player, human_player, stats
        )
        board[row][col] = EMPTY
        if score > best_score:
            best_score = score
            best_move = (row, col)
        if best_score > alpha:
            alpha = best_score

    elapsed_time = time.perf_counter() - start_time
    return best_move, {
        "score": best_score,
        "expanded_nodes": stats["expanded_nodes"],
        "running_time": elapsed_time,
    }