# Coffee Shop Sales Analysis

A comprehensive data analysis project examining 60 days of coffee shop sales data to identify trends, opportunities, and actionable recommendations for improving profitability, efficiency, and customer satisfaction.

## Project Overview

This analysis examines realistic coffee shop transaction data including:
- Date, time, and product information
- Sales, costs, and profit metrics
- Payment methods and customer behavior
- Staffing and operations data
- Discount and promotion impact

## Key Findings

### Financial Performance (60 Days)
- **Total Revenue:** $18,304.21
- **Total Profit:** $13,901.31
- **Profit Margin:** 75.9%
- **Average Daily Revenue:** $305.07
- **Total Transactions:** 4,119

### Top Products by Revenue
1. Avocado Toast: $4,139.25
2. Latte: $2,580.75
3. Cappuccino: $2,488.50

### Peak Business Times
- **Busiest Hours:** 9-10am, 12-1pm, 3-4pm (40% of daily revenue)
- **Best Day:** Saturday ($3,379.37)
- **Slowest Day:** Sunday ($1,897.01)

### Customer Behavior
- Average items per transaction: 1.53
- Card payments: 49.5%
- Cash payments: 30.9%
- Mobile Pay: 19.5%

## Files

- `coffee_shop_analysis.ipynb` - Main Jupyter notebook with complete analysis, visualizations, and insights
- `coffee_shop_data.py` - Python script for generating realistic coffee shop data
- `README.md` - This file

## Key Recommendations

### Quick Wins (This Week)
1. **Reduce Discounting** - Redirect to promotion days instead
2. **Optimize Peak Hour Staffing** - Ensure 2+ staff during 8-10am, 12-1pm, 3-4pm
3. **Push High-Margin Items** - Feature Avocado Toast, Matcha Latte, Granola Bowl

### Medium-Term (2-4 Weeks)
- Discontinue or reposition low-selling products
- Create weekend-specific menu items
- Improve Sunday performance with brunch specials

### Long-Term (1-3 Months)
- Implement loyalty program with mobile app
- Optimize menu based on data insights
- Improve cost management and supplier negotiations

## Analysis Sections

The Jupyter notebook includes:
1. **Sales Performance** - Top/low-selling products, daily/weekly trends, peak hours
2. **Revenue & Profitability** - Financial metrics, margin analysis, discount impact
3. **Customer Behavior** - Transaction analysis, product combinations, payment methods
4. **Operations & Staffing** - Staff performance, peak hour analysis
5. **Key Insights** - Summary of findings and metrics
6. **Actionable Recommendations** - Prioritized list of improvements
7. **Executive Summary** - Non-technical overview for business owner

## Technologies Used

- Python 3.14+
- Pandas - Data manipulation and analysis
- NumPy - Numerical computing
- Matplotlib - Data visualization
- Seaborn - Statistical visualization
- Jupyter Notebook - Interactive analysis environment

## Setup & Usage

1. Clone the repository:
```bash
git clone https://github.com/Sparrowtiam/NaiORME.git
cd project1
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install pandas numpy jupyter matplotlib seaborn
```

4. Run the analysis:
```bash
jupyter notebook coffee_shop_analysis.ipynb
```

## Author

Analysis by: Sparrowtiam

## License

This project is available under the MIT License.

---

**Note:** The data in this analysis is synthetic/simulated and based on realistic coffee shop patterns. Actual business decisions should be validated with your real transaction data.
