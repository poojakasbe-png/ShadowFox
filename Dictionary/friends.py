# 1. friends

friends=["Alice","Bob","Charlie","David","Elva","Euclid","Newton","Happy"]
name_length=[]

for i in friends:
    length=len(i)
    tuple=(i,length)
    name_length.append(tuple)

print("Original List :",friends)
print("List of tuples : ",name_length)