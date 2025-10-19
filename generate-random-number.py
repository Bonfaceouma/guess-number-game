# here we just want the computer to give us a ranndom number

import random
import sys

#Here we define the function to get our guessed number

def guess_the_number(): 
          guess_number = int(input("guess a number:"))
          return guess_number
        
# Here we create a function to get the computer number

def get_random_number() :
     random_number = random.randint(0,5)
     return random_number

# Here we define a function that displays the result

def results():
    random_number = get_random_number()
    for i in range(0,5):
      
        if i == 4:
          print('you are out of guesses , you only had 5 chances')
          sys.exit()

        guess_number = guess_the_number()

        if guess_number< random_number:
            print('this is so low ! , try again')
              
        elif guess_number > random_number:
            print('this is so high ! , try again')

        else:
          print(f'congratulation ! that is my number {random_number}')
          break
results()   
