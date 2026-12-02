from pathlib import Path
import re

# Create an input for the challenge. Each cell in machines has 3 values - button A, button B and the Prize
challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2026\2\input2.txt").read_text()
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2026\input_test.txt").read_text()

# print(challenge_input)

program = list(challenge_input)
# print(program)

track = [ "o", "y", "g", "b", "v","r"]
location = "r"
steps = 0

maximized_program = sorted(program, key = lambda x : track.index(x), reverse=True)
print(maximized_program)

for instruction in maximized_program:
    if instruction == location:
        steps = steps + 6
    else:
        steps = steps + ((track.index(instruction) - track.index(location))%6)
        location = instruction

print(steps)