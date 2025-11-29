#  3. Write a program to check if two cities belong to the same country. Ask the user to enter two cities and print whether they belong to the same country or not. 
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"] 
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"] 
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"] 

city_1=input("Enter the first city:")
city_2=input("Enter the second city:")

if city_1 in Australia and city_2 in Australia:
    print(city_1,"and",city_2,"both are in Australia." )
elif city_1 in UAE and city_2 in UAE:
    print(city_1,"and",city_2,"both are in UAE." )
elif city_1 in India and city_2 in India:
    print(city_1,"and",city_2,"both are in India." )
else:
    print(city_1,"and",city_2,"both are in different countries.")






