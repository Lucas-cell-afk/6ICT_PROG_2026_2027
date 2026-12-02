lijst_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9] 

lijst_2 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Tip: stel lijst_3 op zoals lijst_2 (over meerdere regels).
lijst_3 = [ 
    1, 
    2, 
    [3, 4], 
    5, 
    6, 
    [7, 8, 9] 
]

# Tip: iedere [ betekent een nieuwe sprong!
lijst_4 = [ [1, 2, 3, [4, 5, 6, [7, 8, 9] ] ] ]

#print(f"{lijst_1[0]}")
#print(f"{lijst_1[3]}")
#print(f"{lijst_1[6]}")

#print(f"{lijst_2[0][0]}")
#print(f"{lijst_2[1][1]}")
#print(f"{lijst_2[2][1]}")

#print(f"{lijst_3[1]}")
#print(f"{lijst_3[2][1]}")
#print(f"{lijst_3[5][2]}")

print(f"{lijst_4[0][0]}")
print(f"{lijst_4[0][3][1]}")
print(f"{lijst_4[0][3][3][2]}")



