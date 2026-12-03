with open ('input.txt','r') as file:
    grid = [list(line.strip()) for line in file]
#print(grid)

#rules: 
# for something to be a square, all 4 sides must be equal
# no matter the size of the grid, we can start from the top left, top right, bottom left, bottom right
# we can work our way inside until we have a case similar to the following -> 2x2
#                     ##
#                     ##
# 3 directions we need to go when finding a hashtag
# right, down, and diagonal -> in the case of 2x2 (x+1, y), (x,y-1), (x+1, y-1) 
#                     ##
#                     ##
#starting from the top right we can follow these rules and loop through the txt file only 1 time

#this is a 2 dimensional problem needing x and y
rows = len(grid)
cols = len(grid[0])
squares = 0
for row in range(rows):
    #print(row)
    
    for j in range(cols):
        start_tree = ()
        
        for col in range(j,cols):
            if not start_tree and grid[row][j]=='#': #no tree found yet
                start_tree=(row,j)
                #print(start_tree)
                #print(start_tree,col)
                continue
            #print(col,j)
            if start_tree:
                if grid[row][col]=="#": # we found second #!
                    print(start_tree,col)
                    col_dist = col-start_tree[1]
                    second_tree = (row,col)
                    
                    if not (0<=start_tree[0]+col_dist<rows or 0 <=row+col_dist<rows):
                        continue
                    
                    if grid[start_tree[0]+col_dist][start_tree[1]]=='#' and grid[row+col_dist][col]=='#': #check 2 other direction once we find second '#' for perfect square, grid[row+dist][old col] of first '#' and grid[row+dist][col]
                        #print(grid[start_tree[0]+col_dist][start_tree[1]])
                        #print(grid[row+col_dist][col])
                        
                        print(start_tree)
                        print(col,j)
                        print(row,col)
                        print(start_tree[0]+col_dist, start_tree[1])
                        print(row+col_dist,col)
                        squares+=1
                    
    
                
                
print(squares)