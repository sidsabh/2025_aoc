def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()

def first():
    lines = get_lines()

def second():
    lines = get_lines()

if __name__ == "__main__":
    first()
    second()