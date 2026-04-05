amount=int(input("Enter the amount of money you have: "))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("The number of 100 rupee notes is:", note1)
print("The number of 50 rupee notes is:", note2)
print("The number of 20 rupee notes is:", note3)
