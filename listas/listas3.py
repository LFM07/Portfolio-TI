
banheiro = ["sabonete", 'agua', 'chuveiro', 'vaso', 5 ,6, 7, 8]


for item in banheiro:
    
    print(item)

item1, item2, item4, *outros = banheiro

print(item4)
print(outros)

#escolhe o que printar desta forma