with open("input/Day2.txt", 'r') as file_data:
    data = file_data.read()

colours = ['r', 'o', 'y', 'g', 'b', 'v']

previous = 'r'

total_distance = 0

remaining = {colour: data.count(colour) for colour in colours}

for _ in range(len(data)) :
    
    temp_letter = ''

    distance = 0
    for x in colours:

        if remaining[x]==0:
            continue

        temp_distance = 0

        if x == previous:
            temp_distance+=6
            if temp_distance > distance:
                        distance = temp_distance
                        temp_letter = x
            continue

        idx = colours.index(previous)

        if idx == len(colours)-1 :
            idx=-1

        for l in range(idx+1, len(colours)):

            if colours[l]!=x :
                temp_distance+=1

            if colours[l]==x :
                temp_distance+=1
                break

            if colours[l]!=x and l == len(colours)-1 :
                temp_distance+=((colours.index(x))+1)

        if temp_distance > distance:
            distance = temp_distance
            temp_letter = x

    previous = temp_letter
    total_distance+=distance
    remaining[temp_letter]-=1

print(total_distance)