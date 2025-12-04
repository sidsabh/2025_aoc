def first():
    with open("01.txt") as f:
        lines = f.readlines()

    location = 50
    times = 0

    for line in lines:
        direction = line[0]
        magntiude = int(line[1:])

        if direction == "R":
            location = (location + magntiude) % 100
        else:
            location = (location - magntiude) % 100

        if location == 0:
            times += 1

    print(times)

def second():
    with open("01.txt") as f:
        lines = f.readlines()

    location = 50
    times = 0

    for line in lines:
        direction = line[0]
        magntiude = int(line[1:])
        times += magntiude // 100
        magntiude = magntiude % 100

        wasZero = location == 0
        
        if direction == "R":
            location = location + magntiude
            if not wasZero and location >= 100:
                times += 1
            location = location % 100
            
        else:
            location = location - magntiude
            if not wasZero and location <= 0:
                times += 1
            location = location % 100

        
    print(times)


if __name__ == "__main__":
    first()
    second()