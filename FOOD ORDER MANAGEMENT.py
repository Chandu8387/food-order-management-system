# -----------------------------
# FOOD ORDERING MANAGEMENT SYSTEM
# Console Based Python Project
# -----------------------------

restaurant_list = ["Food Plaza", "Tasty Bites", "Spice Hub"]

food_menu = {
    "Food Plaza": {
        "Pizza": 250,
        "Burger": 150,
        "Pasta": 200
    },

    "Tasty Bites": {
        "Dosa": 80,
        "Idli": 60,
        "Vada": 50
    },

    "Spice Hub": {
        "Biryani": 220,
        "Fried Rice": 180,
        "Noodles": 160
    },

    "Creamy Delights": {
        "Vanilla": 70,
        "Butter Scotch": 90,
        "Kulfi": 60
    }
}

cart = []
order_history = []
users = ["chandu", "user1", "user2"]


# ---------------- OWNER FUNCTIONS ----------------

def owner_panel():
    while True:
        print("\n========== OWNER PANEL ==========")
        print("1. View Restaurants")
        print("2. Add Restaurant")
        print("3. Delete Restaurant")
        print("4. View Orders")
        print("5. View Users")
        print("6. Reports")
        print("7. Logout")
        
        choice = input("Enter Choice : ")

        if choice == "1":
            print("\nRestaurants")
            for i, r in enumerate(restaurant_list, 1):
                print(i, ".", r)

        elif choice == "2":
            name = input("Enter Restaurant Name : ")
            restaurant_list.append(name)
            food_menu[name] = {}
            print("Restaurant Added Successfully.")

        elif choice == "3":
            name = input("Enter Restaurant Name : ")
            if name in restaurant_list:
                restaurant_list.remove(name)
                food_menu.pop(name, None)
                print("Restaurant Deleted.")
            else:
                print("Restaurant Not Found.")

        elif choice == "4":
            print("\nOrders")
            if len(order_history) == 0:
                print("No Orders Yet.")
            else:
                for order in order_history:
                    print(order)

        elif choice == "5":
            print("\nRegistered Users")
            for u in users:
                print(u)

        elif choice == "6":
            reports()
        elif choice == "7":
            print("owner Logout.")
            break

        else:
            print("Invalid Choice")
#reports
def reports():

    print("\n========== REPORTS ==========")

    print("Total Restaurants :", len(restaurant_list))
    print("Total Users       :", len(users))
    print("Total Orders      :", len(order_history))

    total_items = 0
    total_sales = 0

    item_count = {}

    for order in order_history:

        total_sales += order["Amount"]

        for food in order["Items"]:

            total_items += 1

            name = food["Item"]

            if name in item_count:
                item_count[name] += 1
            else:
                item_count[name] = 1

    print("Total Food Items Sold :", total_items)
    print("Today's Sales         : ₹", total_sales)

    profit = total_sales * 0.30

    print("Today's Profit        : ₹", profit)

    if item_count:
        most = max(item_count, key=item_count.get)
        print("Most Ordered Item     :", most)

    if len(order_history) == 0:
        print("Latest Status         : No Orders")
    else:
        print("Latest Status         :", order_history[-1]["Status"])

    print("==============================")


# ---------------- USER FUNCTIONS ----------------

def browse_restaurants():
    print("\nRestaurants")
    for i, r in enumerate(restaurant_list, 1):
        print(i, ".", r)


def view_menu():

    browse_restaurants()

    name = input("\nEnter Restaurant Name : ")

    if name in food_menu:

        print("\n========== MENU ==========")

        for i, (item, price) in enumerate(food_menu[name].items(), 1):
            print(f"{i}. {item:<20} ₹{price}")

        return name

    else:
        print("Restaurant Not Found.")
        return None


def add_to_cart():

    restaurant = view_menu()

    if restaurant:

        item = input("\nEnter Food Item : ")

        if item in food_menu[restaurant]:

            cart.append({
                "Item": item,
                "Price": food_menu[restaurant][item]
            })

            print(item, "Added To Cart.")

        else:
            print("Food Item Not Available.")


def place_order():

    if len(cart) == 0:
        print("Cart is Empty.")
        return

    total = 0

    print("\n========== YOUR CART ==========")

    for item in cart:
        print(f"{item['Item']:<20} ₹{item['Price']}")
        total += item["Price"]

    print("-------------------------------")
    print("Total Bill : ₹", total)

    address = input("\nEnter Delivery Address : ")

    order = {
        "Items": cart.copy(),
        "Amount": total,
        "Address": address,
        "Status": "Placed"
    }

    order_history.append(order)

    cart.clear()

    print("\nOrder Placed Successfully.")
    print("Total Amount : ₹", total)
    print("Status : Placed")


def track_order():
    if len(order_history) == 0:
        print("No Orders Found.")
        return

    latest = order_history[-1]

    print("\nTracking Order")

    latest["Status"] = "Preparing"
    print("Status :", latest["Status"])

    latest["Status"] = "Out For Delivery"
    print("Status :", latest["Status"])

    latest["Status"] = "Delivered"
    print("Status :", latest["Status"])


def order_history_view():

    if len(order_history) == 0:
        print("No Previous Orders.")
        return

    print("\n========== ORDER HISTORY ==========")

    for i, order in enumerate(order_history, 1):

        print("\nOrder", i)

        for item in order["Items"]:
            print(f"  {item['Item']} - ₹{item['Price']}")

        print("Amount :", order["Amount"])
        print("Status :", order["Status"])


def user_panel():
    while True:
        print("\n========== USER PANEL ==========")
        print("1. Browse Restaurants")
        print("2. View Menu")
        print("3. Add To Cart")
        print("4. Place Order")
        print("5. Track Order")
        print("6. Order History")
        print("7. Logout")

        choice = input("Enter Choice : ")

        if choice == "1":
            browse_restaurants()

        elif choice == "2":
            view_menu()

        elif choice == "3":
            add_to_cart()

        elif choice == "4":
            place_order()

        elif choice == "5":
            track_order()

        elif choice == "6":
            order_history_view()

        elif choice == "7":
            print("User Logged Out.")
            break

        else:
            print("Invalid Choice")


# ---------------- LOGIN ----------------

def login():

    owner_username = "admin"
    owner_password = "8387"

    user_username = "user"
    user_password = "9121"

    while True:

        print("\n========== LOGIN ==========")

        username = input("Username : ")
        password = input("Password : ")

        if username == owner_username and password == owner_password:
            print("Welcome Owner")
            owner_panel()

        elif username == user_username and password == user_password:
            print("Welcome User")
            user_panel()

        else:
            print("Invalid Username or Password")

        ch = input("\nDo you want to login again? (y/n) : ")

        if ch.lower() != "y":
            print("\nThank You For Using Food Ordering Management System")
            break


# ---------------- MAIN ----------------

print("======================================")
print(" FOOD ORDERING MANAGEMENT SYSTEM")
print("======================================")

login()
