# creage a python based food ordering system using oops 
# display and search food menu 
# add, remove, update item in cart 
# calculate bill with 18% gst 
# place order and save order history in json file 
# view previous order 
# clear cart and exit sys 

import json 

class FoodItem:
    def __init__(self,name,price,category):
        self.name = name 
        self.price = price 
        self.category = category 


class Cart:
    def __init__(self):
        self.items= [] 
    
    def add_to_cart(self,food_item,quantity):
        for item in self.items:
            if item['name'].lower() == food_item.name.lower():
                item['quantity'] += quantity
                print('Quantity Updated Successfully')
                return 
        self.items.append({
            'name':food_item.name,
            'price':food_item.price,
            'quantity':quantity
        })
        print('Item Added to Cart!')
    
    def view_cart(self):
        if len(self.items) == 0:
            print('Cart is Empty!')
            return 
        print('\n ------ Cart Items ------')
        
        for item in self.items:
            total = item['price'] * item['quantity']
            print(f'{item['name']} | Price : Rs{item['price']} | '
                  f'Quantity : {item['quantity']} | Total : Rs{total}')
    
    def remove_items(self,item_name):
        for item in self.items:
            if item['name'].lower() == item_name.lower():
                self.items.remove(item)
                print('Item Removed Successfully!')
                return 
        print('Item Not Found!')
    
    def clear_cart(self):
        self.items.clear()
        print('Cart Cleared!') 
    
    def update_quantity(self,item_name,quantity):
         for item in self.items:
             if item['name'].lower() == item_name.lower():
                 item['quantity'] = quantity 
                 print('Quantity Updated!')
                 return 
         print('Item Not Found!')
    
    
    def calculate_bill(self):
        subtotal = 0 
        for item in self.items:
            subtotal += item['price'] * item['quantity']
        
        
        gst = subtotal * 0.18 
        final_total = gst + subtotal
        
        return subtotal, gst, final_total


class Order:
    def __init__(self):
        self.order_history_file = 'order_history.json'
    
    def place_order(self,cart):
        if len(cart.items) == 0:
            print('Cart is Empty! Cannot Place Order.')
            return 
        subtotal, gst, final_total = cart.calculate_bill()
        
        print('\n ------ Order Summary ------')
        for item in cart.items:
            total = item['price'] * item['quantity']
            print(f'{item['name']} x {item['quantity']} - Rs.{total}')
            
            print('------------')
            print(f'Subtotal: Rs{subtotal}')
            print(f'GST (18%): Rs{gst: .2f}')
            print(f'Final Total: Rs{final_total: .2f}')
            
            order_data = {
                'items':cart.items,
                'subtotal':subtotal,
                'gst':gst,
                'final_total':final_total
            }
            
            try:
                with open(self.order_history_file,'r') as file:
                    history = json.load(file)
            except:
                history = []
            
            history.append(order_data)
            
            with open(self.order_history_file,'w') as file:
                json.dump(history,file,indent=4)
            
            print('\n Order Placed Successfully')
            
            cart.clear_cart()
    
    def view_order_history(self):
        try:
            with open(self.order_history_file,'r') as file:
                history  = json.load(file)
        except:
            print('No Order History Found!')
            return 
        print('\n ------ Order History ------')
        
        for i, order in enumerate(history,start = 1):
            print(f'\nOrder {i}')
            for item in order['items']:
                print(f'{item['name']} x {item['quantity']} = ₹{item['price']}')
            print(f'Subtotal: Rs{subtotal}')
            print(f'GST (18%): Rs{gst: .2f}')
            print(f'Final Total: Rs{final_total: .2f}')
                    


menu = [
    FoodItem('Pizza',250,'Fast Food'),
    FoodItem('Burger',120,'Fast Food'),
    FoodItem('Pasta',180,'Italian'),
    FoodItem('Cold Drink',60,'Beverage'),
    FoodItem('Sandwich',90,'Snacks')
]

cart = Cart() 
order = Order() 

def display_menu():
    print('\n------- FOOD MENU -------')
    for i,food in enumerate(menu,start=1):
        print(f'{i}. {food.name} | ₹{food.price} | {food.category}')

def search_food():
    keyword = input('Enter Food Name or Category: ').lower()
    found = False 
    
    print('\n------ SEARCH RESULTS ------') 
    for food in menu:
        if (keyword in food.name.lower() or keyword in food.category.lower()):
            print(f'{food.name} | ₹{food.price} | {food.category}')
            found = True 
    if not found:
        print('No Item Found!')    

while True:
    print('\n======== FOOD ORDERING SYSTEM ==========') 
    
    
    print('1. Display Menu')
    print('2. Add to Cart')
    print('3. View Cart')
    print('4. Remove Item From Cart')
    print('5. Update Quantity')
    print('6. Calculate Bill')
    print('7. Place Order')
    print('8. View Order History')
    print('9. Search Food')
    print('10. Clear Cart')
    print('11. Exit')
    
    try:
        choice = int(input('Enter your Choice: '))
        
        if choice == 1:
            display_menu()
            
            
        elif choice == 2:
            display_menu()
            item_number = int(input('Enter Item Number: '))
            quantity = int(input('Enter Quantity: '))
            
            if quantity <=0:
                print('Quantity Must Be > 0!')
                continue 
            
            selected_food = menu[item_number-1]
            cart.add_to_cart(selected_food,quantity)
            
            
        elif choice == 3:
            cart.view_cart()
            
            
        elif choice == 4:
            item_name = input('Enter Item Name to Remove: ')
            cart.remove_items(item_name)
            
            
        elif choice == 5:
            item_name = input('Enter Item Name: ')
            quantity=int(input('Enter New Quantity: '))
            
            if quantity<=0:
                print('Quantity Must be > 0!')
                continue 
            cart.update_quantity(item_name,quantity)
            
            
        elif choice == 6:
            subtotal, gst, final_total = cart.calculate_bill()
                    
            print('\n ------ BILL ------')
            print('------------')
            print(f'Subtotal: Rs{subtotal}')
            print(f'GST (18%): Rs{gst: .2f}')
            print(f'Final Total: Rs{final_total: .2f}')
        
        
        elif choice == 7:
            order.place_order(cart)
        
        
        elif choice == 8:
            order.view_order_history()
        
        
        elif choice == 9:
            search_food()
        
        
        elif choice == 10:
            cart.clear_cart()
        
        
        elif choice == 11:
            print('Thank you For Using Food Ordering System!')
            break 
        else:
            print('Invalid Menu Option!')
            
            
    except ValueError:
        print('Please Enter Numbers Only!')
    except IndexError:
        print('Invalid Item Number!')
        
        
        