amount=int(input("Enter your order amount: "))
status=input("Are you a member?(yes/no): ")
status=status.lower()

if(amount<0 or amount>100000):
    print("Invalid order!")

else:
    if(status=="yes"):
        eligible="member"
        if(amount>=2000 and amount<5000):
            discount=0.1                    #--10% discount
            disc_amount=amount*discount
            payable=amount-disc_amount
        else:
            discount=0
            disc_amount=amount*discount
            payable=amount

    elif(status=="no"):
        eligible="not member"
        if(amount>=5000):
            discount=0.15                   #--15% discount
            disc_amount=amount*discount
            payable=amount-disc_amount
        else:
            discount=0
            disc_amount=amount*discount
            payable=amount

    else:
        print("Invalid membership status entered!")
        exit()
    
    print("The original amount is", amount)
    print("The discount amount is", disc_amount)
    print("The final payable amount is", payable)
    print("Your eligibility status was " + eligible)  



