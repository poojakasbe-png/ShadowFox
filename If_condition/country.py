# 2. Write a program to determine which country a city belongs to. Given list of cities per country

Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"] 
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"] 
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"] 

city_name=input("Enter a City Name:")
if city_name in Australia:
    print(city_name,"is in Australia.")
elif city_name in UAE:
    print(city_name,"is in UAE.")
elif city_name in India:
    print(city_name,"is in India.")
else:
    print(city_name,"was not found in the list of any country.")
