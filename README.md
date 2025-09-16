## 1) naklonuj projekt
`git clone https://github.com/lucny/horko-chladno.git`

## 2) přepni do složky
`cd horko-chladno`

## 3) (volitelné, ale doporučené) virtuální prostředí
`python -m venv venv`
### Windows:
`venv\Scripts\activate`
### macOS/Linux:
`source venv/bin/activate`

## 4) instalace externího modulu
`pip install -r requirements.txt`

## 5) spuštění hry
`python main.py`

## 6) vytvoření spustitelného souboru
`pyinstaller --onefile main.py`

