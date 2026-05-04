#TUPLA
fruta=('maçã','banana','abacaxi','uva')
fruta2=('laranja','morango','melancia')
fruta3=fruta + fruta2
print(fruta3)


c=('maçã','banana','abacaxi','uva')
print(fruta3)
for c in fruta3:
    print(c)

#sorted deixa em lista e ordem alfabetica
fruta3 = ('maça','banana','abacaxi','uva')
print(fruta3)
print(sorted(fruta3))

#index mostra a posição count mostra a quantidade
fruta3 = ('maça','banana','abacaxi','uva')
print(fruta3)
print(sorted(fruta3))
print(fruta3.index('banana'))
print(fruta3.count('banana'))

#tupla numeros max mostra o numero maior, min o nuemro menor, sum mostra a soma
numeros=(5,7,8,2,1,12,50)
maior=max(numeros)
menor=min(numeros)
soma=sum(numeros)


#desafio
numero1=('digite um numero')
numero2=('digite um numero')
numero3=('digite um numero')
numero4=('digite um numero')
numero5=('digite um numero')
numeros=[numero1,numero2,numero3,numero4,numero5]
maior=max(numeros)
print(maior)
