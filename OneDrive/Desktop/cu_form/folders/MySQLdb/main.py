"""class MyNumbers:
  def __iter__(self):
    self.a = 100
    return self

  def __next__(self):
    if self.a >= 20:
      x = self.a
      self.a -= 10
      return x
    else:
      raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

for x in myiter:
  print(x)"""



import datetime
x=datetime.datetime(2004,4,29)
print(x.strftime("%A, %d %B %Y"))