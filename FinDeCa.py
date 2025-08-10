import sys
print("Welcome to Financial Decision Calculator ('FinDeCa')!")
price = int(input("State the price of the item in $SGD: "))

installment_option = input("Can this item be paid in installments? (Y/N)").lower() == "y"
if installment_option:
    num_installments = int(input("Over how many months will you pay the installments? "))
    monthly_payment = price / num_installments
else:
    monthly_payment = price

# Dynamic half rule prompt based on installment option
half_rule_prompt = f"Can you afford double the {'monthly payment' if installment_option else 'price'} of this item (${monthly_payment * 2:.2f})? (Y/N)"
halfRule = input(half_rule_prompt).lower() == "y"
if halfRule == False:
    print("You cannot afford this item. Do NOT purchase.")
    sys.exit(1) 



emergency = input("Is this an immediate need? (Y/N)").lower() == "y"
if emergency == True:
    print("Need established. Purchase this item")
    sys.exit(1) 
    

#How often you use this item
useDaily = (input("Will you be using this daily? (Y/N)")).lower() == "y"
if useDaily == True:
    useFreq = 30
    print("Frequency Updated:\nDaily use recorded.")
elif useDaily == False:
    useFreq = int(input("How many times will you use this a month?"))
    print("Frequency Updated:\n You will use this " + str(useFreq) + " times a month")

utility = input("Does this item add new utility / capability? (Y/N)").lower() == "y"
if utility == True:
    utilityScore = 2
elif utility == False:
    improve = input("Would this item be a big improvement over what you currently have? (Y/N)").lower() == "y"
    if improve == True:
        utilityScore = 1
    else:
        utilityScore = 0.5
print ("Utility Score updated")

newAlt = input("Is a better alternative available in a week? (Y/N)").lower() == "y"
if newAlt == True:
    print ("Wait a week and reassess")
    sys.exit(1) 
print ("Alternatives Test passed.")

sale = input("Is there a sale ending within the next week? (Y/N)").lower() == "y"
print ("Sale status updated.")

if price >= 500:
    yearTerm = input("Do you see yourself using this for the next year?") == "y"
    if yearTerm == False:
        print ("Do not purchase. You won't use this enough.")
elif price >= 250:
    triTerm = input("Do you see yourself using this item in 4 months?") == "y"
    if triTerm == False:
        print ("Do not purchase. You won't use this enough.")

averageValue = 2.25


if price < 100:
    multiplier = 50
elif 100 <= price <= 500:
    multiplier = 40
else:
    multiplier = 30

itemValue = ((useFreq * multiplier) / monthly_payment) * utilityScore
diffValue = (itemValue - averageValue)


if itemValue > averageValue:
    print ("Buy the item, value established.")
elif itemValue <= averageValue and sale == True:
    if diffValue <= -0.5:
        print ("Do not buy, not enough value.")
    elif diffValue > -0.5 and price < 100 :
        print("Buy, but avoid overspending.")
    else:
        print("Do not buy.")
else:
    print ("Do not buy. Not enough value.")

print("This item has a FinDeCa differential of " + str(round(diffValue, 2)))
