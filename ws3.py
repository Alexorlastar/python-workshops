def solve_n_queens(n: int, board: tuple[int, ...] = ()) -> list[tuple[int, ...]]:
    row = len(board)
    if row == n:
        return [board]

    solutions = []
    for col in range(n):
        if all(col != c and abs(row - r) != abs(col - c) for r, c in enumerate(board)):
            solutions.extend(solve_n_queens(n, board + (col,)))
    return solutions


sols = solve_n_queens(8)
print(f"Solutions trouvées : {len(sols)}")
for col in sols[0]:
    print(" ".join("Q" if c == col else "." for c in range(8)))