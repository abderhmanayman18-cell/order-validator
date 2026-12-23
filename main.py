
import validator


orders = [
    {"order_id": "B001", "quantity": "2", "price": "150.0", "status": "paid"},
    {"order_id": "B002", "quantity": "1", "price": "99.5", "status": "Paid "},
    {"order_id": "B003", "quantity": "0", "price": "40", "status": "pending"},
    {"order_id": "B004", "quantity": "three", "price": "20", "status": "paid"},
    {"order_id": "B005", "quantity": "4", "price": "25", "status": "shipped"},
    {"order_id": "B006", "quantity": "2", "status": "paid"},
    {"order_id": "B007", "quantity": "5", "price": "-10", "status": "pending"},
    {"order_id": "B008", "quantity": "3", "price": "80", "status": "refunded"},
    {"order_id": "B009", "quantity": "1", "price": "500", "status": "PENDING"},
    {"order_id": "B010", "quantity": "10", "price": "12.5", "status": "cancelled"},
]


def main():
    valid_orders = []
    rejected_orders = []

    for order in orders:
        try:
            cleaned_order = validator.validate_order(order)

        except ValueError as error:
            rejected_orders.append((order.get("order_id", "Unknown"), str(error)))

        except KeyError as error:
            rejected_orders.append((order.get("order_id", "Unknown"), f"Missing field: {error}"))

        else:
            valid_orders.append(cleaned_order)

    paid_revenue, status_counts = validator.summarize(valid_orders)

    size_counts = {"large": 0, "medium": 0, "small": 0}

    for order in valid_orders:
        size = validator.classify_order(order["total"])
        size_counts[size] += 1

    print("ORDER VALIDATION REPORT")
    print("----------------------")
    print(f"Total orders checked: {len(orders)}")
    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(rejected_orders)}")
    print(f"Paid revenue: {paid_revenue}")
    print(f"Status counts: {status_counts}")
    print(f"Order sizes: {size_counts}")

    print("\nRejected orders:")
    for order_id, reason in rejected_orders:
        print(f"{order_id}: {reason}")


if __name__ == "__main__":
    main()
