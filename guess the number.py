import random
score = []
round_number = 0
while True:
    round_number +=1
    print("round:", round_number)
    Number =random.randint(0, 9)
    attempt = 0
    while attempt < 3:
        print("attempts", attempt + 1, "of 3")
    #for b in range(3):
    #    print("attempt", attempt + 1 , "of 3")
        a =input()
        if a.isdigit():
            a = int(a)
        else:
            print("Invalid input")
            continue
        if a < 0 or a > 9:
            print("invalid choose")
            continue
        else:
            if a == Number:
                print("You Won!")
                if attempt + 1 == 1:
                    print("you guessed it", attempt+1, "attempt")
                else:
                    print("you guessed it", attempt+1, "attempts")
                if attempt + 1 == 1:
                    print("So, you scored 100 points!")
                    score.append(100)
                elif attempt+1 == 2:
                    print("So, you scored 80 points!")
                    score.append(80)
                elif attempt + 1 ==3:
                    print("So, you scored 20 points!")
                    score.append(20)
                else:
                    print("you scored 0 points")
                    score.append(0)
                break
            elif a > Number:
                print("your too high")
            elif a < Number:
                print("your too low")
            attempt +=1
            print("remaining attempts",3 - attempt)
    else:
        print("Right number is ",Number)
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("thanks for playing!")
        print("your score is", sum(score))
        break