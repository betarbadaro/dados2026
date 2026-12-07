times = ('Famengo', 'Vasco', 'Botafogo', 'Fluminense', 'América', 'Serrano')
print(tuple(reversed(times)))
print(sorted(times, reverse=True))


times2 = (
    (1,'Famengo'),
    (2,'Vasco') ,
    (3,'Botafogo'), 
    (4,'Fluminense'),
    (5,'América') ,
    (6, 'Serrano')
    )

print(sorted(times2, key=lambda teste:teste[0], reverse=False))

