import pandas as pd
products = {
    "Product":["Laptop","Mouse","Keyboard","Monitor","Printer"],
    "Category":["Electronics","Accessories","Accessories","Electronics","Electronics"],
    "Price":[60000,500,1200,15000,10000],
    "Stock":[15,200,120,25,18]
}

df = pd.DataFrame(products)
products_above_10000 = df[df["Price"] > 10000]
print("1. Products above 10,000:")
print(products_above_10000)
# 2) Sort by price
sorted_products = df.sort_values("Price")

print("Products sorted by price:")
print(sorted_products)

# 3) Count products by category
category_count = df["Category"].value_counts()

print("Count of products by category:")
print(category_count)

# 4) Find average price by category
average_price = df.groupby("Category")["Price"].mean()

print("Average price by category:")
print(average_price)

# 5) Add GST (18%)
df["GST"] = df["Price"] * 18 / 100

print("GST Amount:")
print(df[["Product", "Price", "GST"]])

# 6) Calculate Final Price
df["Final Price"] = df["Price"] + df["GST"]

print("Final Price:")
print(df[["Product", "Price", "GST", "Final Price"]])

# 7) Save to CSV
df.to_csv("products.csv", index=False)

print("Product data saved to products.csv")

# 8) Read CSV
df_csv = pd.read_csv("products.csv")
print("Data read from CSV:")
