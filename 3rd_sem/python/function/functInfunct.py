def f1():
  s = "function in function "
  def f2():
    print(s)

  f2()
f1()