f = open("input.txt", "r")

theProgram = f.readline()
waypoints = ["r", "o", "y", "g", "b", "v"]


def solver(program):
    distance = 0
    totalDistance = 0
    index = 1

    for i in program:
        while True:
            if(index > len(waypoints) - 1):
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

dicts = {}

for i in theProgram:
    if i not in dicts:
        dicts[i] = 1
    else:
        dicts[i] += 1

print(dicts)

index = 0

newProgram = ""

for i in range(0, len(waypoints)):
    if waypoints[index] == "y":
        index -= 1
        continue

    currentLetter = dicts[waypoints[index]]
    
    for waypoint in range(0, currentLetter):
        newProgram += waypoints[index]

    index -= 1

    if index == -1:
        index = 5



solver(newProgram)



        