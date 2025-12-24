



def show(words2,guessed,pos1=None,pos2=None):
    for each in range(len(words2)):
        if each == pos1 or each == pos2:
            print(f"[{each}]-->{words2[each]}")
        elif each in guessed:
            print(f"[{each}]-->{words2[each]}")
        else:
            print(f"[{each}]-->****")
    print()

def check_if_matched(words,x,y,guessed,match):
    if words[x] == words[y]:
        print("matched")
        guessed.append(x)
        guessed.append(y)
        match +=1
    else:
        print('did not matched')

    return guessed, match