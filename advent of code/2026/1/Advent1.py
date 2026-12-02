from pathlib import Path
import re

# Create an input for the challenge. Each cell in machines has 3 values - button A, button B and the Prize
challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2026\1\input1.txt").read_text().split("\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2026\input_test.txt").read_text().split("\n")

# print(challenge_input)

gizmo_dict = {}

for gizmo in challenge_input:
    if gizmo in gizmo_dict:
        gizmo_dict[gizmo] = gizmo_dict[gizmo] + 1 
    else:
        gizmo_dict[gizmo] = 1

# print(gizmo_dict)

gizmo_ordered = sorted(gizmo_dict.items(), key=lambda item: item[1], reverse=True)
# print(gizmo_ordered)

multiple = int(gizmo_ordered[-1][0]) * int(gizmo_ordered[-2][0]) * int(gizmo_ordered[-3][0])
print(multiple)