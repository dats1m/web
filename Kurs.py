 

# def discounted(price, discount, max_discount = 20):
#     price = abs(price)
#     discount = abs(discount)
#     max_discount = abs(max_discount)
#     if max_discount >= 100:
#         raise ValueError("Максимальная скидка 100%") 
#     if discount >= max_discount:
#         price_with_discounted = price
#     else:
#         price_with_discounted = price - (price * discount / 100)
#     return(price_with_discounted)

# print(discounted(100,5))
# print(discounted(100,50))
# print(discounted(100,5, max_discount=60))

def calculate_discount(price, discount_percent):
    price = abs(price)
    discount_percent = abs(discount_percent)
    price_with_discount = price - price * (discount_percent/100)
    return price_with_discount
print(calculate_discount(100,50))

print("Hello World")
