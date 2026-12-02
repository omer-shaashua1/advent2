from pathlib import Path

# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input32025.txt").read_text()
challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text()


cells = challenge_input.split("\n")
cells_list = []

for i in range(len(cells)):
    row = []
    for j in range(len(cells[i])):
        row.append(int(cells[i][j]))
    cells_list.append(row)

sum_of_max = 0

'''
FIST PART ANSWER

# for bank in cells_list:
#     max_first_digit = max(bank[:-1])
#     max_second_dig = max(bank[bank.index(max_first_digit)+1:])
#     max_number = int(str(max_first_digit)+str(max_second_dig))
#     sum_of_max = sum_of_max + max_number

'''
#second part answer
for bank in cells_list:
    i = 1
    max_ith_value = max(bank[:-11])
    max_jolt = str(max_ith_value)
    while i < 11 :
        max_ith_value = max(bank[bank.index(max_ith_value)+1:i-12])
        max_jolt = max_jolt + str(max_ith_value)
        i = i + 1
    if i == 11:
        max_ith_value = max(bank[bank.index(max_ith_value)+1:])
        max_jolt = max_jolt + str(max_ith_value)
                            
    print(max_jolt)


# print(sum_of_max)