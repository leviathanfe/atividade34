# Peça ao usuário um ano e verifique se ele é bissexto. 
# (Um ano é bissexto se for divisível por 4 e não for por 100, ou se for divisível por 400.)

ano = int(input("Insira um ano: "))

if ano % 4 ==0 and ano / 100 != 0:
    print(f"{ano} É Um Ano Bissexto!")
else:
    print(f"{ano} Não É Um Ano Bissexto!")