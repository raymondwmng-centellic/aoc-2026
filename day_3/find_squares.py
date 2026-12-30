import numpy as np

def load_puzzle_input():
    rows = []
    with open("puzzle_input.txt", "r") as file:
        for line in file:
            rows.append([1 if x == "#" else 0 for x in line.strip()])
    return np.array(rows, dtype=np.uint8)    


def find_squares(areas):
    """
    Scan from top left to bottom right, find square using the following rule:
    in row i, column j, if areas[i,j] == 1, find all k>j such that areas[i,k] == 1
    for such k, check 2 more critieria:
        - areas[i+(k-j),i] == 1
        - areas[i+(k-j),k] == 1
    if both criteria are met, then the square is found.
    if not move on
    """
    num_squares = 0
    for i in range(areas.shape[0]):
        for j in range(areas.shape[1]):
            if areas[i,j] == 1:
                for k in range(j+1, areas.shape[1]):
                    if areas[i,k] == 1 and i+(k-j) < areas.shape[0] and areas[i+(k-j),j] == 1 and areas[i+(k-j),k] == 1:
                        num_squares += 1
    return num_squares

def find_squares_rotated(areas):
    """
    Find rotated squares
    For each i, look for 1 quadrant j2 < j, i2 <= i only
    """
    num_squares = 0
    for i in range(areas.shape[0]):
        for j in range(areas.shape[1]):
            if areas[i,j] == 1:
                for k_h_shift in range(1, areas.shape[1]-j):
                     for k_v_shift in range(-i, 1):
                        if (i+k_v_shift) < areas.shape[0] and (i+k_v_shift) >= 0 and (j+k_h_shift) < areas.shape[1] and (j+k_h_shift) >= 0 and areas[i+k_v_shift,j+k_h_shift] == 1:
                            if (i+k_h_shift) < areas.shape[0] and (j-k_v_shift) < areas.shape[1] and (j-k_v_shift) >= 0 and areas[i+k_h_shift,j-k_v_shift] == 1:
                                if (i+k_v_shift+k_h_shift) < areas.shape[0] and (i+k_v_shift+k_h_shift) >= 0 and (j+k_h_shift-k_v_shift) < areas.shape[1] and (j+k_h_shift-k_v_shift) >= 0 and areas[i+k_v_shift+k_h_shift,j+k_h_shift-k_v_shift] == 1:
                                    num_squares += 1
    return num_squares



areas = load_puzzle_input()
print(f"Areas has shape: {areas.shape}")
print(find_squares(areas))
print(find_squares_rotated(areas))


