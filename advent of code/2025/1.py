from pathlib import Path
import re

# Create an input for the challenge. Each cell in machines has 3 values - button A, button B and the Prize
challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input12025.txt").read_text().split("\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split("\n")

location = 50
number_of_zeros = 0

for move in challenge_input:
    direction = move[0]
    amount = int(move[1::])
    if direction == "R":
        location = location + amount
        if location >= 100:
            number_of_zeros = number_of_zeros + (location // 100)
        location = location % 100
    if direction == "L":
        old_location = location
        location = location - amount
        if location <= 0:
            number_of_zeros = number_of_zeros + (-location // 100) + 1
            if old_location == 0:
                number_of_zeros = number_of_zeros -1
        location = location % 100



print(number_of_zeros)