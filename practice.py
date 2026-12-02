(x, y) = (0, 0)

while True:
    command = input("Next Command:")

    if command in ("MOVE", "REPORT","FINISH"):
        if command == "MOVE":
            x += 1
        if command == "REPORT":
            print(x,y)
        if command =="FINISH":
            break
    else:
        print("Invalid Input")
