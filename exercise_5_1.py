"""5.1: текущий каталог и переход в Desktop в отдельном учебном каталоге."""
from pathlib import Path
import os
import subprocess
import tempfile

def terminal_demo():
    """Реальные команды оболочки; рабочий каталог вызывающей программы неизменен."""
    with tempfile.TemporaryDirectory(prefix='module05_terminal_') as temp:
        base = Path(temp)
        (base / 'Desktop').mkdir()
        if os.name == 'nt':
            first = subprocess.check_output(['cmd', '/c', 'cd'], cwd=base, text=True).strip()
            second = subprocess.check_output(
                ['cmd', '/c', 'cd Desktop && cd'], cwd=base, text=True
            ).strip()
        else:
            first = subprocess.check_output(['pwd'], cwd=base, text=True).strip()
            second = subprocess.check_output(
                ['sh', '-c', 'cd Desktop && pwd'], cwd=base, text=True
            ).strip()
        if Path(first).resolve() != base.resolve():
            raise RuntimeError('Команда определения каталога вернула неожиданный результат.')
        if Path(second).resolve() != (base / 'Desktop').resolve():
            raise RuntimeError('Переход в Desktop не выполнен.')
        # Показываем только положение внутри учебного каталога, без путей сервера.
        return {'before': '.', 'after': Path(second).relative_to(base).as_posix()}

if __name__ == '__main__':
    result = terminal_demo()
    print('5.1. Учебный каталог, не рабочий стол компьютера студента.')
    print('1. Начальное положение:', result['before'])
    print('2. После команды cd Desktop:', result['after'])
    print('Обе команды реально выполнены; полный временный путь не публикуется.')
