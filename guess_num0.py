import random
import time
# -------------
# -------------

# randomize = random.randint(1, 6)
# -------------

yes = 'y'
# -------------

no = 'n'
# -------------

choose = ['1', '2', '3', '4', '5', '6']
# -------------
# -------------

def game_name():
    print('\n     -=Number Guessing Game=-')
# -------------

def stars():
    print('\t     *', end = '')
    for star in range(9):
        print('*', end = '', flush = True)
        time.sleep(0.5)
    print('')
# -------------

def check():
    print('Checking.', end = '')
    for checks in range(6):
        print('.', end = '', flush = True)
        time.sleep(0.5)
    print('')
# -------------

def lines():
    showblock = '==' * 10
    print(f'\t{showblock}')
# -------------

def indtruction():
    print(f'\nPick a number from {choose}, a guess that will match a random number if it match then you win.')
# -------------

# Decide whether to end or continue the game
# --------------
def decide():
    while True:
        choice = input('\nDo you want to continue (y, n): ').strip()
        lines()
# -------------            
        if choice == yes:
            print('Enjoy your game')
            lines()
            return True
            #return main()
# -------------                    
        elif choice == no:
            print("Thank you!\n hope you enjoyed the game!!\n Good bye and have and have a nice day.")
            return False
            lines()
            lines()
        #return exit()
# -------------                
        else:
            print('Error!, input ("y" or "n")')
            lines()
        #return decide()
        
# -------------
# -------------

# The game play
# -------------
def main():
   # global randomize
    lines()
    game_name()
    stars()
    lines()
    indtruction()
    lines()
# -------------   

    while True:
        randomize = random.randint(1, 6)
        while True:
            guess = input("\nInput a number from 1 - 6: ").strip()
            # ------------
            lines()
            # -------------
            if guess not in choose:
                print('\nError wrong input. \n Please enter a number from 1 to 6.]:')
                lines()
                continue
            break
           # return decide()
        guess = int(guess)
        # ------------- 
        print(f"\nYour guess number is {guess}")
        # ------------- 
        lines()
        check()
        lines()
        # -------------        
        print(f"\nThe lucky number is {randomize}")
        # -------------        
        lines()
       # -------------
        if guess == randomize:
            print("\nHurray you win (<:\n")
            # -------------     
            stars()
            lines()
           # return decide()
            #stars()
            #lines()
            # -------------
            # -------------            
            #lines()
            # -------------            
        else:
            print('\nSorry you loose )>:')
            lines()
        if not decide():
            break
# -------------            
            #lines()
# -------------            

main()
# -------------
# -------------