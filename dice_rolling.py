import random as rn

while True:

    s=input('do you want to roll the dice(Y/N/M)(M-for rolling more than one dice)?')
    if s.upper()=='Y' :
        y = rn.randint(1,6)
        print('the number obtained is- ', y)

    elif s.upper()=='N' :
        print('Thankyou...................................................................................')
        break
    elif s.upper()=='M' :
        g = int(input('how many dices?'))
        print('(', end='')
        for i in range(1,g+1) :
            h = rn.randint(1,6)
            if i==g:
                print(h, end='')
            else :
                print(h, end=',') 

        print(')')
    else :
        print('Invalid input, please try again')