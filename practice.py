import re
#define list of acceptable directions
direction = ["NORTH", "EAST", "SOUTH", "WEST"]
#define what movements in each direction
move = {"NORTH": (0, 1, 0), "EAST": (1, 0, 0), "SOUTH": (0, -1, 0), "WEST": (-1, 0, 0)}

while True:

    #ask for initial position for the robot to start in and split the command input based on commas or spaces in the input
    command = re.split(r"[,\s]+", input("Where would you like the robot to start:"))

    #check that the input has been split into 4 and that they are in the correct format and within bounds and place the robot in that position, otherwise print invalid input and ask again
    if len(command) == 4:
        (q, a, b, c) = command
        if (q == "PLACE") and (int(a) <= 5) and (int(a) >= 0) and (int(b) <= 5) and (int(b) >= 0) and (c in direction):
            (x, y, f) = (int(a), int(b), str(c))
            break
        else:
            print("Invalid input: please choose a starting position")
    else:
        print("Invalid input: please choose a starting position")

while True:

    #repeatedly ask for next command and split the command input based on commas or spaces in the input
    command = re.split(r"[,\s]+", input("Next Command:"))

    #if the command has one part check whether it is one of the acceptable one word commands and perform it otherwise print invalid input and ask again
    if len(command) == 1 and command in (["MOVE"], ["RIGHT"], ["LEFT"], ["REPORT"], ["FINISH"]):
        if command == ["MOVE"]:
            #modify x coordinate according to direction f
            xmod = int(x + move[f][0])
            #modify y coordinate according to direction f
            ymod = int(y + move[f][1])

            #check that new x value is within bounds otherwise print invalid output
            if xmod <= 5 and xmod >= 0:
                x = xmod
            else:
                print("Invalid input: the robot cannot move any further")
            #check that new y value is within bounds otherwise print invalid output
            if ymod <= 5 and ymod >= 0:
                y = ymod
            else:
                print("Invalid input: the robot cannot move any further")
        if command == ["RIGHT"]:
            # turn right
            f = direction[(direction.index(f) + 1) % len(direction)]
        if command == ["LEFT"]:
            # turn left
            f = direction[(direction.index(f) - 1) % len(direction)]
        if command == ["REPORT"]:
            # print output of x and y coordinates as well as the direction the robot is facing
            print(x,",", y, ",", f)

        if command == ["FINISH"]:
            #end simulation
            break

    #if the command has four parts check whether it is an acceptable place command and perform it otherwise print invalid input and ask again
    elif len(command) == 4:
        (q, a, b, c) = command
        if (q == "PLACE") and (int(a) <= 5) and (int(a) >= 0) and (int(b) <= 5) and (int(b) >= 0) and (c in direction):
            (x, y, f) = (int(a), int(b), str(c))
        else:
            print("Invalid Input")

    #if the command has any other number of parts print invalid input and ask again 
    else:
        print("Invalid Input")
