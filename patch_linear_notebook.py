import json
from pathlib import Path

path = Path(r'c:\Users\abhin\Downloads\Car Price Prediction\cardetails.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
updated = False
for cell in nb.get('cells', []):
    if cell.get('cell_type') != 'code':
        continue
    src = ''.join(cell.get('source', []))
    if 'from sklearn.ensemble import RandomForestRegressor' in src:
        cell['source'] = [
            'import matplotlib.pyplot as plt\n',
            'from sklearn.model_selection import train_test_split\n',
            'from sklearn.linear_model import LinearRegression\n',
            'from sklearn.preprocessing import StandardScaler\n',
            'from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error\n',
            'from sklearn.pipeline import Pipeline\n',
            'import numpy as np'
        ]
        updated = True
    if 'model = RandomForestRegressor' in src:
        cell['source'] = [
            "model = Pipeline([\n",
            "    ('scaler', StandardScaler()),\n",
            "    ('lr', LinearRegression())\n",
            "])"
        ]
        updated = True
    if '# Convert numeric features and encode categorical variables for a stronger model' in src:
        if cell['source']:
            cell['source'][0] = '# Convert numeric features and encode categorical variables for linear regression\n'
            updated = True

if not updated:
    raise SystemExit('No matching cells were updated')
path.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding='utf-8')
print('Updated notebook cells successfully')
