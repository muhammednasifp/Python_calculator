class AdvancedCalculator:
    
    def __init__(self,number1,number2):
        self.number1=number1
        self.number2=number2
        

    def addition(self):
        return self.number1+self.number2
    
    def subtraction(self):
        return self.number1-self.number2
    
    def multplication(self):

        return self.number1 * self.number2

    def division(self):

      try:
          return self.number1/self.number2
      except ZeroDivisionError:
          return "Invalid Operation"

num1=int(input("Enter First Number:"))
num2=int(input("Enter Second Number"))

obj=AdvancedCalculator(num1,num2)

while True:
    print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")
    choice=int(input("Enter the Choice:"))

    match choice:

        case 1:
                print(f"Result:{obj.addition()}")

        case 2:
                print(f"Result:{obj.subtraction()}")

        case 3:
                print(f"Result:{obj.multplication()}")

        case 4:
                print(f"Result:{obj.division()}")
        
        case 5:
                break

    
    
    
    



    
        

