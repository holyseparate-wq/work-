
def calculate_price(product_price, china_shipping, intl_shipping, fee_rate, margin_rate):

    total_cost = product_price + china_shipping + intl_shipping
    fee = total_cost * fee_rate

    cost = total_cost + fee
    selling_price = cost * (1 + margin_rate)

    margin = selling_price - cost

    return {
        "원가": round(cost),
        "판매가": round(selling_price),
        "마진": round(margin)
    }


result = calculate_price(
    product_price=10000,
    china_shipping=2000,
    intl_shipping=6000,
    fee_rate=0.05,
    margin_rate=0.3
)

print(result)
options = [
    {"name": "Black 40", "price": 0},
    {"name": "Black 41", "price": 200},
    {"name": "White 40", "price": 300}
]

for option in options:
    final_price = result["판매가"] + option["price"]
    print(option["name"], final_price)
