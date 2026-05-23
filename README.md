# Car Price Prediction Using Machine Learning

## Project Overview

This project is a Machine Learning based Car Price Prediction system developed using Python, Pandas, NumPy, Matplotlib, Seaborn, and Scikit-Learn.

The model predicts the selling price of a used car based on various features such as:

- Car Brand
- Manufacturing Year
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission Type
- Owner Type
- Mileage
- Engine Capacity
- Max Power
- Number of Seats

The project includes:

- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Data Visualization
- Feature Engineering
- Linear Regression Model
- Model Evaluation
- Prediction System
- Model Saving using Pickle

---

# Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn
- Jupyter Notebook

---

# Dataset

The dataset contains information about used cars and their selling prices.

Dataset Features:

| Feature | Description |
|---|---|
| name | Car Brand |
| year | Manufacturing Year |
| selling_price | Car Selling Price |
| km_driven | Kilometers Driven |
| fuel | Fuel Type |
| seller_type | Seller Type |
| transmission | Transmission Type |
| owner | Ownership History |
| mileage | Car Mileage |
| engine | Engine Capacity |
| max_power | Maximum Power |
| seats | Number of Seats |

---

# Data Preprocessing

The following preprocessing steps were performed:

- Removed unnecessary columns
- Removed null values
- Removed duplicate records
- Cleaned mileage, engine, and max_power columns
- Converted categorical data into numerical format
- Removed outliers
- Applied feature scaling

---

# Data Visualization

The following visualizations were created using Matplotlib and Seaborn:

- Correlation Heatmap
- Selling Price Distribution
- Fuel Type Countplot
- Mileage vs Selling Price
- Year vs Selling Price
- Actual vs Predicted Price Graph
- Residual Plot

---

# Machine Learning Model

## Linear Regression

The Linear Regression model was trained using Scikit-Learn.

### Model Workflow

1. Data Cleaning
2. Feature Engineering
3. Train-Test Split
4. Feature Scaling
5. Model Training
6. Prediction
7. Accuracy Evaluation

---

# Model Accuracy

The model achieved an R² Score of approximately:

```python
0.63+
```

After preprocessing and optimization, the performance improved significantly.

---

# Project Structure

```bash
Car-Price-Prediction/
│
├── cardata.csv
├── Car_Price_Prediction.ipynb
├── model.pkl
├── README.md
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Car-Price-Prediction.git
```

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

Run the Jupyter Notebook:

```bash
jupyter notebook
``
# License

This project is open-source and available under the MIT License.
