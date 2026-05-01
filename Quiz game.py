import random
#define function
def quiz(c,p):
    #dict stores ques and ans
    qa_dict={"Capital of India?":"Delhi", 
          "Largest planet in solar system?":"Jupiter", 
          "National animal of India?":"Tiger", 
          "National bird of India?":"Peacock", 
          "H2O is known as?":"Water",
          "Which planet is known as Red Planet?":"Mars",
          "How many continents?":"7",
          "Largest ocean?":"Pacific Ocean",
          "Father of Nation (India)?":"Mahatma Gandhi",
          "Largest river in the world?":"Nile"}
    score=0 # to count score
    #loop,checking for answer is correct or not
    while(c.upper()=="Y"):
        ques=random.choice(list(qa_dict))
        print("Question:-",ques)
        ans=input("Write Your Answer:-")
        if(ans.lower() == qa_dict[ques].lower()):
            print("Correct 👍")
            score+=1
        else:
            print("Incorrect ❌ ")
        c=input("Do you want to continue?(say Y or N):")
        if(c.upper()=="N"):
            print("🏆Your Final Score:",score)
            if(score >= 7):
                print("Excellent! 🎉",p)
            elif(score >= 4):
                print("Good job! ⭐",p)
            else:
                print("Keep practicing.... 😊",p)
            print("Thank you for playing! Let's play again 🎮🎮  ",p)
            break
#taking input from user
print("Quiz Game:General Questions Only:-")
player=input("Player,Enter Your Name:")
con=input("Do you want to Start Game?(say Y or N):")
print("Be Ready!......")
quiz(con,player)