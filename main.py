"""Fast Dijkstra solver for the Shortest Path Blitz bounty.

Reads one case from the input directory and writes answers to the
output directory. Queries are grouped by source, and each Dijkstra
run stops as soon as every target for that source is settled.
"""
import os
import heapq


def solve_one_case(input_path, output_path):
    with open(input_path, "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    if not numbers:
        return
    cursor = 0
    node_count = numbers[cursor]
    cursor += 1
    edge_count = numbers[cursor]
    cursor += 1
    query_count = numbers[cursor]
    cursor += 1
    neighbours = [[] for _ in range(node_count)]
    for _ in range(edge_count):
        start = numbers[cursor]
        end = numbers[cursor + 1]
        weight = numbers[cursor + 2]
        cursor += 3
        if 0 <= start < node_count and 0 <= end < node_count:
            neighbours[start].append((end, weight))
    queries = []
    for _ in range(query_count):
        source = numbers[cursor]
        target = numbers[cursor + 1]
        cursor += 2
        queries.append((source, target))
    grouped = {}
    for position, (source, target) in enumerate(queries):
        grouped.setdefault(source, []).append((position, target))
    answers = [-1] * len(queries)
    # Zero-weight edges are allowed, so Dijkstra with a heap is used,
    # never a plain breadth-first search.
    huge = 10 ** 30
    for source, wanted in grouped.items():
        targets_left = {target for _, target in wanted}
        targets_left.discard(source)
        best = {source: 0}
        frontier = [(0, source)]
        while frontier and targets_left:
            distance, node = heapq.heappop(frontier)
            if distance != best.get(node, huge):
                continue
            if node in targets_left:
                targets_left.discard(node)
                if not targets_left:
                    break
            for neighbour, weight in neighbours[node]:
                candidate = distance + weight
                if candidate < best.get(neighbour, huge):
                    best[neighbour] = candidate
                    heapq.heappush(frontier, (candidate, neighbour))
        for position, target in wanted:
            answers[position] = best.get(target, -1) if target != source else 0
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(str(value) for value in answers))
        if answers:
            handle.write("\n")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    input_files = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if not input_files:
        return
    input_name = sorted(input_files)[0]
    case_id = os.path.splitext(input_name)[0]
    os.makedirs(output_dir, exist_ok=True)
    solve_one_case(
        os.path.join(input_dir, input_name),
        os.path.join(output_dir, case_id + ".out"),
    )


if __name__ == "__main__":
    main()
