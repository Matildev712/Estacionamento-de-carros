# Car Park Management System

A command-line application to manage several car parks: registering vehicles, parking and removing cars, and showing occupancy statistics with charts.

> Programming · BSc in Data Science, ISCTE · 2024/25 · Individual project

## Features
- Object-oriented design with `Veiculo` (vehicle) and `Parque` (car park) classes.
- Vehicles loaded from a text file into a dictionary indexed by licence plate.
- Create and remove car parks, park and remove vehicles, and manage each car park through an interactive coloured menu.
- Statistics and information about each car park, with bar and circle charts.

## How to run
```bash
pip install rich matplotlib numpy
cd src
python Gestão_de_parques_main_T4.py
```

## Repository structure
```
src/Class_veiculo_T1.py              Vehicle class
src/Class_parque_T3.py               Car park class
src/Gestão_de_parques_main_T4.py     main menu (entry point)
src/Gestão_de_parque_T5.py           management of a single car park
src/Estatisticas_e_informacoes_T6.py statistics and charts
src/registo.txt                      sample vehicle records
```

## Tech stack
Python · object-oriented programming · rich · matplotlib · NumPy
