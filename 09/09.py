def get_lines():
    filename = __file__.replace(".py", ".txt")
    with open(filename) as f:
       return f.readlines()

def first():
    lines = get_lines()

    points = [tuple(map(int, line.split(","))) for line in lines]

    best_area = 0
    for i, point in enumerate(points):
        for j, o_point in enumerate(points[i+1:]):
            this_area = (abs(point[0] - o_point[0])+1)*(abs(point[1] - o_point[1])+1)
            best_area = max(best_area, this_area)

    print(best_area)

# import collections
# def check_points(points):

#     xs = collections.defaultdict(int)
#     ys = collections.defaultdict(int)
#     for (x, y) in points:
#         xs[x] +=1
#         ys[y] +=1

#     print("x")
#     for x in xs.keys():
#         if xs[x] != 2:
#             print(x)
    
#     print("y")
#     for y in ys.keys():
#         if ys[y] != 2:
#             print(y)


# def second():
#     lines = get_lines()
#     points = [tuple(map(int, line.split(","))) for line in lines]
#     # check_points(points)

#     # when you take two opposite corners of a rectangle
#     # you need to check properties of those corners
#         # we basically need to ensure the paths respect the edges

#         # tl, br:
#         # *    
#         #     *

#         # bl, tr:
#         #     *
#         # *

#         # all rectangles can be defined by two points as such

#         # there are two paths to connect the points
#         # each path defines two edges
#         # the pivots should not violate the edges


#     def add_one(i):
#         return (i+1) % len(points)

#     def case1(br, tl):
#         # [br, tl] path pivots
#         # bottom horizontal: for all p between br and tl s.t. p.x > tl.x (p right of tl), we need p.y > br.y (p should be below br)
#             #  skip p if p.last = br
#         # left vertical: for all p between br and tl s.t. p.y < br.y (p above br), we need p.x < tl.x (p should be left of tl)
#             #  skip p if p.next = tl

#         (br_x, br_y) = points[br]
#         (tl_x, tl_y) = points[tl]
        
#         # path br->tl
#         p = add_one(br)
#         while p != tl:
#             (p_x, p_y) = points[p]
            
#             if p_x > br_x or p_y > tl_y:
#                 p = add_one(p)
#                 continue

#             if p != add_one(br) and (p_x > tl_x):
#                 if p_y == br_y and not points[add_one(p)][0] <= tl_x:
#                     return False
#                 elif p_y < br_y:
#                     return False
            
#             if add_one(p) != tl and (p_y < br_y):
#                 if not (p_x < tl_x):
#                     return False

#             p = add_one(p)
        
#         # [tl, br] path pivots
#         # top horizontal: for all p between tl and br s.t.. p.x < br.x (p left of br), we need p.y < tl.y (p should be above tl)
#             # skip p if p.last = tl
#         # right vertical: for all p between tl and br s.t. p.y > tl.y (p below tl), we need p.x > br.x (p should be right of br)
#             # skip p if p.next = br
#         p = add_one(tl)
#         while p != br:
#             (p_x, p_y) = points[p]

#             if p_x < tl_x or p_y > br_y:
#                 p = add_one(p)
#                 continue

#             if p != add_one(tl) and p_x < br_x:
#                 if p_y == tl_y and not points[add_one(p)][0] >= br_x:
#                     return False
#                 elif p_y > tl_y:
#                     return False
                
#             if add_one(p) != br and p_y > tl_y:
#                 if not (p_x > br_x):
#                     return False
            
#             p = add_one(p)

#         return True 

#     def case2(bl, tr):
#         (bl_x, bl_y) = points[bl]
#         (tr_x, tr_y) = points[tr]

#         # [bl, tr] path pivots:
#         # left vertical: for all p between bl and tr s.t. p.y > tr.y (p below of tr), we need p.x < bl.x (p should be left of bl)
#             # skip p if p.last = bl
#         # top horizontal: for all p between bl and tr s.t. p.x > bl.x (p right of bl), we need p.y < tr.y (p should be above tr)
#             # skip p if p.next = tr

#         p = add_one(bl)
#         while p != tr:
#             (p_x, p_y) = points[p]

#             if p_x > tr_x or p_y > bl_y:
#                 p = add_one(p)
#                 continue

#             if p != add_one(bl) and (p_y > tr_y):
#                 if p_x == bl_x and not points[add_one(p)][1] <= tr_y:
#                     return False
#                 elif p_x > bl_x:
#                     return False
            
#             if add_one(p) != tr and (p_x > bl_x):
#                 if not (p_y < tr_y):
#                     return False

#             p = add_one(p)

#         # [tr, bl] path pivots:
#         # right vertical: for all p between tr and bl s.t. p.y < bl.y (p above bl), we need p.x > tr.x (p should be right of tr)
#             # skip p if p.last = tl
#         # bottom horizontal: for all p between tr and bl s.t. p.x < tr.x (p left of tr), we need p.y > bl.y (p should be below bl)
#             # skip p if p.next = bl 
        
#         p = add_one(tr)
#         while p != bl:
#             (p_x, p_y) = points[p]

#             if p_y < tr_y or p_x > bl_x:
#                 p = add_one(p)
#                 continue
        
#             if p != add_one(tr) and (p_y < bl_y):
#                 if p_x == tr_x and not points[add_one(p)][1] >= bl_y:
#                     return False
#                 elif p_x < tr_x:
#                     return False
            
#             if add_one(p) != bl and (p_x < tr_x):
#                 if not (p_y > bl_y):
#                     return False

