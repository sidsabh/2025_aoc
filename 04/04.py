
def process_rolls(lines):
        m = len(lines)
        n = len(lines[0])
        dp =[[0 for _ in range(n+2)] for _ in range(m+2)]

        for i in range(1, m+1):
            for j in range(1, n+1):
                dp[i][j] = int(lines[i-1][j-1] == "@")

        for i in range(m+2):
            for j in range(n+2):
                if i > 0:
                    dp[i][j] += dp[i-1][j]
                if j > 0:
                    dp[i][j] += dp[i][j-1]
                if i > 0 and j > 0:
                    dp[i][j] -= dp[i-1][j-1]


        result = 0
        lines_new = lines
        for i in range(1, m+1):
            for j in range(1, n+1):
                if lines[i-1][j-1] != "@":
                    continue
                
                total = dp[i+1][j+1]
                if i -2 > 0 and j-2 > 0:
                    total += dp[i-2][j-2]
                if i - 2 > 0:
                    total -= dp[i-2][j+1]
                if j - 2 > 0:
                    total -= dp[i+1][j-2]

                if total <= 4: # remove self
                    result += 1
                    lines_new[i-1] = lines_new[i-1][:j-1] + 'x' + lines_new[i-1][j:]


        return result, lines_new

def first():
    with open("04.txt") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    res, _ = process_rolls(lines)
    print(res)


def second():
    with open("04.txt") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]
    
    res, new_lines = process_rolls(lines)
    total = res
    while res > 0:
        res, new_lines = process_rolls(new_lines)
        total += res
    
    print(total)

if __name__ == "__main__":
    first()
    second()