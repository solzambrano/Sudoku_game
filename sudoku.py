import random
import copy
RESET  = "\033[0m"
#user
GREEN  = "\033[92m"
WHITE  = "\033[97m" 
RED    = "\033[91m"
def main():
    print("welcome to Sudoku!!")
    while True:
        difficulty = choose_difficulty()
        play(difficulty)
        again = input("¿Play again (s/n): ").strip().lower()
        if again != "s":
            print("\n¡Thank you for playing! See you soon. 👋\n")
            break

def is_valid_row(row, num):
    #this funcion validate if num in row
    return num not in row

def is_valid_column(board, column, num):
    #this function validate if a num in column
    for row in range(9):
        if board[row][column] == num:
            return False 
    return True

def is_valid_box(board,row,col,num):
    #this function validate if board is valid
    box_row=row//3 *3
    box_col=col//3*3
    for i in range(box_row,box_row+3):
        for j in range(box_col,box_col+3):
            if board[i][j] ==num:
                return False
    return True

def fill_board(board):
    #check if the board have solution
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                new_row= list(range(1,10))
                random.shuffle(new_row)
                for num in new_row:
                    if is_valid_row(board[row],num) and is_valid_column(board,col,num) and is_valid_box(board,row,col,num):
                        board[row][col]=num
                        if fill_board(board):
                            return True
                        board[row][col]=0
                return False #try again
    return True # full board


def generate_puzzle(difficulty):
    '''
    this function generate a sudoku with difficulty 
    The user selects a difficulty level.
    create a board with 0 and save the board in another list (deep copy)
    '''
    board=[]
    # Elegimos cuántas celdas vaciar según dificultad
    empty = {
        "easy": 30, 
        "medium": 45, 
        "hard": 55
        }
    cant = empty.get(difficulty, 45)
    for _ in range(9):
        row = []
        for _ in range(9): 
            row.append(0)
        board.append(row)
    fill_board(board)
    solution =copy.deepcopy(board)
    cells=[]
    for i in range(9):
        for j in range(9):
            cells.append((i,j))
    random.shuffle(cells)
    for celda in cells[:cant]:
        r = celda[0]
        c = celda[1]
        board[r][c] = 0
    return board, solution

def get_input(board,clue):
    #this function ask the user row ,column and number 
    #also validate the entries
    while True:
        response = input("Enter row, column, and number in this order, separated by spaces (e.g. 3 5 7), or type 'exit' to quit: ").strip()
        if response.lower() == "exit":
            return None
        parts = response.split()
        #validate 3 values
        if len(parts) != 3:
            print(f"{RED} ✗ Enter excatly 3 number separated by spaces.Try again.{RESET}")
            continue
        if not is_number(parts[0]) or not is_number(parts[1]) or not is_number(parts[2]):
            print(f"{RED} ✗ One or more values are not integers. Try again. {RESET}")
            continue
        row, col, num = int(parts[0]), int(parts[1]), int(parts[2])
        if not (1 <= row <= 9 and 1 <= col <= 9 and 1 <= num <= 9):
            print(f"{RED} ✗ row, col and number, must be between 1 and 9.Try again. {RESET}")
            continue
        r, c = row - 1, col - 1 # ajusto la lista, el array empieza en 0
        if (r,c) in clue:
            print(f"{RED} ✗ That cell already contains a number. You cannot modify the clues.{RESET}")
            continue
        return r, c, num


def is_complete(board):
    #IF not 0 in board return true.
    for row in board:
        if 0 in row:
            return False
    return True

def is_correct(board, solution):
    #If board is equal to solution return True.
    return board == solution

def play(difficulty):
    #set the difficult in medium for start
    clue=set()
    board, solution = generate_puzzle(difficulty)
    print("\n" + "═" * 30)
    print(" S U D O K U")
    print("═" * 30)
    print("fill the cells (the dots '.' are empty).")
    print("Input format: row column number")
    print("e.g.: '3 5 7' row= 3 ; col= 5; number =7 \n")
    for i in range(9):
        for j in range(9):
            if board[i][j]!= 0:
                clue.add((i,j))
    while True:
        print_board(board,clue)
        game= get_input(board,clue)
        if game is None:   # input user was exit'
            print("\nGame aborted. ¡See you later!")
            return False
        row, col, num = game
        if not is_valid_row(board[row],num) or not is_valid_column(board,col,num) or not is_valid_box(board,row,col,num):
            print(f"{RED} The {num} cannot be placed here (conflict in row , column or box).\n{RESET}")
            continue
        board[row][col] =num
        print(f"{GREEN} Number:{num} allowed in {row+1}, {col+1}.\n{RESET}" )
        if is_complete(board):
            print_board(board,clue)
            if is_correct(board, solution):
                print("🎉 ¡Congratulations complete sudoku.\n")
            else:
                print("✗ The board is full, but the solution is incorrect.")
                print("  Tip: Check that every row, column, and 3x3 box contains the numbers 1 through 9.\n")
            return True

def choose_difficulty():
    """menu difficulty."""
    print("Choose the difficuly:")
    print("  1 - Easy    (30 empty cells)")
    print("  2 - Medium  (45 empty cells)")
    print("  3 - Hard    (55 empty cells)")
 
    options = {"1": "easy", "2": "medium", "3": "dificult"}
 
    while True:
        option = input("Your choice (1/2/3): ").strip()
        if option in options:
            return options[option]
        print(" Please enter 1, 2 o 3.")
 

def is_number(num):
    #this function evaluate if the nuimber is a number
    try:
        return num.strip().isdigit()
    except ValueError:
        return False

def print_board(board,clue):
    """print the board in format 3*3."""
    print()
    print("    1 2 3   4 5 6   7 8 9")   # encabezado de columnas
    print("  " + "─" * 25)
 
    for row in range(9):
        if row > 0 and row % 3 == 0:
            print("  " + "─" * 25)
        print(f"{row + 1} |", end=" ")
        for col in range(9):
            if col > 0 and col % 3 == 0:
                print("|", end=" ")
            val = board[row][col]
            if (row, col) in clue:
                print(f"{WHITE}{val}{RESET}", end=" ")   #clue
            elif val != 0:
                print(f"{GREEN}{val}{RESET}", end=" ")    # user
            else:
                print(".", end=" ") 
 
        print()
 
    print()

if __name__ == "__main__":
    main()