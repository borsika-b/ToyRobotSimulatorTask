# ToyRobotSimulatorTask

Run python ToyRobot.py in terminal 

When the simulation first starts it will ask you to choose a starting position for the robot which must be given in the valid format:

  PLACE X,Y,F /PLACE X Y F (with X and Y representing a number between 0 and 5 while F represents a direcrtion NORTH, EAST, SOUTH, WEST)
  
if you do not give a valid place command in this format the simulation will keep asking for one before moving on 

After this you will be repeatedly asked for a command to be entered, until you choose to finish the simulation. Acceptable commands include:

- PLACE X,Y,F /PLACE X Y F (with X and Y representing a number between 0 and 5 while F represents a direcrtion NORTH, EAST, SOUTH, WEST)
- MOVE
- RIGHT
- LEFT 
- REPORT
- FINISH

I chose to add a finish command, which will be the only command that ends the simulation. If you enter an command that is not valid the simulation will print "Invalid Input" and ask again for a command without changing the position of the robot. I found this to be the very useful when testing the simulation as you can keep testing different commands without ending the simulation, and still end the simulation whenever you would like independently of the commands previously given. 
