def first():
    with open("03.txt") as f:
        lines = f.readlines()

    total = 0
    for line in lines:
        # for x in range(len(line)-1):
        #     for y in range(x+1, len(line)):
        #         best = max(best, int(line[x]+line[y]))
        # total += best

        line = [int(c) for c in line.strip()]
        jx = line[-2]
        jy = line[-1]
        best_remain = jy

        for jolt in line[:-2][::-1]:
            if jolt >= jx:
                jx = jolt
                jy = best_remain
            best_remain = max(jx, best_remain)

        total += 10*jx +jy

    print(total)

def second():
    with open("03.txt") as f:
        lines = f.readlines()

    total = 0
    def search():
        nonlocal total
        for line in lines:
            line = [int(c) for c in line.strip()]

            your_limit = 0
            for i in range(11, -1, -1):
                my_slice = line[your_limit:len(line)-i]
                val = max(my_slice)
                your_limit = your_limit + my_slice.index(val) + 1
                total += val*10**i

    
    def stack():
        nonlocal total
        for line in lines:
            line = [int(c) for c in line.strip()]

            stack = []

            for i, jolt in enumerate(line):

                if len(stack) + (len(line) - i) == 12:
                    stack += line[i:]
                    break

                while stack and stack[-1] < jolt and len(stack) + (len(line) - i) > 12:
                    stack.pop()

                if len(stack) < 12:
                    stack.append(jolt)

            for i, elem in enumerate(stack[::-1]):
                total += 10**i * elem


    def nlogk():
        nonlocal total
        for ln, line in enumerate(lines):
            line = [int(c) for c in line.strip()]

            current = [0 for _ in range(12)]
            last_added = 0

            for i, jolt in enumerate(line):

                def bs(arr, val, start, end):
                    # find the find index i st. arr[i] > val
                    # arr[start:end+1] is monotonically decreasing
                    l, r = start, end

                    while l < r:
                        m = (r - l)/2 + l
                        m = int(m)

                        if val > arr[m]:
                            r = m
                        elif val <= arr[m]:
                            l = m + 1

                    return r

                spot_to_add = bs(current + [0], val=jolt, start=max(0, 12 - (len(line) - i)), end=last_added+1)

                if spot_to_add != 12:
                    current[spot_to_add] = jolt
                
                last_added = min(spot_to_add, 11)

            for i, elem in enumerate(current[::-1]):
                total += 10**i * elem



    # search()
    # stack()
    nlogk()
    print(total)


if __name__ == "__main__":
    first()
    second()