def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()

def process_line1(line):
    split = line.strip().split(" ")
    diagram = [ch == "#" for ch in split[0][1:-1]]
    joltages = list(map(int, split[-1][1:-1].split(",")))
    
    i = 1
    schematics = []
    while split[i][0] == "(":
        schematics.append(tuple(map(int, split[i][1:-1].split(","))))
        i+=1
    

    from itertools import combinations
    combs = []

    for i in range(1, len(schematics)+1):
        els = [list(x) for x in combinations(schematics, i)]
        combs.extend(els)

    best = float("inf")
    for comb in combs:
        initial = [False for _ in range(len(diagram))]
        for schematic in comb:
            for j in schematic:
                initial[j] = not initial[j]

        if initial == diagram:
            best = min(best, len(comb))


    return best

def first():
    lines = get_lines()

    res = 0
    for line in lines:
        res += process_line1(line)
    print(res)


# def process_line2(line):
#     split = line.strip().split(" ")
#     _diagram = [ch == "#" for ch in split[0][1:-1]]
#     joltages = tuple(map(int, split[-1][1:-1].split(",")))
    
#     i = 1
#     schematics = []
#     while split[i][0] == "(":
#         schematics.append(tuple(map(int, split[i][1:-1].split(","))))
#         i+=1
    
#     initial = tuple([0 for _ in range(len(joltages))])

#     schematics = sorted(schematics, key= lambda s : sum(s), reverse=True)
        
#     # from functools import lru_cache
#     # @lru_cache()
#     # def search(current):

#     #     if current == initial:
#     #         return 0
#     #     else:
#     #         quit = False
#     #         for val in current:
#     #             if val < 0:
#     #                 quit = True
#     #                 break
#     #         if quit:
#     #             return float("inf")


#     #     results = []
#     #     for schematic in schematics:
#     #         next = list(current)
#     #         for j in schematic:
#     #             next[j] -= 1
#     #         results.append(search(tuple(next)))
        
#     #     return 1+min(results)

  
#     # return search(joltages)

#     # binary search on the number of elements (N)
#     # then create N combinations with replacements
#     # not that bad complexity..?

#     maximum = max()
        

#     print(maximum)

# def process_line2(line):
#     split = line.strip().split(" ")
#     _diagram = [ch == "#" for ch in split[0][1:-1]]
#     joltages = tuple(map(int, split[-1][1:-1].split(",")))
    
#     i = 1
#     schematics = []
#     while split[i][0] == "(":
#         schematics.append(tuple(map(int, split[i][1:-1].split(","))))
#         i+=1
    
#     schematics = sorted(schematics, key= lambda s : sum(s), reverse=True)

#     # greedy dp with backtracking
#     initial = tuple([0 for _ in range(len(joltages))])

#     from functools import lru_cache
#     @lru_cache()
#     def search(current):

#         if current == initial:
#             return 0
#         else:
#             for val in current:
#                 if val < 0:
#                     return float("inf")
        

#         for multiplier in range(max(joltages), 1, -1):
#             for schematic in schematics:
#                 next = list(current)
#                 for j in schematic:
#                     next[j] -= multiplier
#                 x = search(tuple(next))
#                 if x != float("inf"):
#                     return multiplier+x

#         return float("inf")
  
#     return search(joltages)


def process_line2(line):
    split = line.strip().split(" ")
    _diagram = [ch == "#" for ch in split[0][1:-1]]
    joltages = list(map(int, split[-1][1:-1].split(",")))
    
    i = 1
    schematics = []
    while split[i][0] == "(":
        schematics.append(tuple(map(int, split[i][1:-1].split(","))))
        i+=1
    
    # ILP
    import numpy as np
    import scipy
    c = [1 for _ in range(len(schematics))]
    A_eq = []
    for schematic in schematics:
        ai = [0 for _ in range(len(joltages))]
        for e in schematic:
            ai[e] = 1
        A_eq.append(ai)

    
    x = scipy.optimize.linprog(
        c = np.array(c),
        b_eq = np.array(joltages),
        A_eq=np.array(A_eq).T,
        integrality=1
    )

    assert x["success"] == True
    return int(round(x["fun"]))

def second():
    lines = get_lines()

    res = 0
    for line in lines:
        res += process_line2(line)

    print(res)

if __name__ == "__main__":
    first()
    second()