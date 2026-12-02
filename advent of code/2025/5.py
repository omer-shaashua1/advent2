from pathlib import Path

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input52025.txt").read_text().split("\n\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split("\n\n")


fresh_ranges = challenge_input[0].split("\n")
available_ing = challenge_input[1].split("\n")

edges_list = []

for frs_range in fresh_ranges:
    edges = frs_range.split("-")
    edges_list.append((edges[0],edges[1]))

fresh_ing = 0

def check_fresh(ingredient:str, range_list:list):
    for fresh_range in range_list:
        if int(fresh_range[0]) <= int(ingredient) <= int(fresh_range[1]):
            return True
    return False



for ing in available_ing:
    if check_fresh(ing, edges_list):
        fresh_ing = fresh_ing + 1

