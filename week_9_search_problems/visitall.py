from itertools import permutations

def find_route(distances):
    # TODO return the length of the route and one route of that length
    # matrix[city1][city2] = distance between two cities
    # cities from 1-8 max

    best_len = float('inf')
    best_route = []
    num_cities = len(distances)

    paths = list(permutations(range(2, num_cities+1)))
    #  need  helper function

    def give_len(path):
        total_len = 0
        
        for i in range(len(path)-1):
            # index for city = city num -1 
            total_len += distances[path[i] - 1][path[i + 1] -1]

        return total_len

    for path in paths:
        full_path = [1,*path, 1]
        # list unpacking
        cur_len = give_len(full_path)
        if cur_len < best_len:
            best_len = cur_len
            best_route = full_path

    return best_len, best_route

    # model solution

    """
    import itertools

def find_route(distances):
    min_length = -1
    best_route = []

    for route in itertools.permutations(range(1, len(distances))):
        length = 0
        prev = 0

        for city in route:
            length += distances[prev][city]
            prev = city
        length += distances[prev][0]

        if min_length == -1 or length < min_length:
            min_length = length
            best_route = [1] + list(city + 1 for city in route) + [1]

    return min_length, best_route
    """

if __name__ == "__main__":
    distances = [[0, 2, 2, 1, 8],
                 [2, 0, 9, 1, 2],
                 [2, 9, 0, 8, 3],
                 [1, 1, 8, 0, 3],
                 [8, 2, 3, 3, 0]]

    length, route = find_route(distances)
    print(length) # 9
    print(route) # [1, 3, 5, 2, 4, 1]

    distances = [[0, 7, 5, 9, 6, 3, 1, 3],
                 [7, 0, 3, 2, 3, 3, 7, 8],
                 [5, 3, 0, 4, 2, 7, 7, 1],
                 [9, 2, 4, 0, 2, 3, 2, 4],
                 [6, 3, 2, 2, 0, 9, 5, 9],
                 [3, 3, 7, 3, 9, 0, 4, 5],
                 [1, 7, 7, 2, 5, 4, 0, 7],
                 [3, 8, 1, 4, 9, 5, 7, 0]]

    length, route = find_route(distances)
    print(length) # 18
    print(route) # [1, 7, 4, 6, 2, 5, 3, 8, 1]