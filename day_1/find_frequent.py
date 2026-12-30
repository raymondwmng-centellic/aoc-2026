from collections import Counter

def find_three_most_frequent(arr):
    return Counter(arr).most_common(3)

def find_three_least_frequent(arr):
    return Counter(arr).most_common()[-3:]


print(find_three_most_frequent([57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]))

with open("day_1_1_input.txt", "r") as file:
    data = file.read()
    data = data.strip().split("\n")
    data = [int(x) for x in data]
    print(find_three_most_frequent(data))


with open("day_1_1_input.txt", "r") as file:
    data = file.read()
    data = data.strip().split("\n")
    data = [int(x) for x in data]
    print(find_three_least_frequent(data))