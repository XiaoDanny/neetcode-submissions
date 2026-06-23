class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        seen = set()

        res = 0 

 

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    cur = 4
                    for dr, dc in directions:
                        nr, nc = dr + r, dc + c
                        if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                            cur -= 1
                    res += cur
       
        return res 


    [1,1,0,0]
    [1,0,0,0]
    [1,1,1,0]
    [0,0,1,1]


        # ROWS, COLS = len(grid), len(grid[0])
        # directions = [()]
        # seen = set()

        # res = 0 

 

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == 1:
        #             res += 2
       
        # return res + 2
