# Expense Tracker Flowchart

```mermaid
flowchart TD
    A[Start Application] --> B[Initialize SQLite Database]
    B --> C[Dashboard]
    C --> D[Transaction Management]
    C --> E[Category Management]
    C --> F[Budget Tracking]
    C --> G[Reports]
    D --> D1[Add Income or Expense]
    D --> D2[Update Transaction]
    D --> D3[Delete Transaction]
    D --> D4[Search and View Records]
    E --> E1[Add Income Category]
    E --> E2[Add Expense Category]
    F --> F1[Set Monthly Budget]
    F --> F2[Compare Budget with Spending]
    G --> G1[Monthly Summary]
    G --> G2[Expense by Category]
```
