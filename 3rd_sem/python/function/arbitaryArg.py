def my_function(*kids):
  print("The youngest child is " + kids[2])

my_function("bunny" , "samir" ,"anish")


def my_function(greeting , *names):
  for name in names:
    print(greeting , name )

my_function("Hello" , "Emil" , "tobias" , "linux")



def my_function(**kids):
  print("His last name is " ,kids["lname"])

my_function(fname= "samir" , lname="Gandu")