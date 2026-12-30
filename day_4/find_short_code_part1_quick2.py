import re
from copy import deepcopy
import time
codes = ['r','o','y','g','b','v']


def read_input():
    with open("input.txt", "r") as file:
        return file.read().splitlines()


def find_repeated_chunk_relaxed(sequence,chunk):
    if '?' in chunk:
        return None
    else:
        valid_chunk = True
        i=len(chunk)
        for next_start in range(i,len(sequence),len(chunk)):
            next_sequence = sequence[next_start:next_start+len(chunk)]
            chunk_to_compare = chunk[:len(next_sequence)]
            next_sequence_to_compare = next_sequence.replace('?','.')
            if not re.match(rf'{next_sequence_to_compare}',chunk_to_compare):
                valid_chunk = False
        if valid_chunk:
            return chunk


def combine_ab(a: str, b: str) -> tuple[bool, str | None]:
    if len(a) != len(b):
        return False, None
    result = []
    for x, y in zip(a, b):
        if x == "?":
            result.append(y)
        elif y == "?":
            result.append(x)
        elif x == y:
            result.append(x)
        else:
            return False, None

    return True, "".join(result)



def find_repeated_chunk_part2(sequence,chunk):
    valid_chunk = True
    i=len(chunk)
    for next_start in range(i,len(sequence),len(chunk)):
        next_sequence = sequence[next_start:next_start+len(chunk)]
        chunk_to_compare = chunk[:len(next_sequence)]
        next_sequence_to_compare = next_sequence
        # print(f"Next start: {next_start}, original_chunk: {chunk}, chunk_to_compare: {chunk_to_compare}, next_sequence_to_compare: {next_sequence_to_compare}")
        valid, combined_chunk = combine_ab(chunk_to_compare,next_sequence_to_compare)
        # print(f"Valid: {valid}, Combined chunk: {combined_chunk}")
        if not valid:
            valid_chunk = False
            break
        else:
            if chunk == chunk_to_compare:
                chunk = combined_chunk
    if valid_chunk:
        return chunk
    else:
        return None


def replace_code_and_find_chunk(sequence_input,i):
    """
    A recursive function to try to replace '?' in position i and check if a minimum length chunk can be found
    If not, proceed to next i and repeat 
    """
    chunk = find_repeated_chunk_part2(sequence_input,sequence_input[:(i+1)])    
    if chunk is not None:
        return (True,chunk)
    else:
        return (False,[sequence_input])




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


    ## PART 2: find the shortest repeated chunk for a long input
    cumulative_input = "".join(inputs)
    start_time = time.time()
    chunk = find_chunks_bfs(cumulative_input, 0)
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")
    print(f"Chunk: {chunk} length: {len(chunk)}")

##  "??v?g?gb" ==> "gbvr