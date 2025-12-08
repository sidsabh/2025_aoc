def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()

def first():
    lines = get_lines()
    
    state = [False for _ in range(len(lines[0]))]
    state[lines[0].index("S")] = True

    splits = 0
    for line in lines[1:]:
        next_state = state
        
        for i, symbol in enumerate(line):
            if symbol == "^" and state[i]:
                if i-1 >= 0:
                    next_state[i-1] = True
                if i+1 < len(line):
                    next_state[i+1] = True
                next_state[i] = False
                splits += 1
        
        state = next_state
    
    print(splits)

def second():
    lines = get_lines()
    lines = [line.strip() for line in lines]
    
    state = [0 for _ in range(len(lines[0]))]
    state[lines[0].index("S")] = 1
    
    for line in lines[1:]:
        next_state = state
        
        for i, symbol in enumerate(line):
            if symbol == "^" and state[i]:
                if i-1 >= 0:
                    next_state[i-1] += state[i]
                if i+1 < len(line):
                    next_state[i+1] += state[i]
                next_state[i] = 0
        
        state = next_state
    
    print(sum(state))



if __name__ == "__main__":
    first()
    second()