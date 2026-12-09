# Histogram

# order_list = []
#
# while True:
#     product = input("Product : ")
#     if product == "exit":
#         break
#     order_list.append(product)
#
# print(order_list)

order_list = ['mobile','mobile', 'speaker', 'speaker', 'monitor', 'monitor', 'monitor', 'mouse']

for product in set(order_list):
    print(product, order_list.count(product) * "*")

my_list = [(product, order_list.count(product) * "*") for product in set(order_list)]
print(my_list)