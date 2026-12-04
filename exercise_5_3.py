"""5.3: pip list и проверка установки закреплённых учебных зависимостей."""
import json
import subprocess
import sys

PACKAGES = {'numpy': '2.3.5', 'pandas': '2.2.3', 'seaborn': '0.13.2'}

def installed_packages():
    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'list', '--format=json', '--disable-pip-version-check'],
        check=True, capture_output=True, text=True, encoding='utf-8'
    )
    return json.loads(result.stdout)

def verify_installation(package, version):
    """Повторный запуск без скачивания: установленная версия должна удовлетворять pin."""
    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'install', '--upgrade', '--no-index',
         f'{package}=={version}', '--disable-pip-version-check'],
        capture_output=True, text=True, encoding='utf-8'
    )
    if result.returncode != 0:
        raise RuntimeError(
            f'Не установлена требуемая версия {package}=={version}. '
            'Выполните python -m pip install -r requirements.txt и перезапустите ядро.'
        )
    return result.returncode

if __name__ == '__main__':
    packages = installed_packages()
    print('5.3.1. Фактический результат python -m pip list:')
    for item in packages:
        print(f"{item['name']:<32} {item['version']}")
    for number, (package, version) in enumerate(PACKAGES.items(), start=2):
        code = verify_installation(package, version)
        print(f'5.3.{number}. {package}=={version}: pip install --upgrade --no-index, код {code}.')
    print('Первичная установка в отдельную чистую среду: results/pip_installation.txt.')
