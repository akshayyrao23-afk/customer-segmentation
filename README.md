# Customer Segmentation Report (RFM Analysis)

Who are the best customers, and who is slipping away?

![Dashboard](dashboard.png)

## Tools
Python (pandas), Power BI

## Data
[Online Retail, UCI](https://archive.ics.uci.edu/dataset/352/online+retail)

## Method
Removed missing customer IDs, returns, invalid prices and duplicates.
Scored 4,338 customers on recency, frequency and monetary value.

## Findings
| Segment | Customers | Revenue share | Action to test |
|---|---|---|---|
| Best customers | 1,312 | 73% | Loyalty rewards |
| At risk | 655 | 12% | Win-back offers |
| Inactive | 1,514 | 9% | Low-cost emails |
| New or occasional | 655 | 6% | Second-purchase offer |
| Regular | 202 | 1% | Add-on suggestions |

## Limitations
Segment rules are my own choices, and the actions are untested.

## How to run
1. Save the file as `data/Online Retail.xlsx`
2. `pip install pandas openpyxl`
3. `python rfm.py`
4. Open `Customer-Segmentation.pbix`
