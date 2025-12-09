def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()


def calc_distance(location1, location2):
    import math
    return math.sqrt(
        (location1[0] - location2[0])**2 + 
        (location1[1] - location2[1])**2 + 
        (location1[2] - location2[2])**2
        )

def first():
    lines = get_lines()
    # DSU using Euclidean distance
    positions = []
    for line in lines:
        positions.append(tuple(map(int, line.strip().split(","))))

    distances = []
    for i, start in enumerate(positions):
        for j, end in enumerate(positions[i+1:]):
            distances.append((calc_distance(start, end), i, i+j+1))
        
    distances = sorted(distances)

    # DSU
    parent = [i for i in range(len(positions))] # make_set
    size = [1 for _ in range(len(positions))] # union by size

    def find_parent(i):

        # path compression
        if parent[i] != i:
            parent[i] = find_parent(parent[i])
            return parent[i]
        else:
            return i

    def make_union(i, j):
        pi = find_parent(i)
        pj = find_parent(j)

        if pi == pj:
            return

        x = pi # larger one
        y = pj
        if size[x] < size[y]:
            y, x = x, y

        parent[y] = x
        size[x] += size[y]
        size[y] = 0


    for distance in distances[:1000]:
        _, i, j = distance
        make_union(i, j)

    s_sizes = sorted(size, reverse = True)

    total = 1
    for size in s_sizes[:3]:
        if size:
            total *= size
    
    print(total)


# Kruskal's algorithm pretty much

def second():
    lines = get_lines()
    # DSU using Euclidean distance
    positions = []
    for line in lines:
        positions.append(tuple(map(int, line.strip().split(","))))

    distances = []
    for i, start in enumerate(positions):
        for j, end in enumerate(positions[i+1:]):
            distances.append((calc_distance(start, end), i, i+j+1))
        
    distances = sorted(distances)

    # DSU
    parent = [i for i in range(len(positions))] # make_set
    size = [1 for _ in range(len(positions))] # union by size

    def find_parent(i):

        # path compression
        if parent[i] != i:
            parent[i] = find_parent(parent[i])
            return parent[i]
        else:
            return i

    def make_union(i, j):
        pi = find_parent(i)
        pj = find_parent(j)

        if pi == pj:
            return

        x = pi # larger one
        y = pj
        if size[x] < size[y]:
            y, x = x, y

        parent[y] = x
        size[x] += size[y]
        size[y] = 0

        return size[x] == len(positions)


    idx = 0
    while True:
        _, i, j = distances[idx]
        if make_union(i, j):
            print(positions[i][0] * positions[j][0])
            break
        idx+=1


if __name__ == "__main__":
    first()
    second()