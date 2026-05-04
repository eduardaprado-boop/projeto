#lista usa colchete [] e é mutavel
#fruta=["maçã","banana","melancia","abacaxi"]
#fruta.append("Uva") # adiciona um elemento
#print (fruta)
#del fruta[0] #deleta - passa a fruta anterior para frente, não deixa o valor vazio
#fruta.pop(3) #deleta
#fruta.remove("banana") #deleta
#fruta.pop() #remove só o ultimo
#print(fruta)

#fruta=["maçã","banana","melancia","abacaxi"]
#teste=str(input("Digite uma fruta:"))
#if teste in fruta:
#    fruta.remove(teste)
#    print(fruta)

#num=[7,5,3,0,9,6]
#num.sort()#ordem crescente
#print(num)
#num.sort(reverse=True)#ordem decrescente
#print(num)
#num2=sorted(num)
#print(num2)

frutas=["banana","maçã","laranja","abacaxi"]
#maior=max(frutas)# mais longe do A
#menor=min(frutas)# mais próxima do A
#print(f'maior: {maior} e menor: {menor}')

maior=max(frutas,key=len)
menor=min(frutas,key=len)
print(f'maior: {maior} e menor: {menor}')

