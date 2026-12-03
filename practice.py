(x, y, f) = (0, 0, "EAST")
direction = ["NORTH", "EAST", "SOUTH", "WEST"]
move = {"NORTH": (0, 1, 0),"EAST": (1, 0, 0), "SOUTH": (0, -1, 0), "WEST": (-1, 0, 0)}

while True:
    q, a, b, c = input("Where would you like the robot to start: ").split()
    if (q == "PLACE") and int(a) <= 5 and int(a) >= 0 and int(b) <= 5 and int(b) >= 0 and c in direction:
        (x, y, f) = (int(a), int(b), str(c))
        break
    else:
        print("Invalid input: please choose a starting position")


while True:
    command = input("Next Command:")

    if command in ("MOVE", "RIGHT", "LEFT", "REPORT","FINISH"):
        if command == "MOVE":
            xmod = int(x + move[f][0])
            ymod = int(y + move[f][1])

            if xmod <= 5 and xmod >= 0:
                x = xmod
            else:
                print("Invalid input: the robot cannot move any further")
            if ymod <= 5 and ymod >= 0:
                y = ymod
            else:
                print("Invalid input: the robot cannot move any further")
        if command == "RIGHT":
            #turn right
            f = direction[(direction.index(f) + 1) % len(direction)]
        if command == "LEFT":
            #turn left
            f = direction[(direction.index(f) - 1) % len(direction)]
        if command == "REPORT":
            #print output of x and y coordinates as well as the direction the robot is facing
            print(x,y,f)
        if command =="FINISH":
            break
    else:
        print("Invalid Input")
