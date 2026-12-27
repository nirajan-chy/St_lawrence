import random 
print("Welcome to Rock-Paper-Scissors!\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissor -> Rock wins")
print("Paper vs Scissor -> Scissor wins")

choices = ["Rock" , "Paper" , "Scissor"]

while True :
  print("choose an option:")
  print("1 - Rock")
  print("2 - Paper")
  print("3 - Scissor")

  try :
    choice = int(input("Enter your choice :"))
  except ValueError:
    print("Please enter a valid number.\n")
    continue

  while choice < 1 or choice > 3:
    choice = int(input("Please enter a valid choice (1 - 3):"))

  user_choice = choices[choice - 1]
  print("\n User choice is :" ,user_choice)
  print("Now it's Computer's Turn...")

  comp_choice = random.randint(1 , 3)
  computer_choice = choices[comp_choice -1 ]

  print("Computer choice is : " , computer_choice)
  