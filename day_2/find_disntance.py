from collections import Counter

waypoint={'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}

def read_program():
    with open("day_2_input.txt", "r") as file:
        return file.read()

def find_steps(current,target):
    if waypoint[current] == waypoint[target]:
        return len(waypoint)
    if waypoint[target] > waypoint[current]:
        return waypoint[target] - waypoint[current]
    else:
        return len(waypoint) - waypoint[current] + waypoint[target]

current = "r"
cumulative_steps = 0
for target in read_program():
    cumulative_steps += find_steps(current,target)
    current = target
print(f"PART 1: {cumulative_steps}")



### PART 2

def rearrange_program(program, initial):
    """ rearrange program to maximise distance """    
    sequence = ['r','o','y','g','b','v']

    def get_target_sequence(initial):
        return [sequence[i] for i in range(sequence.index(initial),sequence.index(initial)-len(sequence),-1)]

    counter = Counter(program)
    target_sequence = get_target_sequence(initial)

    reconstructed_program = []
    for target in target_sequence:
        reconstructed_program.extend(counter[target] * [target])
    return reconstructed_program



reconstructed_program = rearrange_program(read_program(), "r")
cumulative_steps = 0
for target in reconstructed_program:
    cumulative_steps += find_steps(current,target)
    current = target
print(f"PART 2: {cumulative_steps}")
