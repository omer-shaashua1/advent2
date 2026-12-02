from pathlib import Path

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input32025.txt").read_text()
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text()


cells = challenge_input.split("\n")
cells_list = []

for i in range(len(cells)):
    row = []
    for j in range(len(cells[i])):
        row.append(int(cells[i][j]))
    cells_list.append(row)

sum_of_max = 0
jolt_list = []

for bank in cells_list:
    last_index = -1
    new_idx = 0
    jolt = ""
    while len(jolt) < 12:
        i = last_index + 1
        while i in range(last_index, len(bank)+len(jolt)-11):
            if bank[new_idx] < bank[i]:
                new_idx = i
            i = i + 1
        jolt = jolt + str(bank[new_idx])
        last_index = new_idx
        new_idx = new_idx + 1
    sum_of_max = sum_of_max + int(jolt)
    print(jolt)

print(sum_of_max)