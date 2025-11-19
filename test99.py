l1={2,7,4}
l2={9,4,2}
l3=list(zip(l1,l2))
print(l3,"\n")


li=[20,70,1000,100]
li2=[80,91,60,500]
for x,y in zip(li,li2[::-1]):
    print(x,y)



comp=['apple','samsung','infosys']
price=[8723,9008,3123]
dic1={comp:price for comp,price in zip(comp,price)}
print(dic1)