import os
import shutil

# 1. Criar a pasta
os.makedirs('pasta_original', exist_ok=True)

# 2. Criar 5 arquivos .txt
for i in range(5):
    with open(f'pasta_original/arquivo_{i}.txt', 'w') as f:
        f.write(f'Este é o arquivo {i}')

# 3. Criar nova pasta e mover arquivos
os.makedirs('pasta_destino', exist_ok=True)

for i in range(5):
    shutil.move(f'pasta_original/arquivo_{i}.txt', f'pasta_destino/arquivo_{i}.txt')

# 4. Deletar a pasta original
os.rmdir('pasta_original')