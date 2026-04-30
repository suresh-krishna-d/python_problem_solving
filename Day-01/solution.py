data = [1,2,2,3,3,4,5,6,7,7,8,9,9,8]

count_data = {}

for num in data:
    count_data[num] = count_data.get(num,0) + 1

print('Using Dictionary --> ', count_data)

# In one line code

from collections import Counter

count_data = Counter(data)

print('Using Counter -->  ',count_data)