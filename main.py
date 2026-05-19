import pandas as pd

dados = {
  'Nome' : ['Ana', 'Eduarda', 'Gustavo', 'Heloisa', 'Jorge', 'Kaio', 'Lucas', 'Maria', 'Nicolas', 'Reymond'],
  'Idade' : [16, 17, 16, 16, 16, 16, 16, 17, 17, 17]
}

df = pd.DataFrame(dados)
print(df)

media = df['Idade'].mean()
print(f'Média: {media}')

mediana = df['Idade'].median()
print(f'Mediana: {mediana}')

moda = df['Idade'].mode()
print(f'Moda: {moda}')

desvio = df['Idade'].std()
print(f'Desvio padrão: {desvio}')

variancia = df['Idade'].var()
print(f'Variância: {variancia}')

minimo = df['Idade'].min()
print(f'Mínimo: {minimo}')

maximo = df['Idade'].max()
print(f'Máximo: {maximo}')

amplitude = maximo - minimo
print(f'Amplitude: {amplitude}')