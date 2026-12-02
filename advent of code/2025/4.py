from pathlib import Path

challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input42025.txt").read_text().split()
# challenge_input = Path(r"G:\My Drive\Python Projects\advent of code\2025\input_test.txt").read_text().split()

tp_map = []


# create the input for the task. list of list map[row][col]
for i in range(len(challenge_input)):
    row = []
    for j in range(len(challenge_input[i])):
        row.append(challenge_input[i][j])
    tp_map.append(row)


#a function that checks is a tp roll is accessible (i.e. if it has less than 4 tps around)
def check_square(map: list, location: tuple):
    tps = 0
    for row_nu in range(max(location[0]-1, 0), min(location[0]+2, len(tp_map))):
        for col_nu in range(max(location[1]-1, 0), min(location[1]+2, len(tp_map))):
            if tp_map[row_nu][col_nu] == "@":
                tps = tps + 1
    if tps < 5:
        return True
    else:
        return False


# creats a list of all the locations of tp rolls
def tp_location_map(map: list):
    tp_locations = []
    for line_nu in range(len(map)):
        for col_nu in range(len(map[line_nu])):
            if map[line_nu][col_nu] == "@":
                tp_locations.append((line_nu, col_nu))
    return tp_locations


# takes a list of all the accesible tp rolls and exchanges them with a blank square
def remove_accesible(map:list, location_map:list):
    number_of_accesible = 0
    for location in location_map:
        map[location[0]][location[1]] = "."
        number_of_accesible = number_of_accesible + 1
    return (map, number_of_accesible)


# returns a map of all acceible tp rolls. 
def find_accesible(map: list, location_list: list):
    acceible_list = []
    for location in location_list:
        if check_square(map, location):
            acceible_list.append(location)
    return acceible_list

number_of_accesible = 0

while len(find_accesible(tp_map, tp_location_map(tp_map))) > 0:
    number_of_accesible = number_of_accesible + remove_accesible(tp_map, find_accesible(tp_map, tp_location_map(tp_map)))[1]
    
print(number_of_accesible)
# print(len(find_accesible(tp_map, tp_location_map(tp_map))))
# number_of_accesable = 0
# for tp_loc in tp_locations:
#     if check_square(tp_map, tp_loc) < 5:
#         number_of_accesable += 1

# print(number_of_accesable)