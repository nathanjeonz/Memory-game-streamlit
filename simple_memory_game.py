import random
from funs import show, check_if_matched
# make a list
words = ['apple','bee','car','deer','eagle','flower']
## double list
words2 = words*2

# shuffle list
random.shuffle(words2)

matched = 0
guessed = 0

# write while loop and ask you to enter first number
guessed_list = []
while True:
    input("enter to continue...")
    show(words2,guessed_list)

    x = int(input("please write your index start from zero: "))
    if not x <len(words2):
        print("you are not writitng in range ")
        continue

    show(words2,guessed_list,x)

    y = int(input("please write your second index start from zero: "))


    if not y <len(words2):
        print("you wrote big try again")
        continue

    show(words2,guessed_list,x,y)
    guessed=guessed+1

    guessed_list,matched = check_if_matched(words2,x,y,guessed_list,matched)

    print(f"total match =",matched)
    print(f'total guesssed',guessed)



# ask you to etner second position
# if same print match if diff print not matched
