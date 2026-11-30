# 1357. Apply Discount Every n Orders

## Problem Summary

Design a `Cashier` class that calculates the total bill for customers purchasing products.

The cashier receives:
- `n`: The number of customers after which a discount is applied.
- `discount`: The discount percentage.
- `products`: A list of product IDs.
- `prices`: The corresponding prices of those products.

For every customer:
1. Calculate the total price of all purchased products.
2. Apply the discount if the current customer is the `n`th customer, `2n`th customer, `3n`th customer, and so on.
3. Return the final bill.

The discount is applied to the entire bill, not to individual products.

## Intuition

The main observation is that we don't need to keep track of every customer's purchases or maintain a complicated billing history.

We only need two things:

1. A way to quickly find the price of any product.
2. A counter to track how many customers have been served.

We can use a dictionary to map each product ID to its price.

For example:

```python
self.items[product_id] = price
```

This allows us to retrieve a product's price in O(1) average time.

We also maintain a customer counter. Whenever `getBill()` is called, we increment it by one.

The discount condition is straightforward:

```python
self.customer_number % self.n == 0
```

If the remainder is zero, the current customer is eligible for the discount.

## Approach

### 1. Initialize the Cashier

Inside the constructor, we create a dictionary to store product prices.

```python
self.items = {}

for prod, price in zip(products, prices):
    self.items[prod] = price
```

We also initialize:
- `self.n` to store the discount frequency.
- `self.discount` to store the discount percentage.
- `self.customer_number` to track the number of customers served.

Initially, the customer counter is zero.

### 2. Calculate the Bill

Whenever `getBill()` is called, we increment the customer counter.

```python
self.customer_number += 1
```

Next, we iterate through the purchased products and their corresponding quantities.

```python
total = 0.0

for prod, am in zip(product, amount):
    total += self.items[prod] * am
```

For every product, we multiply its price by the purchased quantity and add it to the total.

### 3. Apply the Discount

Now we check whether the current customer is eligible for a discount.

```python
if self.customer_number % self.n == 0:
    total -= (total * self.discount / 100)
```

If the customer number is divisible by `n`, we subtract the discount percentage from the total.

Finally, we return the bill.

## Simulated Walkthrough

Let's consider the following example:

```python
n = 3
discount = 50

products = [1, 2, 3]
prices = [100, 200, 300]
```

The cashier applies a 50% discount to every third customer.

Assume the following customers make purchases:

| Customer | Products | Quantities |
|---|---|---|
| 1 | [1, 2] | [1, 2] |
| 2 | [3] | [2] |
| 3 | [1, 3] | [2, 1] |
| 4 | [2] | [3] |
| 5 | [1, 2] | [1, 1] |
| 6 | [3, 2] | [1, 1] |

### Customer 1

Customer counter becomes 1.

Bill calculation:

```text
Product 1 = 100 × 1 = 100
Product 2 = 200 × 2 = 400

Total = 500
```

Discount check:

```text
1 % 3 != 0
```

No discount.

**Final bill = 500**

### Customer 2

Customer counter becomes 2.

```text
Product 3 = 300 × 2 = 600

Total = 600
```

Discount check:

```text
2 % 3 != 0
```

No discount.

**Final bill = 600**

### Customer 3

Customer counter becomes 3.

```text
Product 1 = 100 × 2 = 200
Product 3 = 300 × 1 = 300

Total = 500
```

Discount check:

```text
3 % 3 == 0
```

The customer is eligible for a 50% discount.

```text
Discount = 500 × 50 / 100
         = 250

Final bill = 500 - 250
           = 250
```

### Customer 4

Customer counter becomes 4.

```text
Product 2 = 200 × 3 = 600
```

Since `4 % 3 != 0`, no discount is applied.

**Final bill = 600**

### Customer 5

Customer counter becomes 5.

```text
Product 1 = 100
Product 2 = 200

Total = 300
```

No discount.

**Final bill = 300**

### Customer 6

Customer counter becomes 6.

```text
Product 3 = 300
Product 2 = 200

Total = 500
```

Since `6 % 3 == 0`, the discount applies again.

```text
Discount = 500 × 50 / 100
         = 250

Final bill = 250
```

### Final Results

| Customer | Original Bill | Discount | Final Bill |
|---|---:|---:|---:|
| 1 | 500 | 0 | 500 |
| 2 | 600 | 0 | 600 |
| 3 | 500 | 250 | 250 |
| 4 | 600 | 0 | 600 |
| 5 | 300 | 0 | 300 |
| 6 | 500 | 250 | 250 |

The discount is applied exactly to every third customer.

## Python Solution

```python
class Cashier:

    def __init__(self, n: int, discount: int,
                 products: list[int], prices: list[int]):

        self.items = {}

        for prod, price in zip(products, prices):
            self.items[prod] = price

        self.n = n
        self.discount = discount
        self.customer_number = 0

    def getBill(self, product: list[int],
                amount: list[int]) -> float:

        self.customer_number += 1

        total = 0.0

        for prod, am in zip(product, amount):
            total += self.items[prod] * am

        if self.customer_number % self.n == 0:
            total -= (total * self.discount / 100)

        return total
```

## Complexity Analysis

Let:
- `P` = Number of products provided during initialization.
- `K` = Number of distinct products purchased by a customer.

**Initialization:**
- Building the product-price dictionary takes O(P) time.
- The dictionary requires O(P) space.

**getBill():**
- We iterate through the purchased products exactly once.
- Each dictionary lookup takes O(1) average time.
- Discount calculation takes O(1) time.

Therefore:

| Operation | Complexity |
|---|---|
| Initialization | O(P) |
| getBill() | O(K) |
| Extra space per bill | O(1) |

The overall auxiliary space is O(P), for storing product prices.

## Key Takeaway

This problem is a straightforward application of hash maps and state management.

The dictionary provides efficient product-price lookups, while a simple counter tracks the number of customers served.

The most important observation is that the discount frequency can be checked using the modulo operator:

```python
customer_number % n == 0
```

No additional data structure or customer history is necessary.