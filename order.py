# Order and Inventory System
# input data

products = [
    {"product_id": "P1", "name": "Shampoo",    "stock": 10},
    {"product_id": "P2", "name": "Soap",       "stock": 20},
    {"product_id": "P3", "name": "Toothpaste", "stock": 15}
]

order = {
    "order_id": "O1001",
    "items": [
        {"product_id": "P1", "quantity": 2},
        {"product_id": "P2", "quantity": 5}
    ]
}

#core functions
def process_order(products, order):

    
    inventory = {}
    for p in products:
        inventory[p["product_id"]] = {
            "name": p["name"],
            "stock": p["stock"]
        }

    #  if order has no items at all
    if len(order["items"]) == 0:
        return {
            "status": "error",
            "message": "the order is empty, please add some items"
        }

    # handling duplicate
    merged = {}
    for item in order["items"]:
        pid = item["product_id"]
        qty = item["quantity"]

        if pid in merged:
            merged[pid] += qty 
        else:
            merged[pid] = qty

    # now validate each item before doing anything to the stock
    for pid, qty in merged.items():

        # check if this product actually exists
        if pid not in inventory:
            return {
                "status": "error",
                "message": f"product '{pid}' was not found in our inventory"
            }

        # check if we have enough stock
        name = inventory[pid]["name"]
        available = inventory[pid]["stock"]

        if qty > available:
            return {
                "status": "error",
                "message": f"not enough stock for {name}. you want {qty} but we only have {available}"
            }

    # if everything looks good, deduct the stock
    for pid, qty in merged.items():
        inventory[pid]["stock"] -= qty

    #updated stock list to return
    updated = []
    for pid, info in inventory.items():
        updated.append({
            "product_id": pid,
            "name": info["name"],
            "stock": info["stock"]
        })

    return {
        "status": "success",
        "message": f"order {order['order_id']} was placed successfully",
        "updated_stock": updated
    }


def show_result(test_name, result):
    print(f"\n--- {test_name} ---")
    print(f"status: {result['status']}")
    print(f"message: {result['message']}")

    if result['status'] == 'success':
        print("updated stock:")
        for item in result['updated_stock']:
            print(f"  {item['name']} -> {item['stock']} units left")


# test 1 
result1 = process_order(
    [
        {"product_id": "P1", "name": "Shampoo",    "stock": 10},
        {"product_id": "P2", "name": "Soap",       "stock": 20},
        {"product_id": "P3", "name": "Toothpaste", "stock": 15}
    ],
    {
        "order_id": "O1001",
        "items": [
            {"product_id": "P1", "quantity": 2},
            {"product_id": "P2", "quantity": 5}
        ]
    }
)
show_result("test 1 - valid order", result1)


# test 2 
result2 = process_order(
    [{"product_id": "P1", "name": "Shampoo", "stock": 10}],
    {
        "order_id": "O1002",
        "items": [{"product_id": "P99", "quantity": 1}]
    }
)
show_result("test 2 - product not found", result2)


# test 3 
result3 = process_order(
    [{"product_id": "P1", "name": "Shampoo", "stock": 3}],
    {
        "order_id": "O1003",
        "items": [{"product_id": "P1", "quantity": 10}]
    }
)
show_result("test 3 - not enough stock", result3)


# test 4
result4 = process_order(
    [{"product_id": "P1", "name": "Shampoo", "stock": 10}],
    {
        "order_id": "O1004",
        "items": []
    }
)
show_result("test 4 - empty order", result4)


# test 5
result5 = process_order(
    [{"product_id": "P1", "name": "Shampoo", "stock": 10}],
    {
        "order_id": "O1005",
        "items": [
            {"product_id": "P1", "quantity": 3},
            {"product_id": "P1", "quantity": 4}
        ]
    }
)
show_result("test 5 - duplicate product in order", result5)  