from itertools import permutations

def find_codes(pattern):
    # TODO return a list that contains all the matching codes in order from the smallest to the largest
    # no repeated digits

    pattern_set = set(pattern)
    num_list = list("123456789") # reverse 1-9 not needed when no .pop() involved
    available = [num for num in num_list if num not in pattern_set]
    results = []

    q_mark_index = [i for i, chr in enumerate(pattern) if chr == "?"]
    # using index to use its value makes list comprehension very complicated
    # enumerate() makes it easier

    for perm in permutations(available, len(q_mark_index)):
        chars = list(pattern) # to make it easier to mutate
        for pos, digit in zip(q_mark_index, perm): # zip to iterate tuple
            chars[pos] = digit
        results.append("".join(chars)) # back to str and append
    
    return results

    # old solution that fails for permutation
    """
    pattern_set = set(pattern)
    num_list = list("987654321")
    available = [num for num in num_list if num not in pattern_set]

    results = []
    temp_list = []
    
    last_q = -1
            
    for i in range(len(pattern)):
        if pattern[i] == "?":
            temp_list.append(available.pop())
            last_q = i
        else:
            temp_list.append(pattern[i])

    results.append("".join(temp_list))

    if last_q > -1:
        while available:
            temp_list[last_q] = available.pop()
            results.append("".join(temp_list))

    return results
    """
    # model solution using regex

    """
    import itertools
    import re

    def find_codes(pattern):
        codes = itertools.product("123456789", repeat=4)
        regex = "^" + pattern.replace("?", ".") + "$"

    result = []
    for code in codes:
        code = "".join(code)
        if re.match(regex, code) and len(code) == len(set(code)):
            result.append(code)
    return result
    """

if __name__ == "__main__":
    codes = find_codes("24?5")
    print(codes) # ['2415', '2435', '2465', '2475', '2485', '2495']

    codes = find_codes("1?2?")
    print(codes[:5]) # ['1324', '1325', '1326', '1327', '1328']
    print(len(codes)) # 42

    codes = find_codes("????")
    print(codes[:5]) # ['1234', '1235', '1236', '1237', '1238']
    print(len(codes)) # 3024