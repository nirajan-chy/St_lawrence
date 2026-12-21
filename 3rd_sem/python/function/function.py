# def fun():
#   print("Welcome to function")

# fun()


## arbitrary arguments
def myFun(*args, **kwargs):
    print("Non-keyword Arguments (*args):")
    for arg in args:
        print(arg)

    print("Keyword Arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"{key} == {value}")


myFun("Hey ", "welcome", first="geeks", mid="for", last="Geeks")
