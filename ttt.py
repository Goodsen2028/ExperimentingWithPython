#import at the very top
import random

#global variable
gameboard=[[" "," "," "],
           [" "," "," "],
           [" "," "," "]
        ]

#functions
def printboard(board):
    for r in range(3):
        print(f"{board[r][0]}|{board[r][1]}|{board[r][2]}")
        if r != 2:
            print("-"*5)
    print()

def userMove(symbol,board):
    print(f"It is {symbol}'s turn")
    row =int(input("row: "))-1
    col =int(input("col: "))-1
    validSpot=False
    while(not validSpot):
        #in range
        if row in range(3) and col in range(3):
            if board[row][col] == " ":
                validSpot=True
                break       #break literally breaks the loop you're in
            print("seat taken",end=" - ")
        print("invalid spot")
        row =int(input("row: "))-1
        col =int(input("col: "))-1
    board[row][col]=symbol

def computerMove(board):
    print(f"It is CPU's turn")
    row =random.randint(0,2)
    col = random.randint(0,2)
    validSpot=False
    while(not validSpot):
        if board[row][col] == " ":
            validSpot=True
            break       #break literally breaks the loop you're in
        row =random.randint(0,2)
        col = random.randint(0,2)
    board[row][col]="C"


def checkForWinner(p,board):
    #   horizontal
    for r in board:
        if r[0] == r[1] and r[1] == r[2] and r[0] != " ":
            print("Winner Winner Turkey Dinner!")
            print(f"{p} won!")
            return True
    #   vertical
    for r in range(len(board)):
        if board[0][r] == board[1][r] and board[1][r] == board[2][r] and board[0][r] != " ":
            print("Winner Winner Turkey Dinner!")
            print(f"{p} won!")
            return True
    #   diagonal
    if board[0][0] == board[1][1] and board[1][1] == board[2][2] and board[0][0] != " ":
        print("Winner Winner Turkey Dinner!")
        print(f"{p} won!")
        return True
    if board[0][2] == board[1][1] and board[1][1] == board[2][0] and board[1][1] != " ":
        print("Winner Winner Turkey Dinner!")
        print(f"{p} won!")
        return True


    return False

def checkForCAT(board):
    for eachRow in board:
        for eachSpot in eachRow:
            if eachSpot == " ":
                return False
    print("CAT GAME!")
    return True


#mainloop
player = "X"
while(player!="Q"):
    #Draw board
    printboard(gameboard)
    #user makes a turn
    if player == "X":
        userMove("X",gameboard)
    else:
        computerMove(gameboard)
    #check for winner or cat
    if checkForCAT(gameboard) or checkForWinner(player,gameboard):
        player = "Q"    #can use the break if want to
    #swap turns
    if player == "X":
        player="O"
    elif player == "O":
        player="X"

print("\n"*10)
printboard(gameboard)
print("Good Game Mate")


