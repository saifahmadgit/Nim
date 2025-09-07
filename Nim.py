class Board:

    """ Represets state of the game in Nim 

            attributes : list of numbers to represent the board
    """
    def __init__(self,state):
        self.state = state

    def displayState(self):

        for i in range(len(self.state)):
            print("*"*self.state[i])

    def updateState(self, whichRow, HowManyMatchRemove):

        """ to display state of the game after a move
        
        input : from user which row matches to remove and how many to remove
        output : new updated state 
        
        """

        if 0 < whichRow <= len(self.state):
            if 0 < HowManyMatchRemove <= self.state[whichRow]:
                whichRow = whichRow -1
                self.state[whichRow] = self.state[whichRow] - HowManyMatchRemove
                return self.state
            else :
                print("invalid number of matches to remove")
        else :
            print ("invalid row number given")

class Player:

    """  Represents player
    
    attributes : name of the player and whether the plaer is a human or computer  """
    def __init__(self, name, isAcomputer):
        self.name = name
        self.isAcomputer = isAcomputer

    def.move()




state_input = input("\n Enter the initial state of board with numbers separated by space : \n")   
state = list(map(int, state_input.split()))

board = Board(state)
print("\n print initial board state : \n")
board.displayState()

mode = input(" \n Play with another human press 1  \n  Play with computer press 2 \n")

if mode == 1:
    Player1_name = input("name of player 1 : \n")
    Player2_name = input("name of player 2 : ")
else:
    Player_name = input("name of player : ")


while (sum(state) > 1):
    Count1 = 0
    Count2 = 0

    if mode == 1:
        row, HowManyMatchRemove = input("Please enter the Row number and how many matches to remove "Player1_name)
        if (sum(state) == 1):
            break
        board.updateState(row, HowManyMatchRemove)
        Count1 = Count1 + 1
        print(f"\nBoard state after {Player1_name} move number : {Count1} \n")
        board.displayState()
        row, HowManyMatchRemove = input("Please enter the Row number and how many matches to remove "Player2_name)
        board.updateState(row, HowManyMatchRemove)
        Count2 = Count2 + 1
        print(f"\nBoard state after {Player2_name} move number : {Count2} \n")
        board.displayState()
    else:
        print("code not ready yet")


if mode == 1:
    if Count1 > Count2:
        print(f"\n{Player1_name} wins\n")
    else:
        print(f"\n{Player2_name} wins\n")




