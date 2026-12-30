import re
from copy import deepcopy
import time
codes = ['r','o','y','g','b','v']


def read_input():
    with open("input.txt", "r") as file:
        return file.read().splitlines()

# def find_repeated_chunk(sequence):
#     for i in range(len(sequence)):
#         if i == len(sequence) - 1:
#             return sequence
#         else:
#             valid_chunk = True
#             chunk = sequence[:i+1]
#             for next_start in range(i+1,len(sequence),len(chunk)):
#                 next_sequence = sequence[next_start:next_start+len(chunk)]
#                 if chunk[:len(next_sequence)] != next_sequence:
#                     valid_chunk = False
#             if valid_chunk:
#                 return chunk

def find_repeated_chunk_relaxed(sequence):
    for i in range(len(sequence)):
        if i == len(sequence) - 1:
            return sequence
        else:
            chunk = sequence[:i+1]
            if '?' in chunk:
                return None
            else:
                valid_chunk = True
                for next_start in range(i+1,len(sequence),len(chunk)):
                    next_sequence = sequence[next_start:next_start+len(chunk)]
                    chunk_to_compare = ''.join(chunk[:len(next_sequence)])
                    next_sequence_to_compare = ''.join(next_sequence).replace('?','.')
                    if not re.match(rf'{next_sequence_to_compare}',chunk_to_compare):
                        valid_chunk = False
                if valid_chunk:
                    return chunk

def replace_code_and_find_chunk(sequence_input,i):
    """
    A recursive function to try to replace '?' in position i and check if a minimum length chunk can be found
    If not, proceed to next i and repeat 
    """
    if sequence_input[i] != '?': 
        chunk = find_repeated_chunk_relaxed(sequence_input)    
        if chunk is not None:
            return (True,chunk)
        else:
            return (False,[sequence_input])
    # condition 2: replaced last char and found chunk
    elif sequence_input[i] == '?':
        chunk_dict = {}
        possible_chunks = []
        for code in codes:
            sequence_copy = deepcopy(sequence_input)
            sequence_copy = sequence_copy[:i] + code + sequence_copy[i+1:]
            possible_chunks.append(sequence_copy)
            chunk_dict[code] = find_repeated_chunk_relaxed(sequence_copy)
        if set(chunk_dict.values()) != {None}:
            valid_chunks = {item[0]:item[1] for item in chunk_dict.items() if item[1] is not None}
            shortest_chunk = sorted(valid_chunks.items(), key=lambda x: len(x[1]))[0]
            shortest_chunk_sequence = shortest_chunk[1]
            return (True, shortest_chunk_sequence)
        else:
            return (False, possible_chunks)


## WRONG APPROACH: only consider "r"
# def find_chunks_recursive(sequence_input,i):
#     result = replace_code_and_find_chunk(sequence_input,i)
#     if result[0]:
#         return result[1]
#     else:
#         for sequence in result[1]:
#             return find_chunks_recursive(sequence,i+1)

def find_chunks_bfs(sequence_input: str, i: int) -> str:
    """Find the shortest repeated chunk with a breadth-first search.

    Sequences are expanded one index at a time. Every sequence at the current
    depth is checked before any sequence is expanded further. The first depth
    that produces a chunk is enough: filling a later ``?`` only adds
    constraints, so a chunk found deeper cannot be shorter. When several
    sequences succeed at that depth, the shortest chunk is returned.

    Args:
        sequence_input (str): Code sequence, possibly containing ``?``.
        i (int): Index of the next character to resolve.

    Returns:
        str: Shortest repeated chunk found for the sequence.
    """
    frontier = [(sequence_input, i)]
    while frontier:
        next_frontier = []
        found_chunks = []
        for sequence, pos in frontier:
            # Reason: a fully resolved sequence that never matched a shorter
            # prefix is already its own chunk; do not read past the end.
            if pos >= len(sequence):
                found_chunks.append(sequence)
                continue
            if len(sequence) > 100:
                print(f"Checking position {pos} for sequence")
            found, payload = replace_code_and_find_chunk(sequence, pos)
            if found:
                found_chunks.append(payload)
            else:
                for next_sequence in payload:
                    next_frontier.append((next_sequence, pos + 1))
        if found_chunks:
            return min(found_chunks, key=len)
        frontier = next_frontier
    return sequence_input

## OLD APPROACH: only consider "r"
# inputs = read_input()
# culmulative_code_len=0
# for i,input in enumerate(inputs):
#     culmulative_code_len += len(find_chunks_recursive(input,0))
#     print(f"Input {i+1} code: {input} -> {find_chunks_recursive(input,0)} length: {len(find_chunks_recursive(input,0))}")
# print(culmulative_code_len)


if __name__ == "__main__":
    ## PART 1: find the shortest repeated chunk for each input
    start_time = time.time()
    inputs = read_input()
    culmulative_code_len = 0
    for i, sequence in enumerate(inputs):
        chunk = find_chunks_bfs(sequence, 0)
        culmulative_code_len += len(chunk)
        print(f"Input {i+1} code: {sequence} -> {chunk} length: {len(chunk)}")
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")
    print(f"Culmulative code length: {culmulative_code_len}")


##  "??v?g?gb" ==> "gbvrgr"