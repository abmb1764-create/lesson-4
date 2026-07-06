amount=int(input("enter your value"))
five100=amount//500
print("The amount of 500 notes needed are", five100)
amount=amount%500
one100=amount//100
print("The amount of 100 notes needed are", one100)
amount=amount%100
one50=amount//50
print("The amount of 50 notes needed are", one50)
amount=amount%50
one10=amount//10
print("The amount of 10 notes needed are", one10)