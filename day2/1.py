f = open("input.txt", "r")

program = f.readline()
waypoints = ["r", "o", "y", "g", "b", "v"]

distance = 0
totalDistance = 0
index = 1


for i in program:
    while True:
        if(index > 5):
            index = 0
        distance += 1
        currentWaypoint = waypoints[index]

        if i == currentWaypoint:
            totalDistance += distance
            distance = 0
            index += 1
            break
        else:
            index += 1

print(totalDistance)



