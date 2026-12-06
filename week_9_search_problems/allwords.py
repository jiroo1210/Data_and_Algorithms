from itertools import permutations
def create_words(word):
    # TODO return a list of the desired words in lexicographical order
    # all words that consist of the letters of a given word and contain no letter twice in a row
    all_perm = [perm for perm in permutations(word)] 
    new_word = set()

    for perm in all_perm:
        for i in range(len(perm)-1):
            if perm[i] == perm[i+1]:
                break # skip this permutation
        else: # no break occurred
            new_word.add("".join(perm))

    return sorted(list(new_word))

# model solution

"""
import itertools

def create_words(word):
    result = set()
    for permutation in itertools.permutations(word):
        valid = True
        for pos in range(len(permutation) - 1):
            if permutation[pos] == permutation[pos + 1]:
                valid = False
        if valid:
            result.add("".join(permutation))
    return sorted(result)
"""
if __name__ == "__main__":
    print(create_words("abc")) # ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
    print(create_words("aab")) # ['aba']
    print(create_words("aaab")) # []

    print(create_words("kala"))
    # ['akal', 'akla', 'alak', 'alka', 'kala', 'laka']

    print(create_words("syksy"))
    # ['ksysy', 'kysys', 'skysy', 'syksy', 'sykys', 'sysky', 
    #  'sysyk', 'yksys', 'ysksy', 'yskys', 'ysyks', 'ysysk']

    print(len(create_words("aybabtu"))) # 660
    print(len(create_words("abcdefgh"))) # 40320