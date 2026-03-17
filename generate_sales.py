import random
import pandas as pd
from datetime import datetime, timedelta

random.seed(42)
num_rows = 12000
start = datetime(2022,1,1)

regions = ['West','East','North','South']
countries = ['India','USA','UK','Germany']
segments = ['Retail','Wholesale','Online']
categories = ['Electronics','Clothing','Home']

rows = []
for i in range(1, num_rows+1):
    order_date = start + timedelta(days=random.randint(0, 730))
    region = random.choice(regions)
    country = random.choice(countries)
    city = f"City{random.randint(1,200)}"
    cust = random.randint(1000,9999)
    category = random.choice(categories)
    sub = f"{category}_Sub{random.randint(1,6)}"
    product = f"{category}_Prod{random.randint(1,200)}"
    qty = random.randint(1,10)
    unit = round(random.uniform(5,500),2)
    cost = round(unit * random.uniform(0.5,0.9),2)
    revenue = round(qty * unit,2)
    cost_total = round(qty * cost,2)
    profit = round(revenue - cost_total,2)
    rows.append([i, order_date.date(), region, country, city, cust, random.choice(segments), product, category, sub, qty, unit, cost, revenue, cost_total, profit])

cols = ['OrderID','OrderDate','Region','Country','City','CustomerID','CustomerSegment','ProductName','Category','SubCategory','Quantity','UnitPrice','CostPerUnit','Revenue','Cost','Profit']
df = pd.DataFrame(rows, columns=cols)
df.to_csv('sales_data.csv', index=False)
print('sales_data.csv generated', df.shape)
