<div align="center">

# 📒 Gradebook CLI

**Records student marks in a JSON file and shows a ranking by average.**

<a href="https://github.com/fifthdivisionghost/gradebook-cli/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/gradebook-cli/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-f59e0b?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-f59e0b?style=flat-square">

<img src="assets/demo.svg" alt="Gradebook CLI running in a terminal">

</div>

## ✨ Features

- Add marks per student, saved to `grades.json` after every entry
- Ranking by average, with ties in name order
- Rejects empty names, marks outside 0-100 and broken JSON files

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/gradebook-cli.git
cd gradebook-cli
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Dictionaries` · `JSON files` · `Custom exceptions` · `try / except / else` · `Lambda sorting`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`gradebook.py`](gradebook.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_gradebook.py`](test_gradebook.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
