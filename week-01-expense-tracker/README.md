# Expense tracker · SkillMe Week 1

This terminal program summarises 18 fictional expenses in Indian rupees.
It uses Python 3.8+ and the standard library. No packages are required.

## Run

Open a terminal in this folder and run:

```sh
python3 main.py
```

Run `python3 -m unittest -v` to check the calculations and CSV validation.

Choose 1 for all entries, 2 for category totals, 3 for the largest expense,
4 to quit or 5 for monthly totals.

## Try your own data

Edit `data/expenses.csv` and restart the program. Keep the header
`date,category,description,amount`. Use YYYY-MM-DD dates and non-negative
amounts with up to two decimal places without currency symbols. Monthly grouping uses the first seven
characters of each date.

The sample totals should add up to INR 5,028.00 in both views.
The largest expense is a Python textbook costing INR 799.00.


## Sample reports

Each block represents about five percentage points of spending. Percentages are rounded independently.

### Category totals (option 2)

```text
Category                  INR    Share   Spending share
-----------------------------------------------------------
Bills                1,097.00    21.8%   ████
Food                 1,412.00    28.1%   ██████
Leisure                430.00     8.6%   ██
Study                  984.00    19.6%   ████
Travel               1,105.00    22.0%   ████
Total spent: INR 5,028.00
```

### Biggest expense (option 3)

```text
Date         Category     Description                   INR
-----------------------------------------------------------
2026-11-10   Study        Python textbook            799.00
```

### Monthly totals (option 5)

```text
Month                     INR    Share   Spending share
-----------------------------------------------------------
2026-10              1,500.25    29.8%   ██████
2026-11              1,893.25    37.7%   ████████
2026-12              1,634.50    32.5%   ███████
Total spent: INR 5,028.00
```

### All expenses (option 1)

```text
Date         Category     Description                   INR
-----------------------------------------------------------
2026-10-02   Food         Campus lunch                85.50
2026-10-04   Travel       Bus pass                   350.00
2026-10-08   Study        Notebooks                  120.00
2026-10-12   Bills        Mobile recharge            299.00
2026-10-16   Food         Groceries                  465.75
2026-10-25   Leisure      Movie ticket               180.00
2026-11-01   Travel       Auto ride                   90.00
2026-11-05   Food         Tea and snacks              45.00
2026-11-10   Study        Python textbook            799.00
2026-11-14   Bills        Internet                   499.00
2026-11-20   Food         Dinner                     210.25
2026-11-28   Leisure      Badminton court            250.00
2026-12-02   Study        Printing                    65.00
2026-12-06   Travel       Train ticket               625.00
2026-12-11   Food         Groceries                  510.50
2026-12-15   Bills        Mobile recharge            299.00
2026-12-19   Food         Campus lunch                95.00
2026-12-22   Travel       Bus fare                    40.00
Total spent: INR 5,028.00
```
