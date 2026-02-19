# 💰 Expense Tracker with Data Analysis

A beginner-friendly Python expense tracking application featuring data analysis and visualization capabilities. Track your daily expenses, analyze spending patterns, and visualize your financial data with interactive charts.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-Database-orange.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-red.svg)

## 📋 Table of Contents
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Screenshots](#screenshots)
- [What I Learned](#what-i-learned)
- [Future Enhancements](#future-enhancements)

## ✨ Features

### Core Functionality
- ✅ **Add Expenses** - Record daily expenses with date, category, description, and amount
- ✅ **View Expenses** - Display all expenses or filter by month
- ✅ **Categorization** - Organize expenses into 7 categories (Food, Travel, Shopping, Bills, Entertainment, Health, Other)

### Data Analysis (Pandas)
- 📊 **Monthly Summary** - Total expenses, transaction count, average, highest, and lowest spending
- 📈 **Category Analysis** - Breakdown of spending by category with totals and averages
- 🔥 **Highest Spending Category** - Automatically identifies your biggest expense category
- 💾 **CSV Export** - Export all data for external analysis

### Visualizations (Matplotlib)
- 🥧 **Pie Chart** - Expense distribution by category
- 📊 **Bar Chart** - Category-wise spending comparison
- 📉 **Line Chart** - Monthly spending trends over time

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.13** | Core programming language |
| **SQLite3** | Lightweight database for data storage |
| **Pandas** | Data analysis and manipulation |
| **Matplotlib** | Data visualization and chart generation |

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/expense-tracker.git
   cd expense-tracker
   ```

2. **Install required packages**
   ```bash
   pip install pandas matplotlib
   ```
   
   Or use requirements.txt:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

## 🚀 Usage

### Main Menu Options

```
1. Add New Expense       - Record a new expense
2. View All Expenses     - Display all recorded expenses
3. View Monthly Expenses - Filter expenses by month
4. Monthly Summary       - Get detailed monthly statistics
5. Category Analysis     - Analyze spending by category
6. Generate Charts       - Create visual representations
7. Export to CSV         - Export data for external use
8. Exit                  - Close the application
```

### Example Workflow

1. **Adding an Expense**
   ```
   Select option: 1
   Date: 2024-02-18 (or press Enter for today)
   Category: 1 (Food)
   Description: Lunch at restaurant
   Amount: 450
   ```

2. **Viewing Monthly Summary**
   ```
   Select option: 4
   Year: 2024
   Month: 2
   
   Output:
   - Total Expenses: ₹15,450
   - Transactions: 23
   - Average: ₹671.74
   - Highest: ₹2,500
   - Lowest: ₹50
   ```

3. **Generating Visualizations**
   ```
   Select option: 6
   
   Creates:
   - category_pie_chart.png
   - category_bar_chart.png
   - monthly_trend.png
   ```

## 📁 Project Structure

```
expense-tracker/
│
├── main.py                 # Main application entry point
├── database.py             # SQLite database operations
├── expense_manager.py      # Expense CRUD operations
├── analytics.py            # Pandas data analysis
├── visualizations.py       # Matplotlib chart generation
├── config.py              # Configuration settings
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
└── Generated Files:
    ├── expenses.db             # SQLite database (auto-created)
    ├── expenses_report.csv     # Exported data
    ├── category_pie_chart.png  # Pie chart
    ├── category_bar_chart.png  # Bar chart
    └── monthly_trend.png       # Trend line chart
```

## 🗄️ Database Schema

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    amount REAL NOT NULL
);
```

### Sample Data
| id | date | category | description | amount |
|----|------|----------|-------------|--------|
| 1 | 2024-02-18 | Food | Lunch | 450.00 |
| 2 | 2024-02-18 | Travel | Uber | 200.00 |
| 3 | 2024-02-17 | Shopping | Books | 850.00 |

## 📸 Screenshots

### Main Menu
```
🎯 Welcome to Expense Tracker!
==================================================
       EXPENSE TRACKER - MAIN MENU
==================================================
1. Add New Expense
2. View All Expenses
...
```

### Category Analysis Output
```
--- Category-wise Analysis ---
Category         Total        Count    Average
Food            ₹5,450.00    12       ₹454.17
Travel          ₹3,200.00    8        ₹400.00
Shopping        ₹2,800.00    3        ₹933.33

🔥 Highest Spending Category: Food (₹5,450.00)
```

## 📚 What I Learned

This project helped me understand:

### Python Fundamentals
- ✅ Object-Oriented Programming (Classes and Methods)
- ✅ File organization and modular code structure
- ✅ Error handling and user input validation
- ✅ Working with dates and datetime module

### Database Management
- ✅ SQLite database creation and management
- ✅ SQL queries (SELECT, INSERT, WHERE, LIKE, ORDER BY)
- ✅ Database connections and cursor operations
- ✅ Data persistence and retrieval

### Data Analysis with Pandas
- ✅ Creating DataFrames from database queries
- ✅ Data aggregation (groupby, sum, mean, count)
- ✅ Filtering and sorting data
- ✅ Exporting data to CSV format

### Data Visualization with Matplotlib
- ✅ Creating pie charts, bar charts, and line graphs
- ✅ Customizing chart appearance (colors, labels, titles)
- ✅ Saving figures as image files
- ✅ Data presentation best practices

### Software Development
- ✅ Menu-driven application design
- ✅ Separation of concerns (database, logic, visualization)
- ✅ Code documentation and comments
- ✅ Version control with Git

## 🚀 Future Enhancements

- [ ] **Budget Alerts** - Set category-wise budgets and get warnings
- [ ] **Recurring Expenses** - Auto-detect subscriptions and recurring payments
- [ ] **Spending Predictions** - ML-based spending forecasts
- [ ] **Multi-currency Support** - Handle different currencies
- [ ] **GUI Interface** - Tkinter or PyQt desktop application
- [ ] **Web Dashboard** - Flask/Django web interface
- [ ] **Mobile App** - React Native or Flutter mobile version
- [ ] **Receipt Scanner** - OCR to extract data from receipt images
- [ ] **Cloud Sync** - Backup data to cloud storage
- [ ] **Multi-user Support** - Family expense tracking

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Name](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Built as my first Python project to learn data analysis
- Inspired by personal finance management needs
- Thanks to the Python, Pandas, and Matplotlib communities

---

⭐ **If you found this project helpful, please give it a star!** ⭐
