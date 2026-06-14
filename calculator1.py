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
        
        # Initial guess for Newton-Raphson method
        guess=n/2

        while True:
            # Newton-Raphson formula for square root:
            # xₙ₊₁ = (xₙ + n/xₙ) / 2
            # Each iteration improves the estimate.
            new_guess=(guess+n/guess)/2
            # Stop when the difference between two
            # consecutive guesses becomes very small.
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

        # Initial guess for Newton's method
        guess=n/2

        while True:
            # Newton-Raphson formula for nth root:
            # xₙ₊₁ = ((n-1)x + number/x^(n-1)) / n
            #
            # Solves:
            # xⁿ - number = 0
            #
            # Example:
            # cube root of 27 → solve x³ - 27 = 0
            new_guess = (
                ((n - 1) * guess)
                    + (number / self.power(guess, n - 1))
            ) / n

            # Stop when estimate changes very little
            if abs(new_guess-guess)<0.0000001:
                
                return new_guess
            
            guess=new_guess
    
    def logarithm(self,n,x):
        # Find integer part of logₓ(n)
        # by repeatedly checking powers of x.
        exp=0
        
        while self.power(x,exp+1)<=n:
             exp=exp+1
            
        # If n is exactly x^exp,
        # return the integer result immediately.
        if self.power(x,exp)==n:
             return exp     
        # Stores fractional part of logarithm
        decimal=0.0
        # First fractional contribution (1/2)
        fraction=0.5

        # √x corresponds to adding 1/2
        # to the logarithm exponent.
        root=self.squareroot(x)
        current=self.power(x,exp)

        while fraction>0.0000001:

            # If multiplying by current root
            # still stays below or reaches n,
            # include this fractional exponent.

            if current *root>=n:
                 current=current*root
                 decimal=decimal+fraction

            # Generate next root:
            # √√x, √√√x, ...
            # Corresponds to:
            # 1/4, 1/8, 1/16, ...
            root=self.squareroot(root)
            fraction=fraction/2

        return exp+decimal
    
    def sin_calculation(self,degree):
        
        pi=3.141592653589793
        #radian calculation
        radian=degree*(pi/180)

        # Taylor Series approximation of sin(x)
        #
        # sin(x) =
        # x
        # - x³/3!
        # + x⁵/5!
        # - x⁷/7!
        # + x⁹/9!
        #
        # More terms = higher accuracy.
        sin=(
            radian
            - self.power(radian, 3) / self.factorial(3)
            + self.power(radian, 5) / self.factorial(5)
            - self.power(radian, 7) / self.factorial(7)
            + self.power(radian, 9) / self.factorial(9)
        )
        return sin

    def simple_intrest(self,principle,rate,time):
         
         return (principle*rate*time)/100
    
    def compound_intrest(self,principle,rate,time):
         
         base=1+rate/100
         result=self.power(base,time)
         return principle*result-principle
         
while True:
    print("\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Factorial\n6.Square Root\n7.Power\n8.nth Root\n9.log\n10.sin\n\nFinancial Calculations\n11.Simple Interest\n12.Compound intrest\n\n13.Exit\n")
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
              num1=int(input("Enter the Angle:"))

              sin_obj=AdvancedCalculator(num1)

              print(f"Result:{sin_obj.sin_calculation(sin_obj.number1)}")

                    
        case 11:
            num1=int(input("Enter Principle Amount :"))
            num2=int(input("Enter Rate of intrest :"))
            num3=int(input("Enter time:"))

            intrest_obj=AdvancedCalculator(num1,num2,num3)

            print(f"Simple Intrest:{intrest_obj.simple_intrest(intrest_obj.number1,intrest_obj.number2,intrest_obj.number3)}")
        
        case 12:
            num1=int(input("Enter Principle Amount :"))
            num2=int(input("Enter Rate of intrest :"))
            num3=int(input("Enter time:"))

            intrest_obj=AdvancedCalculator(num1,num2,num3)

            print(f"Simple Intrest:{intrest_obj.compound_intrest(intrest_obj.number1,intrest_obj.number2,intrest_obj.number3)}")
            
        case 13:
                break