def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()

def first():
    lines = get_lines()
    adj_list = {}

    for line in lines:
        split = line.split(":")
        source = split[0]
        lst = split[1].strip().split(" ")
        adj_list[source] = lst

    # dag, so dfs with no visited
    stack = ["you"]
    ctr = 0
    while stack:
        curr = stack.pop()
        
        for neigh in adj_list[curr]:
            if neigh == "out":
                ctr += 1
            else:
                stack.append(neigh)

    print(ctr)

def second():
    lines = get_lines()
    adj_list = {}

    for line in lines:
        split = line.split(":")
        source = split[0]
        lst = split[1].strip().split(" ")
        adj_list[source] = lst


    from functools import lru_cache
    @lru_cache
    def num_paths(src, dst):
        if src == dst:
            return 1
        total = sum([num_paths(neigh, dst) for neigh in adj_list.get(src, []) if neigh != "out" or neigh == dst])
        return total

    svr_fft = num_paths("svr", "fft")
    fft_dac = num_paths("fft", "dac")
    dac_out = num_paths("dac", "out")

    svr_dac = num_paths("svr", "dac")
    dac_fft = num_paths("dac", "fft")
    fft_out = num_paths("fft", "out")

    print(svr_fft*fft_dac*dac_out + svr_dac*dac_fft*fft_out)



if __name__ == "__main__":
    # first()
    second()