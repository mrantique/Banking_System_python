# banking problem

def show_balance(balance):
  print(f"you balance is ${balance:.2f}. ")

def withdraw(balance):
    amount = int(input("enter the balance you want to withdraw: "))

    while amount > balance or amount < 0:
        if amount > balance:
            print("you have a insufficient balance. ")
        elif  amount < 0 :
            print(f"{amount} is not valid ")
        amount = int(input("enter the balance you want to withdraw: "))
    return amount

def deposit():
   amount = int(input("enter the amount you want to deposited: "))

   while amount < 0:
       print(f"{amount} is not valid. ")
       amount = int(input("enter the amount you want to deposited: "))
   return amount


def main():
    balance = 0
    is_running = True

    while is_running:
        print("banking problem ")
        print("choice1 : show balance")
        print("choice2 : withdraw")
        print("choice3 : deposit")
        print("choice4 : Exit ")

        choice= input("enter your choice(1,2,3,4): ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance -= withdraw(balance)
        elif choice == "3":
            balance +=deposit()
        elif choice == "4":
            is_running = False
        else:
            print(f"{choice} is the not valid choice: ")

    print("Thanks for visiting ")

if __name__ == '__main__':
    main()