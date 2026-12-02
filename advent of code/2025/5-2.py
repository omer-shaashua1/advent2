from pathlib import Path

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input52025.txt").read_text().split("\n\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split("\n\n")


fresh_ranges = challenge_input[0].split("\n")
available_ing = challenge_input[1].split("\n")

edges_list = []

for frs_range in fresh_ranges:
    edges = frs_range.split("-")
    edges_list.append((int(edges[0]),int(edges[1])))

unified_ranges = []
for begin,end in sorted(edges_list):
    if unified_ranges and unified_ranges[-1][1] >= begin - 1:
        unified_ranges[-1] = (unified_ranges[-1][0], max(unified_ranges[-1][1], end))
    else:
        unified_ranges.append((begin, end))


number_of_fresh = 0
for fresh_range in unified_ranges:
    number_of_fresh = number_of_fresh + len(range(fresh_range[0],fresh_range[1]+1))

print(number_of_fresh)