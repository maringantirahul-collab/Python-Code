a={0,1,13,9,34,"Sample Text",True}
a.add(87)
print(a)
a.remove(13)
print(a)
a.discard(34)
print(a)

#Length of the set
print(len(a))

#clear the set
a.clear()
print(a)
#Union of sets

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

z = x.union(y)

print(z)

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

intersect = x.intersection(y)
print(intersect)
#Difference
d={9,4,9,2,5,"Text", True}
e={3,6,4,8,1,"Sample",False}
Diff=d.difference(e)
print(Diff)
#Max and Min
num={1,7,8,9,3,4,6}
maximum=max(num)
minimum=min(num)
print(maximum)
print(minimum)
#sum of set
w={2,9,3,14,7,9}
sum=sum(w)
print(sum)
