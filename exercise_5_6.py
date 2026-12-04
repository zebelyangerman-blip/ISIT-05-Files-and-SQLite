"""5.6: словарь to_json, сериализация в JSON и проверка чтением."""
from pathlib import Path
import json

STUDENTS = ['Ilya', 'Galina', 'Igor']
MARKS = [1, 2, 3]

def save_json(path, students, marks):
    if len(students) != len(marks):
        raise ValueError('Количество студентов и оценок должно совпадать.')
    to_json = {'students': list(students), 'marks': list(marks)}
    with Path(path).open('w', encoding='utf-8') as file:
        json.dump(to_json, file, ensure_ascii=False, indent=2)
        file.write('\n')
    return to_json

if __name__ == '__main__':
    Path('results').mkdir(exist_ok=True)
    to_json = save_json(Path('results') / 'to_json.json', STUDENTS, MARKS)
    print(to_json)
    print('Файл results/to_json.json создан.')
