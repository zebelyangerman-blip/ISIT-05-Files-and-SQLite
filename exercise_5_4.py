"""5.4: чтение текстового файла по строкам с явной кодировкой UTF-8."""
from pathlib import Path

def read_lines(path):
    lines = []
    with Path(path).open('r', encoding='utf-8') as file:
        for line in file:
            lines.append(line.rstrip('\r\n'))
    return lines

if __name__ == '__main__':
    for line in read_lines(Path('data') / 'txt_file.txt'):
        print(line)
