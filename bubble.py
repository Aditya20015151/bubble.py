n = int (input("Enter the number of elements in the list:"))
list = []
for i in range(n):
    x = int(input("Enter the no" +str(i+1)+":"))
    list.append(x)

print(list)
x=len(list)

for i in range(x):
    
    for j in range(0,x-i-1):
        if list[j]>list[j+1]:
            list[j],list[j+1]=list[j+1],list[j]

print(list)

Top5=[]
for i in range(-1,-6,-1):
    Top5.append(list[i])

print("Top 5 elements are:",Top5)
