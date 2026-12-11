# 🐼 Pandas Basics: Data Analysis with Python

A beginner-friendly collection of **Python scripts** for learning **[pandas](https://pandas.pydata.org/)**, Python's most popular data analysis library. The scripts go step by step from creating your first **Series** and **DataFrame** to **filtering**, **sorting**, **grouping**, **handling missing values**, and **reading and writing CSV and Excel files**, using simple real-world data like students, employees, and products.

> 🎯 Great for anyone starting out with data analysis, data science, or machine learning.

---

## 📚 What's Inside

### 📖 Lessons

| # | Script | Topic | Key Concepts |
|---|--------|-------|--------------|
| 1 | `main.py` | Series & DataFrame basics | `pd.Series()`, `pd.DataFrame()` from a dictionary |
| 2 | `series.py` | Series with a custom index | `index=[...]`, accessing values by label |
| 3 | `df_csv.py` | Working with CSV files | `to_csv()`, `read_csv()`, `info()` |
| 4 | `df_excel.py` | Working with Excel files | `to_excel()`, `read_excel()` |
| 5 | `company-emps.py` | Complete DataFrame operations | Selecting, filtering, sorting, new columns, `drop()`, `groupby()`, `unique()`, `fillna()` |

### 📝 Assignments

| Script | Dataset | Tasks |
|--------|---------|-------|
| `Student_Marks_Assignment.py` | 5 students: name, course, marks | Filter by course and marks · Sort · Max and average marks · Count per course · **Assign grades** with `apply()` · Save to CSV and Excel |
| `Products_Asignment.py` | 5 products: category, price, stock | Filter products above ₹10,000 · Sort by price · Count per category · Average price per category · **Add 18% GST** · Final price · Save to CSV |

---

## 🧠 Concepts Covered

| Category | Operations |
|----------|------------|
| 🏗️ **Creating data** | `pd.Series()`, `pd.DataFrame()`, custom indexes |
| 👀 **Viewing data** | `head()`, `tail()`, `info()` |
| 🎯 **Selecting** | One column `df["Name"]`, several columns `df[["Name", "Salary"]]` |
| 🔍 **Filtering** | Conditions, `&` (AND), `\|` (OR) |
| ↕️ **Sorting** | `sort_values()`, `ascending=False`, sorting by several columns |
| ➕ **New columns** | Calculated columns (bonus, GST, final price), `apply()` with a custom function |
| 🗑️ **Removing columns** | `drop(columns=[...])` |
| 📊 **Aggregation** | `groupby()` with `mean()`, `max()`, `min()`, `sum()` |
| 🔢 **Counting** | `value_counts()`, `unique()`, `nunique()` |
| 🩹 **Missing values** | `isnull()`, `fillna()` |
| 💾 **File I/O** | `to_csv()`, `read_csv()`, `to_excel()`, `read_excel()` |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [pandas](https://pandas.pydata.org/) | Data analysis and manipulation |
| [openpyxl](https://openpyxl.readthedocs.io/) | Reading and writing Excel (`.xlsx`) files |

---

## 📁 Project Structure

```
Pandas/
├── main.py                        # 1. Series and DataFrame basics
├── series.py                      # 2. Series with a custom index
├── df_csv.py                      # 3. Write and read CSV
├── df_excel.py                    # 4. Write and read Excel
├── company-emps.py                # 5. Full DataFrame operations (employee data)
├── Student_Marks_Assignment.py    # Assignment: student marks and grades
├── Products_Asignment.py          # Assignment: products, GST, and final price
│
├── students.csv                   # Output of df_csv.py
├── Students.xlsx                  # Output of df_excel.py
├── students1.csv                  # Output of Student_Marks_Assignment.py
├── students1.xlsx                 # Output of Student_Marks_Assignment.py
├── products.csv                   # Output of Products_Asignment.py
└── requirements.txt               # Python dependencies
```

> 💡 The `.csv` and `.xlsx` files are **created by the scripts**, so you can delete them and run the scripts again to regenerate them.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Pandas.git
cd Pandas
```

### 2. Create and activate a virtual environment (optional)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the scripts

Follow the lessons in order, then try the assignments:

```bash
python main.py
python series.py
python df_csv.py
python df_excel.py
python company-emps.py

python Student_Marks_Assignment.py
python Products_Asignment.py
```

The output is printed in the terminal.

---

## 💡 Example Output

**Student grades** (`Student_Marks_Assignment.py`):

```
    Name  Course  Marks Grade
0   Ravi  Python     85     B
1   Sita    Java     90     A
2  Kiran  Python     75     C
3  Rahul  DevOps     60     D
4  Priya  Python     95     A
```

**Products with GST** (`Products_Asignment.py`):

```
    Product  Price      GST  Final Price
0    Laptop  60000  10800.0      70800.0
1     Mouse    500     90.0        590.0
2  Keyboard   1200    216.0       1416.0
3   Monitor  15000   2700.0      17700.0
4   Printer  10000   1800.0      11800.0
```

**Grading scale used:**

| Marks | Grade |
|-------|-------|
| 90+ | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| Below 60 | F |

---

## 🔮 What to Learn Next

- **Merging and joining** DataFrames with `merge()` and `concat()`
- **Pivot tables** with `pivot_table()`
- **Working with dates** using `pd.to_datetime()`
- **Data cleaning**: `dropna()`, `drop_duplicates()`, `rename()`
- **Plotting** directly from pandas with `df.plot()` (pairs well with Matplotlib)
- Analyzing a real dataset from [Kaggle](https://www.kaggle.com/datasets)

---

## 🤝 Contributing

Contributions are welcome! Feel free to add new examples or exercises and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this repo helped you learn pandas, give it a star!
