"""Проверки исходных примеров, файловых форматов и ошибок подключения."""
from pathlib import Path
import csv
import hashlib
import json
import os
import sqlite3
import tempfile
import unittest

from exercise_5_1 import terminal_demo
from exercise_5_4 import read_lines
from exercise_5_5 import read_rows
from exercise_5_6 import save_json, STUDENTS, MARKS
from exercise_5_7 import create_connection

class FileExercises(unittest.TestCase):
    def test_terminal_changes_only_child_directory(self):
        before = Path.cwd()
        self.assertEqual(terminal_demo(), {'before': '.', 'after': 'Desktop'})
        self.assertEqual(Path.cwd(), before)

    def test_text_source(self):
        self.assertEqual(read_lines('data/txt_file.txt'), ['Строка 1', 'Строка 2', 'Строка 3'])

    def test_text_empty_file(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'empty.txt'
            path.write_text('', encoding='utf-8')
            self.assertEqual(read_lines(path), [])

    def test_text_preserves_blank_lines_and_spaces(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'text.txt'
            path.write_text(' first \n\nпоследняя', encoding='utf-8')
            self.assertEqual(read_lines(path), [' first ', '', 'последняя'])

    def test_missing_text_file(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(FileNotFoundError):
                read_lines(Path(temp) / 'missing.txt')

    def test_titanic_original(self):
        rows = read_rows('data/titanic.csv')
        self.assertEqual(len(rows), 892)
        self.assertEqual(len(rows[0]), 12)
        self.assertTrue(all(len(row) == 12 for row in rows))
        self.assertEqual(rows[0][0], 'PassengerId')
        self.assertEqual(rows[1][0], '1')
        self.assertEqual(rows[-1][0], '891')
        metadata = json.loads(Path('data/source.json').read_text(encoding='utf-8'))
        self.assertEqual(hashlib.sha256(Path('data/titanic.csv').read_bytes()).hexdigest(), metadata['titanic_sha256'])

    def test_csv_quoted_comma_and_multiline(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'quoted.csv'
            for newline in ('\n', '\r\n'):
                with self.subTest(newline=newline):
                    quoted_csv = '\ufeffname,note\n"A, B","line 1\nline 2"\n'.replace('\n', newline)
                    path.write_bytes(quoted_csv.encode('utf-8'))
                    self.assertEqual(read_rows(path), [['name', 'note'], ['A, B', f'line 1{newline}line 2']])

    def test_json_source_roundtrip(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'example.json'
            value = save_json(path, STUDENTS, MARKS)
            self.assertEqual(json.loads(path.read_text(encoding='utf-8')), value)
            self.assertEqual(value, {'students': ['Ilya', 'Galina', 'Igor'], 'marks': [1, 2, 3]})

    def test_json_cyrillic_and_empty(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'example.json'
            save_json(path, ['Анна'], [5])
            self.assertIn('Анна', path.read_text(encoding='utf-8'))
            self.assertEqual(save_json(path, [], []), {'students': [], 'marks': []})

    def test_json_length_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'example.json'
            with self.assertRaises(ValueError):
                save_json(path, ['A'], [])
            self.assertFalse(path.exists())

    def test_sqlite_real_connection_and_close(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'check.sqlite3'
            connection = create_connection(path)
            self.assertEqual(connection.execute('SELECT 1').fetchone(), (1,))
            self.assertTrue(path.exists())
            connection.close()
            with self.assertRaises(sqlite3.ProgrammingError):
                connection.execute('SELECT 1')

    def test_sqlite_invalid_path(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(sqlite3.OperationalError):
                create_connection(Path(temp) / 'missing' / 'check.sqlite3')

if __name__ == '__main__':
    unittest.main()
