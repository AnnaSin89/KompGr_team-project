# KompGr_team-project — Software Renderer

Задание №4 по компьютерной графике. Python **3.14.3**.

Это общий каркас, а не готовый рендер. Алгоритмы с `NotImplementedError` реализуют их владельцы. `main.py` пока только выводит сообщение; GUI ещё нет.

Единый источник контрактов и обязанностей — [ARCHITECTURE.md](ARCHITECTURE.md).

## Установка

Установите Python 3.14.3 с Tkinter. Проверьте `python --version` (Windows) или `python3 --version` (macOS).

Windows (PowerShell, активация не нужна):

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python.exe --version
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m tkinter
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe main.py
```

macOS (при условии, что `python3.14` указывает на 3.14.3):

```bash
python3.14 -m venv .venv
.venv/bin/python --version
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m tkinter
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python main.py
```

Закройте тестовое окно Tkinter перед следующей командой. Если версия не 3.14.3, исправьте установку Python.

После активации окружения тесты отдельной части: `python -m unittest discover -s tests/test_math -v` (аналогично `test_interface`, `test_renderer`). Тесты каркаса не проверяют отсутствующие алгоритмы.

## Git

Аня (FGC), как предлагаемый координатор первого коммита, проверяет удалённый репозиторий, копирует содержимое каркаса в чистый клон, проверяет тесты и делает первый коммит в main. Остальные получают именно этот коммит; каждый создаёт собственную ветку из main. Не загружайте архив как отдельный файл и не коммитьте .venv.

```bash
git clone https://github.com/AnnaSin89/KompGr_team-project.git
cd KompGr_team-project
# Скопировать сюда содержимое каркаса, включая скрытые файлы.
git status
git add .
git diff --cached --stat
git commit -m "Initialize shared project scaffold and architecture"
git branch -M main
git push -u origin main
```

Команды первого коммита выполняет только один человек и только если репозиторий всё ещё пуст. Если появилась история, сначала согласуйте изменения, не перезаписывайте её.

После первого push каждый участник клонирует репозиторий (или обновляет уже существующий клон). Из актуального main создаёт только свою ветку:

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/interface
# Вика: feature/interface; Лиана: feature/math; Аня: feature/render
# Затем push своей ветки, например:
git push -u origin feature/interface
```

Не используйте `--force`. Регулярно делайте `git fetch origin` и `git merge origin/main` в своей ветке, предварительно сохранив работу. Изменения в main — через Pull Request и проверку тестов.
