from itertools import combinations
def count_combinations(cards, target):
    # TODO  return the number of valid combinations
    # sum(combination) == targ, combination is a subet of combinations
    combination_counter = 0
    for i in range(1, len(cards) + 1): # count from 1 
        for comb in combinations(cards, i):
            if sum(comb) == target:
                combination_counter += 1

    return combination_counter
# model solution using product  
"""
import itertools

def count_combinations(cards, target):
    choices = itertools.product([True, False], repeat=len(cards))
    count = 0

    for choice in choices:
        value_sum = 0
        for pos in range(len(cards)):
            if choice[pos]:
                value_sum += cards[pos]

        if value_sum == target:
            count += 1

    return count
"""

if __name__ == "__main__":
    print(count_combinations([2, 1, 4, 6], 6)) # 2
    print(count_combinations([1, 1, 1, 1], 2)) # 6
    print(count_combinations([2, 1, 4, 6], 15)) # 0
    print(count_combinations([1], 1)) # 1
    print(count_combinations([1, 2, 3, 4, 5], 5)) # 3
    print(count_combinations([1, 1, 4, 1, 1], 4)) # 2
    print(count_combinations([1] * 10, 5)) # 252