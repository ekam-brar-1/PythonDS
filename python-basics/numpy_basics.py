import numpy as np
s = np.array([
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
])

print(s.sum())
#checking for rows
a = np.sum(s,axis =1)
for i in a:
    if i != 45:
        print("array is not valid")
        break
else:
    print("it is valid")
#cheking for columns
b = np.sum(s,axis =0)
for i in a:
    if i != 45:
        print("array is not valid")
        break
else:
    print("it is valid")
#checking for box
for i in range(0,9,3):
    for j in range(0,9,3):
        if np.sum(s[i:i+3, j:j+3])!=45:
            print("array is not valid")
            break
    else:
        print ("array is valid")

# Columns: [Age, Math Marks, Science Marks]
data = np.array([
    [18, 85, 78],   # Student 1
    [19, 92, 88],   # Student 2
    [17, 76, 95],   # Student 3
    [18, 65, 70],   # Student 4
    [20, 90, 85]    # Student 5
])
# get the shape
print(data.shape)
print(np.mean(data[:,0]))
print(data[:,1 ])
print(np.max(data[:,2]))
#student scored more than 90 marks
print(data[data[:,1]>90])
#increase marks by 5
data[:,1]+=5