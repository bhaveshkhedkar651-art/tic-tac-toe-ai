# import module 
import random as r
board=[' ']*9

# display board
def print_board():
    for i in range (3):
        print(board[i*3],"|",board[i*3+1],"|",board[i*3+2])
        if i < 2:
            print("--+---+--")
# winer checker 
def win (player):
    wins=[(0,1,2),(3,4,5),(6,7,8),
          (0,3,6),(1,4,7),(2,5,8),
          (0,4,8),(2,4,6)]
    for w in wins:
        if board[w[0]]==player and board[w[1]]==player and board[w[2]]==player:
            return True
    return False

# Ai moves 
def ai_moves():
    moves=[]
    for i in range (9):
        if board[i]==" ":
            moves.append(i)
    return r.choice(moves)

# while loop for game run 
while True:
    print_board()
    # check if user input correct or not use try and except
    try:
        m=int(input("enter the number (0-8) or 10 to exit="))
        if m == 10:
            print("exited")
            exit
            break
        if m < 0 or m > 8 or board[m]!=" ":
            print("invalid move")
            continue
    # if user was correct input 
    except:
     print("please enter number only")
     continue
    board[m]='x'
    
    if win ('x'):
        print_board()
        print("congraluation you win")
        break
    
    #check to draw match 
    if ' ' not in board:
        print_board()
        print("match was draw")
        break
    
    ai=ai_moves()
    board[ai]="o"
    print("ai plays")

    if win ("o"):
        print_board()
        print("ai wins")
        break
