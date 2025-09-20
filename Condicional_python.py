

#simples
x = 10

print("Bom dia")

if x < 0:

    print("Boa tarde")

print("Boa noite")

#composta
hora: int

hora = input("Digite uma horario:")

if int(hora) < 12:
    print("Bom dia!")
else:
    print("Boa Tarde")

#Encadeamento

hora = int(input("Digite uma nova hora do dia"))
if int(hora) < 12:
    print("Bom dia")
elif hora < 18:
    print("Bom tarde")
else:
    print("Boa noite!") 
