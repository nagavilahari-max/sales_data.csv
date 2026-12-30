# Excel Formulas & Pivot Table Guide (Project 01)

- **Top Region (assuming `region` in `C2:C601`, `profit` in `I2:I601`):**
  `=INDEX(C2:C601, MATCH(MAX(SUMIF(C2:C601, UNIQUE(C2:C601), I2:I601)), SUMIF(C2:C601, UNIQUE(C2:C601), I2:I601), 0))`
- **Most Profitable Product (Pivot Table):** Drag `product` to Rows, `profit` to Values (`Sum`), sort descending, and read row 1.
- **Weakest Months (Pivot Table):** Group `order_date` by **Months**, sort ascending by `Sum of profit`, and highlight the bottom 3 with Conditional Formatting.
