# Power BI / Tableau Guide

## Dashboard pages
1. Executive Overview: KPI cards, monthly inflow vs outflow, closing balance trend.
2. Transaction Analysis: category mix, transaction count, top 10 inflows/outflows.
3. Liquidity Analysis: balance trend, negative-balance periods, net cash-flow trend.

## Power BI DAX
```DAX
Total Transactions = COUNTROWS('Cleaned Data')
Total Inflow = SUM('Cleaned Data'[Credit])
Total Outflow = SUM('Cleaned Data'[Debit])
Net Cash Flow = [Total Inflow] - [Total Outflow]
Average Transaction = DIVIDE([Total Inflow] + [Total Outflow], [Total Transactions])
Closing Balance = MAX('Cleaned Data'[Balance_Signed])
Lowest Balance = MIN('Cleaned Data'[Balance_Signed])
```

## Tableau calculated fields
Net Cash Flow: `SUM([Credit]) - SUM([Debit])`
Transaction Count: `COUNT([Voucher_No])`
Inflow: `IF [Transaction_Type] = "Inflow" THEN [Credit] END`
Outflow: `IF [Transaction_Type] = "Outflow" THEN [Debit] END`

## Business story
April was the main liquidity-pressure month because outflows exceeded inflows substantially and the signed balance moved below zero. May showed a strong recovery, with positive net cash flow and a positive closing balance.
