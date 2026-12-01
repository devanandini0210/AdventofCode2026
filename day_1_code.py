from collections import Counter

with open("input/Day1.txt", 'r') as file_data:
    data = file_data.read().split()

count = {}
duplicate = []

for id in range(len(data)):
    c= 0
    
    if data[id] in duplicate:
        continue

    else:
        for i in range(id, len(data)):
            if data[i] == data[id]:
                c+=1
        count.update({data[id]:c})
        duplicate.append(data[id])

ranked = Counter(count).most_common()
gizmos = int(ranked[0][0])
contraptions = int(ranked[1][0])
apparatuses = int(ranked[2][0])

print(gizmos*contraptions*apparatuses)

least_common_keys = [int(key) for key, _ in ranked[-3:][::-1]]

thingama = 1

for value in least_common_keys:
    thingama *= value

print(thingama)