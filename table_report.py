from simulation import compare_algorithms_on_empty_board


def build_first_move_report():
    results = compare_algorithms_on_empty_board()

    preferred_order = ["random", "minimax", "alphabeta"]
    keys = [k for k in preferred_order if k in results] + [
        k for k in results.keys() if k not in preferred_order
    ]

    lines = [
        "First-Move Comparison Report (Empty 3x3 Board)",
        "-" * 64,
        f"{'Algorithm':<18} {'Move':<10} {'Nodes':<14} {'Time (s)':<10}",
        "-" * 64,
    ]

    for name in keys:
        entry = results[name]
        move = str(entry.get("move", entry.get("best_move", "N/A")))
        nodes = entry.get("expanded_nodes", entry.get("nodes", 0))
        elapsed = entry.get("running_time", entry.get("time", 0.0))
        lines.append(f"{name:<18} {move:<10} {nodes:<14,} {elapsed:<10.6f}")

    if "minimax" in results and "alphabeta" in results:
        minimax_nodes = results["minimax"].get("expanded_nodes", results["minimax"].get("nodes", 0))
        alphabeta_nodes = results["alphabeta"].get("expanded_nodes", results["alphabeta"].get("nodes", 0))
        saved_nodes = minimax_nodes - alphabeta_nodes
        reduction_pct = (saved_nodes / minimax_nodes * 100) if minimax_nodes else 0.0
        lines.extend([
            "-" * 64,
            f"Nodes saved (Minimax -> Alpha-Beta): {saved_nodes:,} ({reduction_pct:.2f}%)",
        ])

    return "\n".join(lines)


def main():
    report = build_first_move_report()
    print(report)

    with open("first_move_report.txt", "w", encoding="utf-8") as file:
        file.write(report + "\n")


if __name__ == "__main__":
    main()