def first():
    with open("05.txt") as f:
        lines = f.readlines()

    processing = True
    ranges = []
    fresh = 0

    for line in lines:
        if line == "\n":
            processing = False
            continue

        if processing:
            s = line.strip().split("-")
            range = (int(s[0]), int(s[1]))
            ranges.append(range)

        else:
            id = int(line)
            for (r_start, r_end) in ranges:
                if r_start <= id <= r_end:
                    fresh +=1 
                    break


    print(fresh)


def second():
    with open("05.txt") as f:
        lines = f.readlines()
    
    # fmap!
    ranges = sorted([tuple(map(int, line.strip().split("-"))) for line in lines[:lines.index("\n")]])

    total = 0
    (current_start, current_end) = ranges[0]

    for (start, end) in ranges[1:]:
        if start <= current_end:
            current_end = max(current_end, end)
        else:
            total += current_end-current_start+1
            current_start, current_end = start, end
        
    total += current_end-current_start+1
    print(total)


if __name__ == "__main__":
    first()
    second()