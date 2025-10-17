'''
--------------------
Noughts and crosses
--------------------

'''
#creating all variables needed
Player_Y_Wins = 0
Player_X_Wins = 0
r1 = None
r2 = None
r3 = None

#making the grid
grid = [[" "," "," "],[" "," "," "],[" "," "," "]]
# function to display grid
def displayGrid(grid):
  print("| " + grid[0][0] + " | " + grid[0][1] + " | " + grid[0][2] + " |")
  print("-------------")
  print("| " + grid[1][0] + " | " + grid[1][1] + " | " + grid[1][2] + " |")
  print("-------------")
  print("| " + grid[2][0] + " | " + grid[2][1] + " | " + grid[2][2] + " |")
  # function to check for wins
def checkGrid(grid):
   #Checking the first row...
   if grid[0][0]=="X" and grid[0][1]=="X" and grid[0][2]=="X":
        print("Three X's in a row.")
        print("Player X wins")
        global Player_X_Wins
        Player_X_Wins += 1
        exit()
   elif grid[0][0]=="O" and grid[0][1]=="O" and grid[0][2]=="O":
        print("Three O's in a row.")
        print("Player O wins")
        global Player_Y_Wins
        Player_Y_Wins += 1
        exit()
   #Checking the second row...
   elif grid[1][0]=="X" and grid[1][1]=="X" and grid[1][2]=="X":
        print("Three X's in a row.")
        print("Player X wins")
        Player_X_Wins += 1
        exit()
   elif grid[1][0]=="O" and grid[1][1]=="O" and grid[1][2]=="O":
        print("Three O's in a row.")
        Player_Y_Wins += 1
        exit()
   #Checking the third row...
   elif grid[2][0]=="X" and grid[2][1]=="X" and grid[2][2]=="X":
        print("Three X's in a row.")
        print("Player X wins")
        Player_X_Wins += 1
        exit()
   elif grid[2][0]=="O" and grid[2][1]=="O" and grid[2][2]=="O":
        print("Three O's in a row.")
        print("Player O wins")
        Player_Y_Wins += 1
        exit()
   
   #Checking the first column
   elif grid[0][0]=="X" and grid[1][0]=="X" and grid[2][0]=="X":
        print("Three X's in a row.")
        print("Player X wins")
        exit()
   elif grid[0][0]=="O" and grid[1][0]=="O" and grid[2][0]=="O":
        print("Three O's in a row.")
        print("Player O wins")
        Player_Y_Wins += 1
        exit()
   #Check second column
   elif grid[0][1] == "X" and grid[1][1] and grid[2][1]:
        print("Three X's in a row.")
        print("Player X wins")
        Player_X_Wins += 1
        exit()
   elif grid[0][1] == "O" and grid[1][1] == "O" and grid[2][1] == "O":
        print("Three O's in a row.")
        print("Player O wins")
        Player_Y_Wins += 1
        exit()
    #Check third column
   elif grid[0][2] == "X" and grid[1][2] == "X" and grid[2][2] == "X":
        print("Three X's in a row.")
        print("Player X wins")
        Player_X_Wins += 1
        exit()
   elif grid[0][2] == "O" and grid[1][2] == "O" and grid[2][2] == "O":
        print("Three O's in a row.")
        print("Player O wins")
        Player_Y_Wins += 1
        exit()
    #Check for diagonal
   elif grid[0][0] == "X" and grid[1][1] == "X" and grid[2][2] == "X":
        print("Three X's in a row.")
        print("Player X wins")
        Player_X_Wins += 1
        exit()
   elif grid[0][0] == "O" and grid[1][1] == "O" and grid[2][2] == "O":
        print("Three O's in a row.")
        print("Player O wins")
        Player_Y_Wins += 1
        exit()
    #Check for draw scenario
   if grid[0][0] == "X" or grid[0][0] == "O" and grid[0][1] == "X" or grid[0][1] == "O" and grid[0][2] == "X" or grid[0][2] == "O":
       global r1
       r1 = True
   elif grid[1][0] == "X" or grid[1][0] == "O" and grid[1][1] == "X" or grid[1][1] == "O" and grid[1][2] == "X" or grid[1][2] == "O":
       global r2
       r2 = True
   elif grid[2][0] == "X" or grid[2][0] == "O"and grid[2][1] == "X" or grid[2][1] == "O" and grid[2][2] == "X" or grid[2][2] == "O": 
       global r3
       r3 = True
   if r1 == True and r2 == True and r3 == True:
       print("Draw")

Play = "yes"

# gameplay loop
while Play == "yes":
  for i in range(0,9):    
    if i%2 == 0: #check if i is an even number
       #player 1 turn
       print("Player X: Your Turn!")
       row = int(input("Enter the row: 1, 2 or 3 "))
       col = int(input("Enter the column: 1, 2 or 3 "))
       if row == 1:
          row = 0
       elif row == 2:
        row = 1
       elif row == 3:
        row = 2
       if col == 1:
        col = 0
       elif col == 2:
        col = 1
       elif col == 3:
         col = 2
#Check if this spot is empty or not. If is is not empty the user will have to select another cell.
       while grid[row][col] == "X" or grid[row][col] == "O":
            print("Sorry this spot is already taken... Try again!")
            row = int(input("Enter the row: 1, 2 or 3 "))
            col = int(input("Enter the column: 1, 2 or 3 "))
#Place the cross on the grid using the chosen row and column index   
       grid[row][col] = "X"

       displayGrid(grid)
       checkGrid(grid)
    else:
            # player 2 turn
            print("Player O: Your Turn!")
            row = int(input("Enter the row: 1, 2 or 3 "))
            col = int(input("Enter the column: 1, 2 or 3 "))

            if row == 1:
                row = 0
            elif row == 2:
                row = 1
            elif row == 3:
                row = 2
            if col == 1:
                col = 0
            elif col == 2:
                col = 1
            elif col == 3:
                col = 2

#Check if this spot is empty or not. If is is not empty the user will have to select another cell.
            while grid[row][col] == "X" or grid[row][col] == "O":
                print("Sorry this spot is already taken... Try again!")
                row = int(input("Enter the row: 1, 2 or 3 "))
                col = int(input("Enter the column: 1, 2 or 3 "))
#Place the cross on the grid using the chosen row and column index   
            grid[row][col] = "O"
            displayGrid(grid)
            checkGrid(grid)

  Play = input("Do you want to play again? ")   
print(f"Player X Wins: {Player_X_Wins}")
print(f"Player O wins: {Player_Y_Wins}")