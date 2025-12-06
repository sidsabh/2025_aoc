from functools import reduce

def first():
    with open("06.txt") as f:
        lines = f.readlines()

    lines = [line.strip().split() for line in lines]

    total = 0
    for problem_idx in range(len(lines[0])):
        op = lines[-1][problem_idx]
        vals = [int(lines[x][problem_idx]) for x in range(len(lines)-1)]

        total += reduce((lambda x, y: x * y) if op== "*" else (lambda x, y: x + y), vals)

    print(total)

def second():
    with open("06.txt") as f:
        lines = f.readlines()

    lines[-1] += "\n" if lines[-1][-1] != "\n" else ""
    split_indices = []
    last = 0
    
    for p in range(len(lines[0])):
        if all([(line[p] == " " or line[p] == "\n") for line in lines]):
            split_indices.append((last, p))
            last = p+1
    lines = [[line[start:end] for (start, end) in split_indices] for line in lines]

    total = 0
    for problem_idx in range(len(lines[0])):
        op = lines[-1][problem_idx].strip()

        # select problem
        terms = [lines[x][problem_idx] for x in range(len(lines)-1)]
        
        # select vals by column
        vals = ["".join([terms[i][x] for i in range(len(lines)-1)]) for x in range(len(terms[0]))]
        
        vals = list(map(int, [v.strip() for v in vals]))

        total += reduce((lambda x, y: x * y) if op== "*" else (lambda x, y: x + y), vals)

    print(total)

if __name__ == "__main__":
    first()
    second()