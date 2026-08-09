import random

print("\n--- ROCK-PAPER-SCISSORS GAME ---")

user_score = 0
computer_score = 0

while True:
    print("\nChoose your option: ")
    print("\n1.Rock")
    print("2.Paper")
    print("3.Scissor")

    while True:
        choice = int(input("\nEnter Your Choice (1-3): "))

        if choice == 1:
            user_choice = "Rock"
            break
        elif choice == 2:
            user_choice = "Paper"
            break
        elif choice == 3:
            user_choice = "Scissor"
            break
        else:
            print("\nPlease Enter a valid choice")
        
    print("\nYour Choice: ",user_choice)

    computer_choice = random.choice(['Rock','Paper','Scissor'])
       
    print("\nComputer choice: ",computer_choice)



    if (user_choice == computer_choice):
          print("\nIt's a tie! 🤝")
          
    elif ((user_choice == 'Rock' and \
            computer_choice == 'Scissor') or \
           (user_choice == 'Scissor' and \
            computer_choice == 'Paper') or \
           (user_choice == 'Paper' and \
            computer_choice == 'Rock')):
                print("\nYou Win...🎉")
                user_score+=1
                
    else:
                print("\nComputer Win...🎉")
                computer_score+=1
                
    print("\n--- SCORE ---")
    print("\nYour Score: ",user_score)
    print("Computer Score: ",computer_score)
    
    play_again = input("\nDo you want to play again (yes/no): ").lower()
    
    if play_again != 'yes':
        break
        
print("\nThanks For Playing! ")

print("\n--- FINAL SCORE ---")
print("\nYour score: ",user_score)
print("\nComputer score: ",computer_score)

if user_score > computer_score:
    print("\n🏆 You are the final winner!")
elif computer_score > user_score:
    print("\n🏆 Computer is the final winner!")
else:
    print("\n🤝 It's a final tie!")