#             p = add_one(p)

#         return True 

#     def valid(i, j):
        
#         # determine what case this is
#         (i_x, i_y) = points[i]
#         (j_x, j_y) = points[j]

#         if i_x >= j_x and i_y >= j_y:
#             return case1(i, j)
#         elif j_x >= i_x and j_y >= i_y:
#             return case1(j, i)
#         elif j_x < i_x:
#             assert i_y < j_y
#             return case2(j, i)
#         elif j_x > i_x:
#             assert i_y > j_y
#             return case2(i, j)
#         else:
#             assert False

#     best_area = 0
#     for i, point in enumerate(points):
#         for j, o_point in enumerate(points[i+1:]):
#             # check if valid
#             if not valid(i, j+i+1):
#                 continue

#             this_area = (abs(point[0] - o_point[0])+1)*(abs(point[1] - o_point[1])+1)
#             best_area = max(best_area, this_area)

#     print(best_area)


def second():
    lines = get_lines()

    # naive:
    # create a 2d graph
    # color in all red tiles
    # color in all green tiles
    # flood fill
    # check every rectangle from part1 and see if its area only consists of colored
    # can even use the same 2D preprocessing sum trick...
    # O(d1*d2 + n)
    # for O(n^2), we want n <= 7500
    # in this case, n == 100,000
    # issue: graph too large log2(97735*50097*4) = 16 GB

    # soln: coordinate compression!!

    og_points = [tuple(map(int, line.split(","))) for line in lines]
    xs = sorted(set([point[0] for point in og_points]))
    ys = sorted(set([point[1] for point in og_points]))
    map_x = dict(zip(xs, list(range(1, len(xs)+1))))
    map_y = dict(zip(ys, list(range(1, len(ys)+1))))
    unmap_x = dict(zip(list(range(1,len(xs)+1)), xs))
    unmap_y = dict(zip(list(range(1, len(ys)+1)), ys))

    points = [(map_x[x], map_y[y]) for (x,y) in og_points]

    rows = len(ys) + 3
    cols = len(xs) + 3
    grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # initial grid
    i = 0
    do = True
    while do or points[i] != points[0]:
        do = False
        start = points[i]
        i = (i + 1) % len(points)
        end = points[i]

        # connect start to end
        if start[0] == end[0]:
            d = 1 if start[1] < end[1] else -1
            for j in range(start[1], end[1] + d, d):
                grid[start[0]][j] = 1
        else:
            d = 1 if start[0] < end[0] else -1
            for j in range(start[0], end[0] + d, d):
                grid[j][start[1]] = 1
        
    # floodfill
    # start with a pivot
    #  1 | 2
    # -------
    #  3 | 4
    
    (start_x, start_y) = points[1]
    left = points[0][0] <= start_x <= points[1][0]
    down = points[0][1] <= start_y <= points[1][1]
    (start_x, start_y) = (start_x + (-1 if left else 1), start_y + (1 if down else -1))

    stack = [(start_x, start_y)]
    # for i in range(0, 15, 1):
    #     for j in range(0, 15, 1):
    #         print(grid[(j, i)], end="")
    #     print()


    # flood fill bfs where grid acts as visited
    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)] # DRLU
    while stack:
        (curr_x, curr_y) = stack.pop()

        for (x_d, y_d) in directions:
            new_x, new_y = curr_x + x_d, curr_y + y_d
            if new_x >= cols or new_y >= rows:
                continue

            if grid[new_x][new_y]:
                continue

            stack.append((new_x, new_y))
            grid[new_x][new_y] = 1
        

    # for row in grid:
    #     print(row)

    # prefix sum
    for i in range(1, rows):
        for j in range(1, cols):
            grid[i][j] += grid[i-1][j] + grid[i][j-1] - grid[i-1][j-1]

    best_area = 0
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            i_x, i_y = points[i]
            j_x, j_y = points[j]

            expected_area = (1+abs(i_x - j_x)) * (1+abs(i_y - j_y))

            if i_x >= j_x and i_y >= j_y:
                vertex_br = (i_x, i_y)
                vertex_tl = (j_x, j_y)
            elif j_x >= i_x and j_y >= i_y:
                vertex_br = (j_x, j_y)
                vertex_tl = (i_x, i_y)
            elif j_x < i_x:
                assert i_y < j_y
                vertex_br = (i_x, j_y)
                vertex_tl = (j_x, i_y)
            elif j_x > i_x:
                assert i_y > j_y
                vertex_br = (j_x, i_y)
                vertex_tl = (i_x, j_y)
            else:
                assert False
            
            br = vertex_br
            bl = (vertex_tl[0] - 1, vertex_br[1]) 
            tr = (vertex_br[0], vertex_tl[1] - 1)
            tl = (vertex_tl[0]-1, vertex_tl[1]-1)

            calc_area = grid[br[0]][br[1]] - grid[bl[0]][bl[1]] - grid[tr[0]][tr[1]] + grid[tl[0]][tl[1]]
            
            if calc_area == expected_area:
                real_i = (unmap_x[i_x], unmap_y[i_y])
                real_j = (unmap_x[j_x], unmap_y[j_y])
                curr_area = (1+abs(real_i[0] - real_j[0]))*(1+abs(real_i[1]-real_j[1]))
                if curr_area > best_area:
                    best_rect = (i, j)
                    best_area = curr_area

    print(best_area)
    # print(best_rect)
            

if __name__ == "__main__":
    first()
    second()