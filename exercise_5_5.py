"""5.5: чтение каждой записи CSV стандартным модулем csv и циклом for."""
from pathlib import Path
import csv

def read_rows(path):
    rows = []
    with Path(path).open('r', encoding='utf-8-sig', newline='') as file:
        my_reader = csv.reader(file)
        for row in my_reader:
            rows.append(row)
    return rows

if __name__ == '__main__':
    rows = read_rows(Path('data') / 'titanic.csv')
    for row in rows:
        print(row)
    print(f'Всего записей с заголовком: {len(rows)}; пассажиров: {len(rows) - 1}.')
