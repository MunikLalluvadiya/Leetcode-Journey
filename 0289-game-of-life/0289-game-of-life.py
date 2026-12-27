class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        x_max = len(board)-1
        y_max = len(board[0])-1

        old_mtx = [row[:] for row in board] 

        for x in range(len(board)): 
            for y in range(len(board[x])):
                # print(x,y)
                temp = []

                if x-1 < 0 or y-1 < 0 or x-1 > x_max or y-1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x-1][y-1]) # left up crnr

                if x+1 < 0 or y+1 < 0 or x+1 > x_max or y+1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x+1][y+1]) # right down crnr

                if x-1 < 0 or y+1 < 0 or x-1 > x_max or y+1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x-1][y+1]) # right up crnr

                if x+1 < 0 or y-1 < 0 or x+1 > x_max or y-1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x+1][y-1]) # left down crnr

                if x-1 < 0 or y < 0 or x-1 > x_max or y > y_max:
                    pass
                else:
                    temp.append(old_mtx[x-1][y])   # up
                
                if x < 0 or y-1 < 0 or x > x_max or y-1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x][y-1])   # left
                
                if x+1 < 0 or y < 0 or x+1 > x_max or y > y_max:
                    pass
                else:
                    temp.append(old_mtx[x+1][y])   # bottom
                
                if x < 0 or y+1 < 0 or x > x_max or y+1 > y_max:
                    pass
                else:
                    temp.append(old_mtx[x][y+1])   # right
                

                count_one = temp.count(1)
                if count_one < 2 or 3 < count_one:
                    board[x][y] = 0
                elif count_one == 3 and board[x][y] == 0:
                    board[x][y] = 1


        
        return(board)




        