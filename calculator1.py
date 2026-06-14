class AdvancedCalculator:
    
    def __init__(self,number1,number2=None,number3=None):
        self.number1=number1
        self.number2=number2
        self.number3=number3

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
    
    def factorial(self,n):
         
        if n==1:
            return 1
        
        else:
             return n*self.factorial(n-1)

    def squareroot(self,n):
        
        guess=n/2

        while True:
            
            new_guess=(guess+n/guess)/2

            if abs(new_guess-guess)<0.0000001:
                
                return new_guess
            
            guess=new_guess
        
    def power(self,base,exponent):
        result=1
        if exponent==0:
             return 1
        
        elif exponent<0:
           
            postive_num=exponent*-1

            while postive_num>0:

                    result=result*base
                    postive_num=postive_num-1
            
            return 1/result
                 
        else:
            while exponent>0:
                    result=result*base
                    exponent=exponent-1
            return result
    
    def nth_root(self,number,n):
        guess=n/2

        while True:
            new_guess = (
                ((n - 1) * guess)
                    + (number / self.power(guess, n - 1))
            ) / n

            if abs(new_guess-guess)<0.0000001:
                
                return new_guess
            
            guess=new_guess
    
    def logarithm(self,n,x):
        exp=0
        
        while self.power(x,exp+1)<=n:
             exp=exp+1

        if self.power(x,exp)==n:
             return exp     

        decimal=0.0
        fraction=0.5

        root=self.squareroot(x)
        current=self.power(x,exp)

        while fraction>0.0000001:
             
            if current *root>=n:
                 current=current*root
                 decimal=decimal+fraction
                 
            root=self.squareroot(root)
            fraction=fraction/2

        return exp+decimal

    def simple_intrest(self,principle,rate,time):
         
         return (principle*rate*time)/100
    
    def compound_intrest(self,principle,rate,time):
         
         base=1+rate/100
         result=self.power(base,time)
         return principle*result-principle
         
while True:
    print("\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Factorial\n6.Square Root\n7.Power\n8.nth Root\n9.log\n\nFinancial Calculations\n10.Simple Interest\n11.Compound intrest\n\n12.Exit\n")
    choice=int(input("Enter the Choice:"))

    match choice:

        case 1:
                num1=int(input("Enter First Number:"))
                num2=int(input("Enter Second Number"))

                obj=AdvancedCalculator(num1,num2)
                
                print(f"Result:{obj.addition()}")

        case 2:
                num1=int(input("Enter First Number:"))
                num2=int(input("Enter Second Number"))

                obj=AdvancedCalculator(num1,num2)

                print(f"Result:{obj.subtraction()}")

        case 3:
                num1=int(input("Enter First Number:"))
                num2=int(input("Enter Second Number"))

                obj=AdvancedCalculator(num1,num2)
                
                print(f"Result:{obj.multplication()}")

        case 4:
                num1=int(input("Enter First Number:"))
                num2=int(input("Enter Second Number"))

                obj=AdvancedCalculator(num1,num2)
                
                print(f"Result:{obj.division()}")
        
        case 5:
                num1=int(input("Enter  Number:"))

                fact_obj=AdvancedCalculator(num1)

                print(f"Result:{fact_obj.factorial(fact_obj.number1)}")

        case 6:
                num1=int(input("Enter  Number:"))

                sqrt_obj=AdvancedCalculator(num1)

                print(f"Result:{sqrt_obj.squareroot(sqrt_obj.number1)}")  
        
        case 7:
                num1=int(input("Enter Base :"))
                num2=int(input("Enter Exponent :"))

                power_obj=AdvancedCalculator(num1,num2)
                
                print(f"Result:{power_obj.power(power_obj.number1,power_obj.number2)}")
        
        case 8:
              num1=int(input("Enter the Radicant:"))
              num2=int(input("Enter the Index:"))

              root_obj=AdvancedCalculator(num1,num2)

              print(f"Result:{root_obj.nth_root(root_obj.number1,root_obj.number2)}")

        case 9:
              num1=int(input("Enter the Argument:"))
              num2=int(input("Enter the Base:"))

              log_obj=AdvancedCalculator(num1,num2)

              print(f"Result:{log_obj.logarithm(log_obj.number1,log_obj.number2)}")

                    
        case 10:
            num1=int(input("Enter Principle Amount :"))
            num2=int(input("Enter Rate of intrest :"))
            num3=int(input("Enter time:"))

            intrest_obj=AdvancedCalculator(num1,num2,num3)

            print(f"Simple Intrest:{intrest_obj.simple_intrest(intrest_obj.number1,intrest_obj.number2,intrest_obj.number3)}")
        
        case 11:
            num1=int(input("Enter Principle Amount :"))
            num2=int(input("Enter Rate of intrest :"))
            num3=int(input("Enter time:"))

            intrest_obj=AdvancedCalculator(num1,num2,num3)

            print(f"Simple Intrest:{intrest_obj.compound_intrest(intrest_obj.number1,intrest_obj.number2,intrest_obj.number3)}")
            
        case 12:
                break