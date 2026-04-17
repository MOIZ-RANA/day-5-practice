# Create a function get_available_products(products)
# Return names of products where "stock" is greater than 0
# Handle missing "stock" using try/except
def get_available_products(products):
    for item in products:
        try: 
            if item["stock"]>0:
                print(item["name"])
        except KeyError:
            print('missing stock items are:', item.get("name","Unknown"))
prod=[
    {"name":"clothes", "stock": 0},
    {"name":"basket", "stock": 1},
    {"name":"brush", "stock": 2},
    {"name":"towels", "stock": 7},
    {"name":"towels"}
    ]
get_available_products(prod)