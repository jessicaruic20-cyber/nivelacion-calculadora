#1 funcion 
def addmultiplenumbers(numbers):
  return sum(numbers)

#2. Función
def multiplymultiplenumbers(numbers): #3 4 5
  result = 1
  for number in numbers:
    result = result * number
  
  return result

#3. Función
def isiteven(num):
 if isinstance(num,int):
  return num % 2 == 0
return False

#4. Función
def isitaninteger(num):
  if isinstance(num,int):
    return True
  return False

def main():
  print("hello learners!")
  print(addmultiplenumbers([2,3,-4,5]))
  print(multiplymultiplenumbers([2,3,-4,5]))
  print(isiteven(-4))
  print(isitaninteger(7.3))

if __name__ == "__main__":
  main()

  
  