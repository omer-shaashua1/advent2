from pathlib import Path
import re

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input62025.txt").read_text().split("\n")
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split("\n")

split_input = []

for block in challenge_input:
    block = block.strip()
    block = re.sub(" +"," ", block)
    split_input.append(block.split(" "))

    
homework_questions = []

for block in split_input:
    while len(homework_questions) < len(block):
        homework_questions.append([])
    for i in range(len(block)):
        homework_questions[i].append(block[i])


total = 0
for question in homework_questions:
    answer = 0
    if question[-1] == "+":
        for number in question[:-1]:
            answer += int(number)
    if question[-1] == "*":
        answer = int(question[0])
        for number in question[1:-1]:
            answer *= int(number)
    total += answer
print(total)
#