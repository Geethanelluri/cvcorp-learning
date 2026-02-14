#set-2
#1.
a=[1,2,3,4]
b=[10,20,30,40]
print(list(map(lambda x,y:x+y,a,b)))

a=[1,2,3]
b=[10,20,30,40]
print(list(map(lambda x,y:x+y,a,b)))

#2
nums=[12,15,7,18,20,21,25]
print(list(filter(lambda x:(x%3==0 or x%5==0)is not (x!=3 and x!=5),nums)))

#3
from functools import reduce
nums=[1,2,3,4]
print(reduce(lambda x,y:x+y,nums,10))




#4
nums=[[1,2],[3,4],[5,6]]
result=list(map(lambda x: a.append(10),nums))
print("Result:", result)
print("Nums:",nums)
ans: result=[None,None,None]
nums=[[1,2],[3,4],[5,6]]
