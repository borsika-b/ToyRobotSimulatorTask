(x, y) = (0, 0)

while True:
    command = input("Next Command:")

    if command in ("MOVE", "REPORT","FINISH"):
        if command == "MOVE":
            if x < 5:
                x += 1
            elif x == 5 :
                print ("Invalid input: the robot cannot move any further")
        if command == "REPORT":
            print(x,y)
        if command =="FINISH":
            break
    else:
        print("Invalid Input")
