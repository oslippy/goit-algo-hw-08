import heapq
import random


def min_cost_to_connect_cables(cables: list[int]) -> int:
    if not cables or len(cables) == 1:
        return 0

    total_cost = 0
    heapq.heapify(cables)
    print(f"Heap before calculating: {cables}")
    while len(cables) > 1:
        min_a = heapq.heappop(cables)
        min_b = heapq.heappop(cables)
        min_sum = min_a + min_b
        total_cost += min_sum
        heapq.heappush(cables, min_sum)
        print(
            f"{min_a} and {min_b} -> cost {min_sum}, total {total_cost}, {min_sum} insert to heap -> {cables}"
        )

    return total_cost


if __name__ == "__main__":
    rand_cables = random.choices(range(50), k=10)
    min_cost_to_connect_cables(rand_cables)
