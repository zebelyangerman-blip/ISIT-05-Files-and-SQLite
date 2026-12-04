"""5.7: реальное подключение к локальному хранилищу SQLite."""
from pathlib import Path
import sqlite3

def create_connection(path):
    """Возвращает открытое подключение; вызывающая программа должна закрыть его."""
    return sqlite3.connect(path)

if __name__ == '__main__':
    Path('results').mkdir(exist_ok=True)
    connection = create_connection(Path('results') / 'my_database.sqlite3')
    try:
        result = connection.execute('SELECT 1').fetchone()[0]
        print('Подключение к локальной SQLite выполнено.')
        print('Контрольный запрос SELECT 1:', result)
    finally:
        connection.close()
    print('Подключение закрыто.')
