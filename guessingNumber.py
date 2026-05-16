# 

import random


def main():
    
    
    try:
        limit = input('Enter the range of the number: ')
        genNum = numberGen(limit)
        totalGuess = 0
        while True:
            print(genNum)
            totalGuess +=1
            guess = int(input('guess the number: '))
            
            if guess != genNum:
                print('Try again!!')
                
            else:
                print('you guessed it')
                print(f'you guessed the right answer {genNum} in {totalGuess} tries ')

    except:
        print('Error!!')



def numberGen(limit):

    try:
        num = round(random.random() *int(limit))-1
    
        if num <=0:
            num +=1
    
        return num
    except :
        print('Error')




main()