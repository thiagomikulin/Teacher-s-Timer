import time

a = time.time()
time.sleep(5)
b = time.time()
print(round(b - a))

{
    'ID':1, 
    'Nome': 'Aula x', 
    'Inicio':'09:00', 
    'Fim':'11:00', 
    'Sessões':[
            {
                'ID':1,
                'Nome':'Sessão 1'
            }
        ]
}