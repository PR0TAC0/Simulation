import random

r = 2;

def roll(state):
    check = True;
    
    for n in state:
        n = random.randint(0, r)

        if (n != 0):
            check = False;

            break;

    return check;


def flux(state, level):
    count = 0;

    while(not roll(state)):
        print("level: " + str(level) + " roll: " + str(count));
        
        flux(state, level + 1);

        count = count + 1;
        

flux([1, 1, 1, 1, 1], 0);
