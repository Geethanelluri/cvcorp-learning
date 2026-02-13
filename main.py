1
r=[[1,2],[3,4],[5,6]]
print(list(map(lambda y: list(map(lambda x: x+5,y)),r)))
2
d={"apple":100,"banana":40,"cherry":150}
keys=d.keys()
print(list(filter(lambda x:d[x]>50,keys)))
3
from functools import reduce
l=[30,40.16,150,54,67,78]
print(int(reduce(lambda x,y:x if x>y else y,l)))
4
text="Geetha"
print(map(lambda x: ord(x),text))
5
s="Pavani is watching movies"
vowels="aeiouAeIOU"
print("".join(filter(lambda x:x not in vowels,s)))
6
l=['p','y','t','h','o','n']
print(reduce(lambda x,y:x+y,l))
7
p=[10,350,10,350,20]
print(list(map(lambda x:id(x),p)))
8
l=[5,10,15,20,25,30]
print(reduce(lambda x,y:x+y,filter(lambda x: x%5==0,map(lambda x:x**2,l))))