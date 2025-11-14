# 2. Tracking expenses of me and my partner

my_expenses={"Hotel":1200,"Food":800,"Transportation":500,"Attractions":300,"Miscellaneous":200}
partner_expenses = {"Hotel": 1000, "Food": 900, "Transportation": 600, "Attractions": 400, "Miscellaneous": 150}

print("My expenses :",my_expenses)
print("Partner's Expenses :",partner_expenses)
my_total_expense=sum(my_expenses.values())
partner_total_expense=sum(partner_expenses.values())

print("My total expense:" ,my_total_expense)
print("My partner's total expense :" ,partner_total_expense)

if my_total_expense > partner_total_expense:
    print("You spent more overall by",(my_total_expense - partner_total_expense),".")
elif partner_total_expense > my_total_expense:
    print("Your partner spent more overall by",(partner_total_expense - my_total_expense),".")
else:
    print("You both spent the same amount overall.")



max_diff = 0
max_diff_category = ""

for category in my_expenses.keys():
    
    diff = abs(my_expenses[category] - partner_expenses[category])

    if diff > max_diff:
        max_diff = diff
        max_diff_category = category

print("Largest spending difference of",max_diff,"is in the category:" ,max_diff_category)