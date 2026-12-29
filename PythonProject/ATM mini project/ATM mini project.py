balance = 10000
pin = 1814
print("Welcome to HDFC ATM")
a = 1
while a <= 3:
    pin1 = int(input("enter your pin"))
    if pin1 == pin:
        print("*" * 60)
        print("1.Cash whithdraw \t 2.Balance enquiry\n3.Pin Change\t4.deposite\n5.Exit")
        print()

        ch = int(input("Enter your choice from above::"))
        match ch:
            case 1:
                a = True
                while a:
                    amount = int(input("enter your amount to withdraw"))
                    if amount > balance:
                        print("insufficient balance")
                    else:
                        balance -= amount
                        print("your remaining balance is", balance)
                        a = False
                else:
                    break
            case 2:
                print(f"your current balance is INR{balance}")
            case 3:
                i = 1
                while i <= 3:
                    old_pin = int(input("enter your current pin"))
                    if old_pin == pin:
                        new_pin = int(input("enter your new pin:"))
                        pin = new_pin
                        print("your pin is successfully changed")
                        exit()


                    else:
                        print("your old pin is incorrect")
                        i += 1
                        break
                else:
                    print("limit exceeded")
                    break

            case 4:
                a = True
                while a:
                    dep_amount = int(input("enter your amount to be deposited:"))
                    if dep_amount <= 0:
                        print("incorrect amount::")
                    else:
                        balance = dep_amount + balance
                        print(f"your current balance is {balance}")
                        print("Thank you for using HDFC ATM")
                    a = False
                else:
                    break

            case 5:
                print("Thank you for using ATM")
                break
    else:
        print("Incorrect pin")
    a += 1

else:
    print("you have reached the max number of attempt")
    print("you can try using your your ATM after 24 hours")

