
import validator


# Test 1: Validate a correct order
order = {
    "order_id": "B001",
    "quantity": "2",
    "price": "150.0",
    "status": "paid"
}

result = validator.validate_order(order)
print(result["total"] == 300.0)


# Test 2: Classify a large order
print(validator.classify_order(500) == "large")


# Test 3: Classify a medium order
print(validator.classify_order(499.99) == "medium")


# Test 4: Check invalid quantity
try:
    validator.validate_order({
        "order_id": "B002",
        "quantity": "0",
        "price": "50",
        "status": "paid"
    })
    print(False)

except ValueError:
    print(True)


# Test 5: Summarize an empty list
print(validator.summarize([]) == (0.0, {}))
