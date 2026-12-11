"""Core 0/1 Knapsack solver using forward-recursive Dynamic Programming.

The recurrence follows Puspitasari et al. (2025), Eq. (3). During backtracking,
when taking or skipping an item yields the same optimal value, the solver
prefers taking the current (later) item. This deterministic tie-break reproduces
the selected-item list reported in the paper for the 1 July 2025 dataset.
"""

from __future__ import annotations

from typing import Any


def solve_knapsack(items: list[dict[str, Any]], capacity: int) -> dict[str, Any]:
    """Solve a 0/1 Knapsack instance.

    Each item must contain: no, tujuan, berat, profit.
    Returns optimal profit, selected rows, pending rows, total weight, and DP table.
    """
    if not isinstance(capacity, int) or capacity < 0:
        raise ValueError("Kapasitas harus berupa bilangan bulat non-negatif.")
    if not items:
        raise ValueError("Dataset tidak boleh kosong.")

    weights = [int(item["berat"]) for item in items]
    profits = [int(item["profit"]) for item in items]

    if any(weight <= 0 for weight in weights):
        raise ValueError("Berat setiap barang harus lebih besar dari 0.")
    if any(profit < 0 for profit in profits):
        raise ValueError("Keuntungan tidak boleh bernilai negatif.")

    n = len(items)
    # f[i][y] = keuntungan maksimum dari i barang pertama pada kapasitas y.
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = weights[i - 1]
        profit = profits[i - 1]
        for y in range(capacity + 1):
            if y < weight:
                dp[i][y] = dp[i - 1][y]
            else:
                dp[i][y] = max(
                    dp[i - 1][y],
                    profit + dp[i - 1][y - weight],
                )

    # Backtracking. Tie-break: prefer taking the later item if equally optimal.
    selected_flags = [False] * n
    remaining_capacity = capacity
    for i in range(n, 0, -1):
        weight = weights[i - 1]
        profit = profits[i - 1]
        skip_value = dp[i - 1][remaining_capacity]
        take_value = (
            profit + dp[i - 1][remaining_capacity - weight]
            if weight <= remaining_capacity
            else None
        )
        if take_value is not None and (
            take_value > skip_value or (take_value == skip_value and profit > 0)
        ):
            selected_flags[i - 1] = True
            remaining_capacity -= weight

    selected = []
    pending = []
    all_results = []
    for item, is_selected in zip(items, selected_flags):
        row = dict(item)
        row["status"] = "Terpilih" if is_selected else "Tidak terpilih"
        row["keputusan"] = 1 if is_selected else 0
        all_results.append(row)
        (selected if is_selected else pending).append(row)

    total_weight = sum(int(row["berat"]) for row in selected)
    total_profit = sum(int(row["profit"]) for row in selected)

    return {
        "max_profit": int(dp[n][capacity]),
        "selected": selected,
        "pending": pending,
        "all_results": all_results,
        "total_weight": total_weight,
        "capacity": capacity,
        "unused_capacity": capacity - total_weight,
        "dp_table": dp,
        "selected_flags": selected_flags,
    }
