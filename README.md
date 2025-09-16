# 1) naklonuj projekt
git clone https://github.com/lucny/horko-chladno.git

# 2) přepni do složky
cd horko-chladno

# 3) (volitelné, ale doporučené) virtuální prostředí
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

# 4) soubory
# ulož kód jako hot_cold.py a vytvoř requirements.txt (viz výše)

# 5) instalace externího modulu
pip install -r requirements.txt

# 6) spuštění hry
python main.py

# 7) vytvoření spustitelného souboru
pyinstaller --onefile main.py

