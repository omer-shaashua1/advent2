from pathlib import Path

# Create an input for the challenge. Each cell in machines has 3 values - button A, button B and the Prize
challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input22025.txt").read_text().split(",")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split(",")

invalid_sum = 0

for ID_range in challenge_input:
    range_start = int(ID_range.split("-")[0])
    range_end = int(ID_range.split("-")[1])
    for i in range(range_start, range_end+1):
        mid = len(str(i)) // 2 
        if str(i)[:mid] == str(i)[mid:]:
            invalid_sum = invalid_sum + i
            
print(invalid_sum)
# test = "22"
# print(test[:1]==test[1:])