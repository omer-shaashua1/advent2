from pathlib import Path
import re

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input72025.txt").read_text().split("\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split("\n")


split_input = []

for i in range(len(challenge_input)):
    row = []
    for j in range(len(challenge_input[i])):
        row.append(challenge_input[i][j])
    split_input.append(row)

def find_input_loc(inp_map:list):
    for i in range(len(inp_map[0])):
        if inp_map[0][i] == 'S':
            return i
    return False

inputloc = find_input_loc(split_input)
print(inputloc)

def line_move(input_map:list, line:int, split_nu:int):
    for x_pos in range(len(input_map[line])):
        if input_map[line][x_pos] == '|':
            if input_map[line+1][x_pos] == '.':
                input_map[line+1][x_pos] = '|'
            if input_map[line+1][x_pos] == '^':
                input_map[line+1][x_pos-1] = '|'
                input_map[line+1][x_pos+1] = '|'
                split_nu = split_nu + 1
    return input_map, split_nu

split_nu = 0
for line_number in range(len(split_input)-1):
    split_input, split_nu = line_move(split_input, line_number, split_nu)

for line in split_input:
    print(line)

print(split_nu)