# sysmon
Sysmon to lekki monitor zasobów systemowych skierowany głównie na system macOS. Ten program włącza się z poziomu terminala i za pomocą argumentów decyduje się o tym, co chce się dostać.

## Instalacja
1. Skopiuj repozytorium na dysk:
```bash
git clone https://github.com/LukinewPL/sysmon.git
```
2. Zainstaluj zależności:
```bash
pip install -r requirements.txt
```
## Użycie
Uruchom program z jednym z argumentów: 
- info (informacje o systemie),
```bash
python3 sysmon.py info
``` 
- network (informacje o połączeniu z internetem),
```bash
python3 sysmon.py network
```
- resources (zasoby systemowe),
```bash
python3 sysmon.py resources
```
- --help (pomoc).
```bash
python3 sysmon.py --help
```
## Przykładowy screenshot
![Przykładowy screenshot](assets/screenshot.png)

## Przyszłe aktualizacje:
- wykrywanie i wypisywanie temperatury na pozostałych systemach operacyjnych