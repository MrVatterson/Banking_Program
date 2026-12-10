bal=1000
def balance(bal):
 print("Your balance is: R",bal)
 return bal
def deposit(bal):
    money_in= int(input("How much are you depositing?"))
    if money_in<=0:
        print("Invalid deposit")
    else:
     bal+=money_in
     print("Deposit successful")
     print(f"New balance : R{bal}")
    return bal
def withdraw(bal):
    money_out= int(input("How much are you withdrawing?"))

    if money_out<=0:
        print(f"You cannot withdraw {money_out}")
    elif bal<money_out:
        print("Insufficient funds")

    else:
        bal -= money_out
        print("Withdraw successful")
        print(f"Your new balance is: R{bal}")

    return bal
def exit_program():
    print("Thank you for banking with Python Bank")




while True:
 print("=====WELCOME TO PYTHON BANK=====")
 print("1. Check Balance")
 print("2. Deposit Money")
 print("3. Withdraw Money")
 print("4. Exit")
 choice=int(input("Enter your choice: "))
 if choice==1:
    bal=balance(bal)
 elif choice==2:
   bal= deposit(bal)
 elif choice==3:
    bal= withdraw(bal)
 elif choice==4:
    exit_program()
    break
 else:
    print("Invalid Choice")