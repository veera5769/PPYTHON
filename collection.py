
from collections import Counter
b=["apple","oranges","sai","sai","sai","apple","oranges","banana"]
a=Counter(  b)
print(a)
a.most_common(2)
print(a.most_common(3))  