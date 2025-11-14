# 1. Write a function that takes two arguments, 145 and 'o', and uses the `format` function to return a formatted string. Print the result. Try to identify the representation used. 

def num(value, format_spec):
  
  return format(value, format_spec)

number = 145
specifier = 'o'

result = num(number, specifier)

print("The decimal 145 in octal is:" , result )
print("The representation used is: Octal (Base 8)")
