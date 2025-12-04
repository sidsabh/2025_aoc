def first():
    with open("02.txt") as f:
        line = f.readline()

    ranges = line.split(",")

    total = 0
    for r in ranges:
        start, stop = r.split("-")[0], r.split("-")[1]
        for num in range(int(start), int(stop)+1):
            num = str(num)
            if len(num) % 2:
                continue
            
            if num[:len(num)//2] == num[len(num)//2:]:
                total += int(num)

    print(total)
    

def second():
    with open("02.txt") as f:
        line = f.readline()

    ranges = line.split(",")

    total = 0
    for r in ranges:
        start, stop = r.split("-")[0], r.split("-")[1]
        for num in range(int(start), int(stop)+1):
            num = str(num)

            for i in range(1, len(num)//2 + 1):
                if len(num) % i:
                    continue


                if num[:i]*int(len(num)//i) == num:
                    total += int(num)
                    break

    print(total)

if __name__ == "__main__":
    first()
    second()