from math import comb
def count_numbers(length, numbers):
    # TODO return the number of ascending integers of given length

    # each selection has only one way to be arranged in ascending order
    # nCr = n! / (r! * (n-r)!)
    # but combination with replacements -> r-1 bars between n stars
    # (n+r-1)Cr
    # (n+r-1)! / (r! * (n-1)!)
    
    digits = set(numbers)
    if length > 1:
        digits.discard("0")
        # no leading zeros

    # d = n, r = length
    d = len(digits)
    if d == 0:
        return 0

    return comb(d + length -1, length)

    # failed solution; too slow
    """
    results = 0
    num_list = [int(num) for num in numbers]

    if n == 1:
        return len(num_list)

    for pro in product(num_list, repeat = length):
        for i in range(len(pro)-1):
            if pro[i] > pro[i+1]:
                break
        else:
            results += 1
    return results
    """
    # model solution
    """
    def count_numbers(length, digits):
    numbers = []
    for digit in digits:
        if digit != "0" or length == 1:
            numbers.append(digit)

    count = 0
    for number in numbers:
        if len(number) == length:
            count += 1
            continue

        for digit in digits:
            if digit >= number[-1]:
                numbers.append(number + digit)

    return count
    """
if __name__ == "__main__":
    print(count_numbers(3, "123")) # 10
    print(count_numbers(5, "1")) # 1
    print(count_numbers(2, "137")) # 6
    print(count_numbers(8, "25689")) # 495
    print(count_numbers(1, "0")) # 1
    print(count_numbers(2, "0")) # 0
    print(count_numbers(10, "12")) # 11
    print(count_numbers(1, "01")) # 2
    print(count_numbers(10, "123456789")) # 43758