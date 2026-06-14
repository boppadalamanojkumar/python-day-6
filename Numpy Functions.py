#NumPy Functions --> concatenate, stack, split, repeate, title, aggregate, cum


#--------concatenation--------
#it is the process of combining two or more sequences into a single sequence

import numpy as np
a=np.array([1,2])
b=np.array([3,4])
com=np.concatenate((a,b))
print(com)                              #Output: [1 2 3 4]




#-------Stack-------(stack, axis=0, axis=1, vstack, hstack)
#it is Combines arrays by adding rows or columns
import numpy as np
a=np.array([[1,2], [3,4]])
b=np.array([[5,6], [7,8]])

print(np.stack((a,b)))             #By default, axis=0, so the arrays are stacked row-wise. Output: [[[1 2]
                                                                                              #       [3 4]]
                                                                                              #      [[5 6]
                                                                                              #       [7 8]]]

print(np.stack((a,b),axis=0))      #axis=0-->stacks the arrays row-wise                     Output: [[[1 2]
                                                                                              #       [3 4]]
                                                                                              #      [[5 6]
                                                                                              #       [7 8]]]

print(np.stack((a,b),axis=1))      #axis=1-->stacks the arrays column-wise                  Output: [[[1 2]
                                                                                              #       [5 6]]
                                                                                              #      [[3 4]
                                                                                              #       [7 8]]]

print(np.vstack((a,b)))            #arrays vertically (row-wise),increasing the number of rows.Output: [[1 2]
                                                                                              #         [3 4]
                                                                                              #         [5 6]
                                                                                              #         [7 8]]
print(np.hstack((a,b)))            #arrays horizontally (column-wise), increasing the number of columns. Output:[[1 2 5 6]
                                                                                              #                  [3 4 7 8]]



#-------spliting----------
#it is the process of dividing a NumPy array into multiple smaller arrays.
import numpy as np
a=np.array([[1,2],
            [3,4],
            [5,6],
            [7,8]])
print(np.split(a,2))            #Output: [array([[1, 2],
                                #                [3, 4]]), array([[5, 6],
                                #                [7, 8]]
                                
print(np.vsplit(a,2))           #Splits the array row-wise.[array([[1, 2],
                                                  #                [3, 4]]), array([[5, 6],
                                                  #                [7, 8]]

print(np.hsplit(a,2))           #Splits the array column wise Output: [array([[1],
                                                                    #         [3],
                                                                    #         [5],
                                                                    #         [7]]), array([[2],
                                                                    #         [4],
                                                                    #         [6],
                                                                    #         [8]])]



#-------Repeating-------------
#it is duplicating the elements of an array a specified number of times.
import numpy as np
a=np.array([1,2,3,4])
print(np.repeat(a,3))            #Output: [1 1 1 2 2 2 3 3 3 4 4 4]


#-------Title------------------
#it is repeating the whole array
import numpy as np
a=np.array([1,2,3,4])
print(np.tile(a,3))              #Output: [1 2 3 4 1 2 3 4 1 2 3 4]


#------Aggregate---------------
#it is the process of summarizing multiple values into a single value using functions such as sum(), mean(), max(), and min()
import numpy as np
a=np.array([1,2,3])
print(np.sum(a))                #Output : 6
print(np.mean(a))               #Output : 2.0
print(np.max(a))                #Output : 3
print(np.min(a))                #Output : 1
print(np.std(a))                #Output : 0.81649658
print(np.median(a))             #Output : 2.0



#------matrix--sum----
import numpy as np
matrix=np.array([[1,2,3],
                 [4,5,6]])
print(np.sum(matrix))            #total sum : 21
print(np.sum(matrix, axis=0))    #sum in row wise : [5 7 9]
print(np.sum(matrix, axis=1))    #sum in column wise : [ 6 15]



#-------cumulative functions------
#cumulative functions are np.cumsum() for cumulative sum and np.cumprod() for cumulative product.
import numpy as np
a=np.array([1,2,3])
print(np.cumsum(a))             #1, 1+2=3, 3+3=6  Output : [1 3 6]
print(np.cumprod(a))            #1, 1*2=2, 2*3=6  Output : [1 2 6]
