from itertools import combinations

def check_sum(numbers):
    # TODO return True if the list can be partitioned into two lists 
    #       so that both lists have the same sum
    n = len(numbers)
    if n == 2:
        return numbers[0] == numbers[1]

    total_sum = sum(numbers)
    half_sum = total_sum/2 # no double //

    for i in range(1, n +1):
        for comb in combinations(numbers, i):
        # iterator, not list
            if sum(comb) == half_sum:
                return True
        
    return False  

    # model solution

    """
    import itertools

    def check_sum(numbers):
        total_sum = sum(numbers)
        choices = itertools.product([False, True], repeat=len(numbers))

        for choice in choices:
            choice_sum = 0

            for pos in range(len(numbers)):
                if choice[pos]:
                    choice_sum += numbers[pos]

            if choice_sum * 2 == total_sum:
                return True

        return False
    """

if __name__ == "__main__":
    print(check_sum([1, 2, 3, 4])) # True
    print(check_sum([1, 2, 3, 5])) # False
    print(check_sum([0])) # True
    print(check_sum([2, 2])) # True
    print(check_sum([2, 4])) # False
    print(check_sum([1, 5, 6, 3, 5])) # True
    print(check_sum([1, 5, 5, 3, 5])) # False
    print(check_sum([10**9, 2*10**9, 10**9])) # True
    print(check_sum([1, 1, 1, 1, 1, 1, 1, 1, 1, 123])) # False