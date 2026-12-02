(x, y, f) = (0, 0, "East")
direction = ["North", "East", "South", "West"]

while True:
    command = input("Next Command:")

    if command in ("MOVE", "RIGHT", "REPORT","FINISH"):
        if command == "MOVE":
            if x < 5:
                x += 1
            elif x == 5 :
                print ("Invalid input: the robot cannot move any further")
        if command == "RIGHT":
            #f = (direction.index(f) + 1)
            f = direction[(direction.index(f) + 1) % len(direction)]
        if command == "REPORT":
            print(x,y,f)
        if command =="FINISH":
            break
    else:
        print("Invalid Input")
