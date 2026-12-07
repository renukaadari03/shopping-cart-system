# ================= SHOPPING CART SYSTEM =================

product_list = []
user_details = []

overall_cost = 0
overall_sell = 0
overall_profit = 0

admin_username = "renu"
admin_password = "0314"

while True:

    print('='*35,)
    print("      SHOPPING CART SYSTEM")
    print("="*35)
    print("1. Admin")
    print("2. User")
    print("3. Exit")

    role = int(input("Enter Choice : "))

    # ================= ADMIN =================

    if role == 1:

        username = input("Enter Admin Username : ")
        password = input("Enter Admin Password : ")

        if username == admin_username and password == admin_password:

            print("\nLogin Successful")

            while True:

                print('*'*10,'ADMIN SECTION','*'*10)
                print("1. Add Product")
                print("2. View Products")
                print("3. Update Product")
                print("4. Remove Product")
                print("5. Daily Revenue Report")
                print("6. User Details")
                print("7. Logout")

                admin_choice = int(input("Enter Choice : "))

                # ---------- ADD PRODUCT ----------

                if admin_choice == 1:

                    item_name = input("Enter Product Name : ")
                    cost_price = int(input("Enter Cost Price : "))
                    sell_price = int(input("Enter Selling Price : "))
                    quantity = int(input("Enter Stock Quantity : "))

                    product = [
                        item_name,
                        cost_price,
                        sell_price,
                        quantity
                    ]

                    product_list.append(product)

                    print("Product Added Successfully")

                # ---------- VIEW PRODUCTS ----------

                elif admin_choice == 2:

                    if len(product_list) == 0:

                        print("No Products Available")

                    else:

                        print('='*40)
                        print("No\tItem\tCost\tSell\tStock")
                        print('='*40)

                        for i in range(len(product_list)):

                            print(i + 1,              "\t",
                                  product_list[i][0], "\t",
                                  product_list[i][1], "\t",
                                  product_list[i][2], "\t",
                                  product_list[i][3])

                # ---------- UPDATE PRODUCT ----------

                elif admin_choice == 3:

                    if len(product_list) == 0:

                        print("No Products Available")

                    else:

                        for i in range(len(product_list)):

                            print(i + 1, product_list[i][0])

                        product_no = int(input("Enter Product Number : ")) - 1

                        if product_no >= 0 and product_no < len(product_list):

                            product_list[product_no][0] = input("Enter New Product Name : ")
                            product_list[product_no][1] = int(input("Enter New Cost Price : "))
                            product_list[product_no][2] = int(input("Enter New Selling Price : "))
                            product_list[product_no][3] = int(input("Enter New Stock Quantity : "))

                            print("Product Updated Successfully")

                        else:

                            print("Invalid Product Number")
                                   # ---------- REMOVE PRODUCT ----------

                elif admin_choice == 4:

                    if len(product_list) == 0:

                        print("No Products Available")

                    else:

                        print("\nAvailable Products")

                        for i in range(len(product_list)):

                            print(i + 1, product_list[i][0])

                        product_no = int(input("Enter Product Number : ")) - 1

                        if product_no >= 0 and product_no < len(product_list):

                            removed = product_list.pop(product_no)

                            print(removed[0], "Removed Successfully")

                        else:

                            print("Invalid Product Number")

                # ---------- DAILY REVENUE REPORT ----------

                elif admin_choice == 5:

                    print('='*35)
                    print("        DAILY REVENUE REPORT")
                    print('='*35)

                    print("Total Customers      :", len(user_details))
                    print("Overall Cost Price   :", overall_cost)
                    print("Overall Selling Price:", overall_sell)
                    print("Overall Profit       :", overall_profit)

                # ---------- USER DETAILS ----------

                elif admin_choice == 6:

                    if len(user_details) == 0:

                        print("No Customer Details Available")

                    else:

                        print("="*30)
                        print("No\tName\tPhone\tPurchased Items\t\tBill\tProfit")
                        print("="*30)

                        for i in range(len(user_details)):

                            print(i + 1, "\t",
                                  user_details[i][0], "\t",
                                  user_details[i][1], "\t",
                                  user_details[i][2], "\t",
                                  user_details[i][3], "\t",
                                  user_details[i][4])

                # ---------- LOGOUT ----------

                elif admin_choice == 7:

                    print("Admin Logout Successfully")
                    break

                else:

                    print("Invalid Choice")

        else:

            print("Invalid Username or Password")
                      # ================= USER MODULE =================

    elif role == 2:

        if len(product_list) == 0:

            print("No Products Available")

        else:

            user_name = input("Enter User Name : ")
            phone = input("Enter Phone Number : ")

            cart_list = []

            while True:

                print('='*40)
                print("        AVAILABLE PRODUCTS")
                print('='*40)
                print("No\tItem\tSell Price\tStock")

                for i in range(len(product_list)):

                    print(i + 1,              "\t",
                          product_list[i][0], "\t",
                          product_list[i][2], "\t\t",
                          product_list[i][3])

                print('*'*15,'USER MENU','*'*15)
                print("1. Add To Cart")
                print("2. View Cart")
                print("3. Remove Cart Item")
                print("4. Checkout")
                print("5. Exit")

                user_choice = int(input("Enter Choice : "))

                # ---------- ADD TO CART ----------

                if user_choice == 1:

                    product_no = int(input("Enter Product Number : ")) - 1

                    if product_no >= 0 and product_no < len(product_list):

                        quantity = int(input("Enter Quantity : "))

                        if quantity > 0 and quantity <= product_list[product_no][3]:

                            amount = quantity * product_list[product_no][2]

                            cart = [
                                product_list[product_no][0],
                                quantity,
                                product_list[product_no][1],
                                product_list[product_no][2],
                                amount
                            ]

                            cart_list.append(cart)

                            product_list[product_no][3] = product_list[product_no][3] - quantity

                            print("Item Added Successfully")

                        else:

                            print("Stock Not Available")

                    else:

                        print("Invalid Product Number")

                # ---------- VIEW CART ----------

                elif user_choice == 2:

                    if len(cart_list) == 0:

                        print("Cart Empty")

                    else:

                        total = 0

                        print('='*35)
                        print("             CART")
                        print('='*35)
                        print("Item\tQty\tSell\tAmount")

                        for item in cart_list:

                            print(item[0], "\t",
                                  item[1], "\t",
                                  item[3], "\t",
                                  item[4])

                            total = total + item[4]

                        print("-----------------------------------")
                        print("Total Bill :", total)
                                  # ---------- REMOVE CART ITEM ----------

                elif user_choice == 3:

                    if len(cart_list) == 0:

                        print("Cart Empty")

                    else:

                        print("\nCart Items")

                        for i in range(len(cart_list)):

                            print(i + 1, cart_list[i][0])

                        item_no = int(input("Enter Item Number : ")) - 1

                        if item_no >= 0 and item_no < len(cart_list):

                            product_name = cart_list[item_no][0]
                            qty = cart_list[item_no][1]

                            for j in range(len(product_list)):

                                if product_list[j][0] == product_name:

                                    product_list[j][3] = product_list[j][3] + qty

                            cart_list.pop(item_no)

                            print("Item Removed Successfully")

                        else:

                            print("Invalid Item Number")

                # ---------- CHECKOUT ----------

                elif user_choice == 4:

                    if len(cart_list) == 0:

                        print("Cart Empty")

                    else:

                        total_cost = 0
                        total_sell = 0

                        purchased_items = ""

                        print('='*40)
                        print("                 SHOPPING CART BILL")
                        print('='*40)
                        print("Customer Name :", user_name)
                        print("Phone Number  :", phone)
                        print('='*30)
                        print("Item\tQty\tCost\tSell\tAmount")
                        print('='*30)

                        for item in cart_list:

                            cost = item[1] * item[2]
                            sell = item[1] * item[3]

                            total_cost = total_cost + cost
                            total_sell = total_sell + sell

                            purchased_items = purchased_items + item[0] + "(" + str(item[1]) + ") "

                            print(item[0], "\t",
                                  item[1], "\t",
                                  item[2], "\t",
                                  item[3], "\t",
                                  sell)

                        profit = total_sell - total_cost

                        overall_cost = overall_cost + total_cost
                        overall_sell = overall_sell + total_sell
                        overall_profit = overall_profit + profit

                        user = [
                            user_name,
                            phone,
                            purchased_items,
                            total_sell,
                            profit
                        ]

                        user_details.append(user)

                        print('='*30)
                        print("Total Cost Price    :", total_cost)
                        print("Total Selling Price :", total_sell)
                        print("Profit              :", profit)
                        print('='*35)
                        print("Thank You... Visit Again")
                        print('='*40)

                        cart_list.clear()

                        break 
                                    # ---------- EXIT ----------

                elif user_choice == 5:

    for item in cart_list:

        for j in range(len(product_list)):

            if product_list[j][0] == item[0]:

                product_list[j][3] = product_list[j][3] + item[1]

    cart_list.clear()

    print("User Logout Successfully")
    break
    # ================= EXIT =================

    elif role == 3:

        print('='*30)
        print(" Thank You For Visiting Our Store ")
        print('='*30)
        break

    else:

        print("Invalid Choice")
