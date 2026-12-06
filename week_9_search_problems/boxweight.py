from math import ceil

def min_count(weights, max_weight):
    # TODO return the smallest number of boxes needed
        #   if not possible, return -1
    if not weights:
        return 0
    sorted_w = sorted(weights, reverse=True) # indexing from left was easier
    if sorted_w[0] > max_weight:
        return -1
    bare_min = ceil(sum(weights)/max_weight)
    
    def box_full(idx, bins): # empty bins
        if idx == len(sorted_w):
            return True # all items placed in boxes

        weight = sorted_w[idx]

        for i in range(len(bins)):
            if bins[i] + weight <= max_weight:
                bins[i] += weight
                # weight added can I add one more?
                if box_full(idx + 1, bins):
                    # recursion to check if adding next biggest weight works
                    return True
                # only remove if adding the weight didn't lead to a solution
                bins[i] -= weight
                # adding last one was too much

        return False

    for k in range(bare_min, len(weights) + 1): # upto actual length
        if box_full(0, [0]*k):
            return k
    
    return -1

# model solution uses permutation

"""
import itertools

def min_count(weights, max_weight):
    if len(weights) == 0:
        return 0
    if max(weights) > max_weight:
        return -1

    min_result = len(weights)

    for order in itertools.permutations(weights):
        box_count = 0
        box_weight = max_weight

        for weight in order:
            if box_weight + weight > max_weight:
                box_count += 1
                box_weight = weight
            else:
                box_weight += weight

        min_result = min(min_result, box_count)

    return min_result
"""
if __name__ == "__main__":
    print(min_count([2, 3, 3, 5], 7)) # 2
    print(min_count([2, 3, 3, 5], 6)) # 3
    print(min_count([2, 3, 3, 5], 5)) # 3
    print(min_count([2, 3, 3, 5], 4)) # -1

    print(min_count([], 1)) # 0
    print(min_count([1], 1)) # 1
    print(min_count([1, 1, 1, 1], 1)) # 4
    print(min_count([1, 1, 1, 1], 4)) # 1

    print(min_count([3, 4, 1, 2, 3, 3, 5, 9], 10)) # 3