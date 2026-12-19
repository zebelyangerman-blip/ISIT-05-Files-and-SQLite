"""5.3: pip list и проверка установки учебных зависимостей (минимальные версии >=)."""
from importlib import metadata
import json
import re
import subprocess
import sys

PACKAGES = {'numpy': '2.3.5', 'pandas': '2.2.3', 'seaborn': '0.13.2'}

def _parse_version(text):
    try:
        from packaging.version import Version
        return Version(text)
    except Exception:
        return tuple(int(p) for p in re.findall(r'\d+', text)[:4])

def installed_packages():
    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'list', '--format=json', '--disable-pip-version-check'],
        check=True, capture_output=True, text=True, encoding='utf-8'
    )
    return json.loads(result.stdout)

def verify_installation(package, min_version):
    """Проверяет без скачивания, что пакет установлен и версия >= min_version."""
    try:
        actual = metadata.version(package)
    except metadata.PackageNotFoundError as exc:
        raise RuntimeError(
            f'Пакет {package} не установлен (требуется >= {min_version}). '
            'Выполните python -m pip install -r requirements.txt и перезапустите ядро.'
        ) from exc
    if _parse_version(actual) < _parse_version(min_version):
        raise RuntimeError(
            f'Установлена версия {package}=={actual}, требуется >= {min_version}. '
            'Выполните python -m pip install -r requirements.txt и перезапустите ядро.'
        )
    return actual

if __name__ == '__main__':
    packages = installed_packages()
    print('5.3.1. Фактический результат python -m pip list:')
    for item in packages:
        print(f"{item['name']:<32} {item['version']}")
    for number, (package, min_version) in enumerate(PACKAGES.items(), start=2):
        actual = verify_installation(package, min_version)
        print(f'5.3.{number}. {package}: установлена {actual} (>= {min_version}) — OK.')
    print('Первичная установка в отдельную чистую среду: results/pip_installation.txt.')
