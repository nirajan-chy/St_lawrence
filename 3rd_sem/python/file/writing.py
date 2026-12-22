with open("demo.txt" , "a") as f : 
  f.write("well not always ")


with open("demo.txt") as f :
  print(f.read())

with open("demo.txt" , "w") as f :
  f.write("Woops ! i have deleted the content !")

with open("demo.txt") as f :
  print(f.read())