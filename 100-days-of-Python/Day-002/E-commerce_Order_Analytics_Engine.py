orders = [
    {
        "order_id": 101,
        "customer": "Alice",
        "items": [
            {"product": "Laptop", "quantity": 1, "price": 60000},
            {"product": "Mouse", "quantity": 2, "price": 800}
        ],
        "status": "delivered"
    },
    {
        "order_id": 102,
        "customer": "Bob",
        "items": [
            {"product": "Keyboard", "quantity": 1, "price": 2500},
            {"product": "Mouse", "quantity": 1, "price": 800}
        ],
        "status": "cancelled"
    },
    {
        "order_id": 103,
        "customer": "Alice",
        "items": [
            {"product": "Monitor", "quantity": 2, "price": 12000}
        ],
        "status": "delivered"
    },
    {
        "order_id": 104,
        "customer": "Charlie",
        "items": [
            {"product": "Laptop", "quantity": 1, "price": 60000},
            {"product": "Keyboard", "quantity": 2, "price": 2500}
        ],
        "status": "delivered"
    },
    {
        "order_id": 105,
        "customer": "Bob",
        "items": [
            {"product": "Monitor", "quantity": 1, "price": 12000}
        ],
        "status": "returned"
    }
]

# 1. Calculate the total number of orders. 

count = 0
for order in orders:
    count += 1

print(count)

# 2. Count delivered, cancelled, and returned orders.
# Approach: 1

delivered_count = 0
for order in orders:
    if order["status"] == "delivered":
        delivered_count += 1

print(delivered_count)

cancelled_count = 0
for order in orders:
    if order["status"] == "cancelled":
        cancelled_count += 1

print(cancelled_count)

returned_count = 0
for order in orders:
    if order["status"] == "returned":
        returned_count += 1

print(returned_count)

# Approach: 2

status_count = {
    "delivered": 0,
    "cancelled": 0,
    "returned": 0
}

for order in orders:
    status = order["status"]
    status_count[status] += 1

print(status_count)

# Approach: 3
status_count = {}

for order in orders:
    status = order["status"]

    status_count[status] = status_count.get(status, 0) + 1

print(status_count)

# Approach: 4(Reusable function)
def count_order_status(orders):
    status_count = {}
    for order in orders:
        status = order["status"]
        status_count[status] = status_count.get(status, 0) + 1
    return status_count

result = count_order_status(orders)
print(result)
print(count_order_status([]))


# 3. Calculate total revenue from delivered orders only.
total_revenue_from_delivered_orders = 0

for order in orders:
    items = order["items"]
    if order["status"] == "delivered":
        for item in items:
            price = item["price"]
            quantity = item["quantity"]
            total_revenue_from_delivered_orders += price * quantity

print(total_revenue_from_delivered_orders)

# 4. Calculate the average delivered order value.
delivered_order_count = 0

for order in orders:
    items = order["items"]
    if order["status"] == "delivered":
        delivered_order_count += 1

print(delivered_order_count)

try:
    average_order_value = (
        total_revenue_from_delivered_orders/ delivered_order_count
    )
except ZeroDivisionError:
    average_order_value = 0
print(average_order_value)


# 5. Calculate total spending by each customer, 
# considering delivered orders only.



total_spending_by_each_customer_delivered_orders = {}


for order in orders:
    items = order["items"]
    customer = order["customer"]
    if order["status"] == "delivered":
        for item in items:
            price = item["price"]
            quantity = item["quantity"]           
            total_spending_by_each_customer_delivered_orders[customer] = total_spending_by_each_customer_delivered_orders.get(customer, 0) + price * quantity
print(total_spending_by_each_customer_delivered_orders)
   
# 6. Find the highest-spending customer.

total_spending_by_each_customer = {}


for order in orders:
    items = order["items"]
    customer = order["customer"]
    for item in items:
        price = item["price"]
        quantity = item["quantity"]           
        total_spending_by_each_customer[customer] = total_spending_by_each_customer.get(customer, 0) + price * quantity
        highest_spending_customer = max(total_spending_by_each_customer, key=total_spending_by_each_customer.get)
        highest_spending_amount = total_spending_by_each_customer[highest_spending_customer]
print(total_spending_by_each_customer)
print(highest_spending_customer)
print(highest_spending_amount)

# 7. Rank customers by total spending.

for customer,total_amount in total_spending_by_each_customer.items():
    pass
          
ranked_customers = sorted(
    total_spending_by_each_customer.items(),
    key= lambda item: item[1],
    reverse=True
)

for rank, (customer,total_amount) in enumerate(ranked_customers, start=1):
    print(f"Rank {rank}: {customer} - {total_amount}")


# 8. Calculate the total quantity sold for each product from delivered orders.

total_quantity_for_delivered_products = {}

for order in orders:
    items = order["items"]
    if order["status"] == "delivered":
        for item in items:
            product = item["product"]
            quantity = item["quantity"]
            total_quantity_for_delivered_products[product] = total_quantity_for_delivered_products.get(product, 0) + quantity

print(total_quantity_for_delivered_products)
            

# 9. Calculate revenue generated by each product.
# 10. Find the highest-revenue product.

revenue_generated_by_each_product = {}

for order in orders:
    items = order["items"]
    if order["status"] == "delivered":
        for item in items:
            product = item["product"]
            quantity = item["quantity"]
            price = item["price"]
            revenue_generated_by_each_product[product] = revenue_generated_by_each_product.get(product, 0) + quantity * price
            Highest_revenue_product = max(revenue_generated_by_each_product, key = revenue_generated_by_each_product.get)

print(revenue_generated_by_each_product)
print(Highest_revenue_product)


# 11. Create separate functions for:
# - calculate_order_value()
# - get_order_summary()
# - get_customer_revenue()
# - get_product_revenue()

def calculate_order_value(orders):
    calculate_order_value_dict = {}
    for order in orders:
        order_n = order["order_id"]
        items = order["items"]
        for item in items:
            price = item["price"]
            quantity = item["quantity"]
            calculate_order_value_dict[order_n] = calculate_order_value_dict.get(order_n, 0) + price * quantity
    return calculate_order_value_dict
        
result = calculate_order_value(orders)
print(result)


def get_order_summary(orders):
    order_summaries = {}
    for order in orders:
        order_n = order["order_id"]

        order_summaries[order_n] = {
            "status": order["status"],
            "items": []
        }
        for item in order["items"]:
            item_summary = {
                "product": item["product"],
                "quantity": item["quantity"],
                "price": item["price"]
            }
            order_summaries[order_n]["items"].append(item_summary)
    return order_summaries
            
result = get_order_summary(orders)            
print(result)


def get_customer_revenue(orders):
    customer_revenue = {}
    for order in orders:
        customer = order["customer"]
        items = order["items"]
        for item in items:
            price = item["price"]
            quantity = item["quantity"]
            customer_revenue[customer] = customer_revenue.get(customer, 0) + price * quantity

    return customer_revenue

result = get_customer_revenue(orders)
print(result)


def get_product_revenue(orders):
    revenue_generated_by_each_product = {}
    
    for order in orders:
        items = order["items"]
        if order["status"] == "delivered":
            for item in items:
                product = item["product"]
                quantity = item["quantity"]
                price = item["price"]
                revenue_generated_by_each_product[product] = revenue_generated_by_each_product.get(product, 0) + quantity * price
    return revenue_generated_by_each_product

result = get_product_revenue(orders)
print(result)        

