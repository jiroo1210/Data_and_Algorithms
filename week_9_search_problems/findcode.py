import re
from itertools import permutations

class Oracle:
    def __init__(self, code):
        self.code = code
        self.counter = 0

    def check_code(self, code):
        self.counter += 1
        if self.counter > 16:
            raise RuntimeError("too many check_code calls")

        if type(code) != str or not re.match("^[1-9]{4}$", code) or len(code) != len(set(code)):
            raise RuntimeError("invalid code for check_code")

        in_place = in_code = 0
        for pos in range(4):
            if code[pos] in self.code:
                if code[pos] == self.code[pos]:
                    in_place += 1
                else:
                    in_code += 1

        return in_place, in_code

def find_code(oracle):
    # TODO return original code
    
    # oracle will use check_code 16 times maximum 
    # use helper function with same scoring system, not directly call oracle.check_code()
    # code is 4 digits, each digit is from 1 to 9 without repeatition
    # using sum(answer) == 4: permutations(guess) made more loops to check

    candidates = ["".join(perm) for perm in permutations("123456789", 4)]
    # total 9P4 = 3024 candidates

    # check if loop or recursion works for brute force
    while candidates:
        guess = candidates[0]
        answer = oracle.check_code(guess)
        if answer == (4,0):
            return guess
        candidates = [c for c in candidates if calc_score(guess, c) == answer]
        # only keep the candidates with same score with guess

    return code

def calc_score(guess, candidate):
    # mirror the .check_code() method
    in_place = sum(g == c for g,c in zip(guess, candidate))
    # match gives 1, no match 0
    in_code = sum(g in candidate for g in guess) - in_place
    # in gives 1, not in gives 0
    
    return in_place, in_code

# model solution is close to what I originally envisioned 
# 1. find which numbers are in the original code, use "1234", "5678" scores
#   if sum(answer) < 4, then 9 is in code
# 2. find which positions are in code, if sum(answer) == sum(answer with 9), 9 is in that position
#   repeat for rest of digits

"""
def find_code(oracle):
    results = {}
    for code in ["1234", "5678"]:
        results[code] = sum(oracle.check_code(code))
    # 2 guesses
    code_numbers = []
    if sum(results.values()) < 4:
        code_numbers.append("9")

    template = ""
    for code in ["1234", "5678"]:
        for pos in range(4):
            new_code = code[:pos] + "9" + code[pos+1:]
            result = sum(oracle.check_code(new_code))
            if (results[code] == result) == ("9" in code_numbers):
                # if "9" is in code_numbers, then result == results[code]
                # if "9" is not in code_numbers, then result != results[code]
                code_numbers.append(code[pos])
            elif len(template) < 4:
                template += code[pos]
    # 2*4 guesses

    # now template has the numbers in 1 string
    # while code_numbers has them in [strings] 
    # time to nail the positions

    final_code = ["?"] * 4
    empty_pos = [0, 1, 2, 3]
    for number in code_numbers:
        for pos in empty_pos:
            new_code = template[:pos] + number + template[pos+1:]
            if pos == empty_pos[-1] or oracle.check_code(new_code)[0] == 1:
                final_code[pos] = number
                empty_pos.remove(pos)
                break
            # at max 6 calls

    return "".join(final_code)
"""
    

if __name__ == "__main__":
    # example of using the oracle
    oracle = Oracle("4217")
    print(oracle.check_code("1234")) # (1, 2)
    print(oracle.check_code("3965")) # (0, 0)
    print(oracle.check_code("4271")) # (2, 2)
    print(oracle.check_code("4217")) # (4, 0)

    # example of using the function find_code
    oracle = Oracle("4217")
    code = find_code(oracle)
    print(code) # 4217