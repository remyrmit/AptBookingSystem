"""
Alexandra Remy de St Martin
"""

# impoting a library to check the correct date format and get a timestamp fro the receipt
import datetime

"""defining a class "Guest" for all the existing and new users with a conscltructor to initialize the attributes and appropriate getters,
setters and methods as described in the specification """
class Guest:
    def __init__(self, ID, name, reward):
        self._ID = ID
        self._name = name
        self._reward = reward
        self._reward_rate = 100  
        self._redeem_rate = 1   

    # getter for ID
    @property
    def ID(self):
        return self._ID

    # getter for name
    @property
    def name(self):
        return self._name

    # getter for reward
    @property
    def reward(self):
        return self._reward
    
    # setter for reward
    @reward.setter
    def reward(self, new_reward):
        self._reward = new_reward

    # getter for reward rate
    @property
    def reward_rate(self):
        return self._reward_rate

    # getter for redeem rate
    @property
    def redeem_rate(self):
        return self._redeem_rate

    # method to calculate reward based on total cost
    def get_reward(self, total_cost):
        return round(total_cost * self._reward_rate / 100)

    # method to update the reward points
    def update_reward(self, value):
        self._reward += value

    # method to set the reward rate
    def set_reward_rate(self, new_rate):
        self._reward_rate = new_rate

    # method to set the redeem rate
    def set_redeem_rate(self, new_rate):
        self._redeem_rate = new_rate

    # method to display guest information
    def display_info(self):
        print(f"Guest ID: {self.ID}")
        print(f"Guest Name: {self.name}")
        print(f"Reward Points: {self.reward}")
        print(f"Reward Rate: {self.reward_rate}%")
        print(f"Redeem Rate: {self.redeem_rate}%")

"""defining a class "Product" to store information for all the products in the system, 
with a conscltructor to initialize the attributes and appropriate getters 
and methods as described in the specification """
class Product:

    # constructor
    def __init__(self, ID, name, price):
        self._ID = ID
        self._name = name 
        self._price = price

    # getter for ID
    @property
    def ID(self):
        return self._ID
    
    # getter for name
    @property
    def name(self):
        return self._name

    # getter for price
    @property
    def price(self):
        return self._price
    
    # method to display information
    def display_info(self):
        pass 

"""this class in inhereting from the class "Product" and stores information on Apartments. 
its constructor is using the same attributes through
a "super" method, and a new attribute "capacity" is introduced"""
class ApartmentUnit(Product):

    # constructor
    def __init__(self, ID, name, price, capacity):
        super().__init__(ID, name, price)
        self._capacity = capacity

    # getter for capacity
    @property
    def capacity(self):
        return self._capacity
    
    # method to print apartment details
    def display_info(self):
        print(f"Apartment ID: {self.ID}")
        print(f"Apartment name: {self.name}")
        print(f"Price per night: ${self.price}")
        print(f"Capacity: {self.capacity}")
        
"""this class in inhereting from the class "Product" and stores all the information on Supplementary items.
its constructor is using the same attributes through a "super" method"""
class SupplementaryItems(Product):

    # constructor
    def __init__(self, ID, name, price):
        super().__init__(ID, name, price)
 
    def display_info(self):
        print(f"Supplementary Item ID: {self.ID}")
        print(f"Supplementary Item name: {self.name}")
        print(f"Price: ${self.price}")

"""this class in inhereting from the class "Product and stores information on packages with multiple items.
in the constructor we add more parameters to get all the required information for a bundle to exist."""
class Bundle(Product):
    def __init__(self, ID, name, unit_ID, supplementary_items, original_price):
       if not ID.startswith('B'):
            raise ValueError("Bundle ID must start with 'B'")

       discounted_price = original_price * 0.8
       super().__init__(ID, name, discounted_price)
       self._unit_ID = unit_ID
       self._supplementary_items = supplementary_items
       self._original_price = original_price

    # getter for unit ID
    @property
    def unit_ID(self):
        return self._unit_ID

    # getter for sup item
    @property
    def supplementary_items(self):
        return self._supplementary_items

    # method to display all the information
    def display_info(self):
        print(f"Bundle ID: {self.ID}")
        print(f"Bundle Name: {self.name}")
        print(f"Apartment Unit ID: {self.unit_ID}")
        print(f"Supplementary Items: {', '.join(self.supplementary_items)}")
        print(f"Original Price: ${self._original_price:.2f}")
        print(f"Discounted Price (80% of original): ${self.price:.2f}")


"""this class is created to store all the order information and then to calculate all the costs, discounts, rewards, etc 
I start with calculating the apartemnt cost based on the price and lenght of stay, then calcualting the sup items, 
getting the "original" total cost and then calcualting the cost based on reards used/not. 
Then updating the guests' rewards in the system and displaying the earned rewards."""
class Order:
    # constructor
    def __init__(self, guest, product, length_of_stay, supplementary_items=None):
        self._guest = guest
        self._product = product 
        self._length_of_stay = length_of_stay
        self._supplementary_items = supplementary_items if supplementary_items else []  

    # method to calculate the costs for apartment, supplementary items, used and earned rewards
    def compute_cost(self, use_rewards):
      
        apartment_cost = float(self._product.price) * self._length_of_stay

        supplementary_cost = sum(float(item.price) * int(quantity) for item, quantity in self._supplementary_items)

        original_total_cost = apartment_cost + supplementary_cost

        discount = 0
        if use_rewards and self._guest.reward > 0:
            discount = min(self._guest.reward / self._guest._reward_rate, original_total_cost)

        final_total_cost = original_total_cost - discount

        if use_rewards:
            self._guest.reward -= discount * self._guest._reward_rate

        earned_rewards = round(final_total_cost)
        self._guest.reward += earned_rewards

        return {
            'original_total_cost': original_total_cost,
            'discount': discount,
            'final_total_cost': final_total_cost,
            'earned_rewards': earned_rewards,
            'used_reward_points': discount * self._guest._reward_rate if use_rewards else 0
        }


"""This class is created to store all the records in the sytem. We can read the files; find and list all the guests and products; 
and we can also claculate the bundle price."""
class Records:

    # constructor stores guest and product info
    def __init__(self):
        self._guest_list = []
        self._product_list = []

   # method to read guest info from a file 
    def read_guests(self, file_name):
        try:
            file = open(file_name, "r")
        except FileNotFoundError as fileNotFound:
            print('"Guest" file is not found. The program will be closed now.')
            exit()

        line = file.readline()

        while line: 
            line_field = line.strip().split(",")

            guest_ID = int(line_field[0])
            guest_name = line_field[1]
            reward = float(line_field[3])
            
            guest = Guest(guest_ID, guest_name, reward)
            self._guest_list.append(guest)

            line = file.readline()

        file.close()

    # method to read product info from a file and save it to appropriate lists
    def read_products(self, file_name):
        try:
            file = open(file_name, "r")
        except FileNotFoundError as fileNotFound:
            print('"Product" file is not found. The program will be closed now.')
            exit()

        line = file.readline()

        while line:
            line_field = line.strip().split(",")

            if line_field[0].startswith("U"):
                apartment = ApartmentUnit(line_field[0], line_field[1], line_field[2], line_field[3])
                self._product_list.append(apartment)
            elif line_field[0].startswith("SI"):

                sup_item = SupplementaryItems(line_field[0], line_field[1], line_field[2])
                self._product_list.append(sup_item)
            elif line_field[0].startswith("B"):
                ID = line_field[0]
                name = line_field[1]
                unit_ID = line_field[2]
                supplementary_items = line_field[3:-1]  
                original_price = float(line_field[-1])  

                bundle = Bundle(ID, name, unit_ID, supplementary_items, original_price)
                self._product_list.append(bundle)
    
            else:
                pass

            line = file.readline()

        file.close()


    # method to find guests in the list using a for loop to iterate through 
    def find_guests(self, search_value):
        for guest in self._guest_list:
            if str(search_value) == str(guest.ID) or str(search_value).strip().lower() == str(guest.name).strip().lower():
                return guest
        return None

    # method to find products in the list using a for loop to iterate through
    def find_products(self, search_value):
        for product in self._product_list:
            if str(search_value) == str(product.ID) or str(search_value).strip().lower() == str(product.name).strip().lower():
                return product
        return None 

    # method to print guest details using a for loop to iterate through
    def list_guests(self):
        for guest in self._guest_list:
            print("Guest ID: {}, Name:{}, Reward: {}, Reward rate: {}, Redeem rate: {}".format
                  (guest.ID, guest.name, guest.reward, guest.reward_rate, guest.redeem_rate))

    # method to print product details depending on the typy: ApartemntUnit, SupplementaryItem or a Bundle
    def list_products(self, product_type):
        for product in self._product_list:
            if product_type == "ApartmentUnit" and isinstance(product, ApartmentUnit):
                print("Apartment ID: {}, Name: {}, Price: {}, Capacity: {}".format
                (product.ID, product.name, product.price, product.capacity))
            elif product_type == "SupplementaryItems" and isinstance(product, SupplementaryItems):
                print("Supplementary Item ID: {}, Name: {}, Price: {}".format
                (product.ID, product.name, product.price))
            elif product_type == "Bundle" and isinstance(product, Bundle):
                item_counts = {}
                for item in product.supplementary_items:
                    if item in item_counts:
                        item_counts[item] += 1
                    else:
                        item_counts[item] = 1
                components = [product.unit_ID] 
                for item, count in item_counts.items():
                    if count > 1:
                        components.append(f"{count} x {item}")
                    else:
                        components.append(item)

                components_str = ", ".join(components)
                print(f"Bundle ID: {product.ID}, Name: {product.name}, Components: {components_str}, Price: {product.price:.2f}")

    # this method is used to calcualte the bundle price (implementing the discount as stated in the assigment)
    def calculate_bundle_price(self, products):
        total_price = 0

        apartment_unit = next((product for product in products if product.ID == self._unit_ID), None)
        if apartment_unit:
            total_price += apartment_unit.price  

        for item_id in self._supplementary_items:
            supplementary_item = next((product for product in products if product.ID == item_id), None)
            if supplementary_item:
                total_price += supplementary_item.price  

        bundle_price = 0.8 * total_price
        return round(bundle_price, 2)  

# creating an instance of a class to use further in the program
records = Records()
records.read_guests("./data/guests.csv")
records.read_products("./data/products.csv")

""" This class is for all the menu options: make a booking, display sup items, guests, bundles, 
update apartment/sup items, update reward and redeem rates; all the other methods support excisting ones, for example, the methods to get
the correct inputs/ids in the def make booking () method, print the receipt, etc
"""
class Operations:

    # constructor
    def __init__(self, records):
        self.records = records

    # I am implementing private methods here because they for internal use only (encapsulation)
    # private method to get date from user input
    def __get_user_input_date(self, message_type):
        checkin_message = 'Please enter your check-in date (dd/mm/yyyy): '
        checkout_message = 'Please enter your check-out date (dd/mm/yyyy): '
        message = ''

        if message_type == 'in':
            message = checkin_message
        elif message_type == 'out':
            message = checkout_message

        input_date = input(message)
        format_str = '%d/%m/%Y'

        try:
            datetime_obj = datetime.datetime.strptime(input_date, format_str)
            return datetime_obj.date()
        
        except ValueError:
             raise InvalidDateFormatError("Invalid date format. Please use dd/mm/yyyy.")

    # I am implementing private methods here because they for internal use only (encapsulation)
    # private method to get a valid guest name, if not a correct imput, an exception is raised
    def __get_guest_name(self):
        guest_name = input('\nPlease enter the name of the main guest: ')

        if not guest_name.replace(" ", "").isalpha():
            raise NotValidGuestNameException("Name must contain only alphabetic characters.")
            
        return guest_name
    
    # I am implementing private methods here because they for internal use only (encapsulation)
    # private method to get a valid apartemnt  name, if not the correct name, an exception is raised
    def __get_apartment_name(self):
        apartment_name = input('Please enter the apartment ID (e.g., U12swan): ')

        # Search for the apartment in the product list
        for product in self.records._product_list:
            if isinstance(product, ApartmentUnit) and product._ID == apartment_name:
                return (product._ID, product._capacity)

        raise NotValidProductID("Error. Invalid ID.")
    
    # I am implementing private methods here because they for internal use only (encapsulation)
    # private method to get a valid itemt name
    def __get_item_name(self):
        sup_item_id = input('Please enter a supplementary item ID (e.g. SI1): ')
        
        if not any(product._ID == sup_item_id for product in self.records._product_list if isinstance(product, SupplementaryItems)):
            raise NotValidProductID("Error. Invalid ID.")
        
        return sup_item_id
    
    # I am implementing private methods here because they for internal use only (encapsulation)
    # method to get a bundle name
    def __get_bundle_name(self):

        bundle_id = input('Please enter a bundle ID (e.g. B1): ')

        if not any(product._ID == bundle_id for product in self.records._product_list if isinstance(product, Bundle)):
            raise NotValidProductID("Error. Invalid Bundle ID.")
        return bundle_id

    # private method to get a valid item quantity, if the quntity is not a positive integer, exceptions are raised 
    def __get_item_quantity(self):
        quantity_flag = True
        while quantity_flag:
            try:
                item_quantity = input('Please enter quantity: ')
                if item_quantity.isalpha():
                    raise NotValidQuantity("Error. Enter a number.")
                
                item_quantity = int(item_quantity)
                if item_quantity <= 0:
                    raise NotValidQuantity("Error. Invalid quantity.")
                
                quantity_flag = False 

            except ValueError as v:
                print(v)
            
            except NotValidQuantity as e:
                print(e)

        return item_quantity

    # private method to get a valid number of guests 
    def __get_number_of_guests(self):
        while True:
            try:
                number_of_guests = input('Please enter the number of guests: ')
                number_of_guests = int(number_of_guests)

                if number_of_guests <= 0:
                    print("Error. Please enter a valid number.")
                else:
                    return number_of_guests  

            except ValueError:
                print("Error. Please enter a valid integer.")


    # a global variable for a list to be used when ordering an etra bed
    global supplementary_item_extra_bed_list
    supplementary_item_extra_bed_list = []

    """method to make a booking: here I validate the guest name, check for the date format, get the correct input for the number of guests
    check the apartment name and its capacity - if the guest number is higher, offer extra beds; then I calculate the lenght of stay 
    based on teh user checkin and checkout dates, handle the exceptions. I also offer sup items and bundles and make sure they are valid. 
    Users can order miltiple items and quantities. They get an options to use or not use their rewards. 
    Then I create an Order object and compute all the costs. At the end, a receipt is printed based on all the items that have been ordered. 
    """
    def make_booking(self):
        guest_name = ''
        user_name_flag = True
        while user_name_flag:
            try: 
                guest_name = self.__get_guest_name()
                user_name_flag = False
            except NotValidGuestNameException as e:
                print(e)
        
        guest = self.records.find_guests(guest_name)
        
        # if the guest is not in the list, create a new guest
        if guest is None:
            guest_ID = len(self.records._guest_list) + 1  
            reward = 0
            new_guest = Guest(guest_ID, guest_name, reward)
            self.records._guest_list.append(new_guest)
            guest = new_guest
            print(f"{guest_name}'s reward points: {guest.reward}")
            
        else:
            print(f"{guest_name}'s reward points: {guest.reward}")

        # checking thst the input is correct
        num_guests = self.__get_number_of_guests()
       
        # checking for the apartment name
        apartment_name = ''
        apartment_capacity = 0
        apt_name_flag = True
        while apt_name_flag:
            try: 
                apartment_name, apartment_capacity = self.__get_apartment_name()
                apt_name_flag = False
            except NotValidProductID as e:
                print(e)

        # checking the number og guests against the capacity 
        # if the number of guests exceeds, offering max 2 beds
        if num_guests  > int(apartment_capacity):
            print('Please consider ordering extra beds. 1 extra bed can add 2 more people for the room capacity. The number of extra beds must not exceed 2')
            number_of_extra_beds = int(input('Please enter the number of beds: '))

            while number_of_extra_beds < 1 or number_of_extra_beds > 2:
                number_of_extra_beds = int(input('Please enter the valid number of extra beds: '))
            
            updated_capacity = int(apartment_capacity) + (number_of_extra_beds * 2)

            if num_guests > updated_capacity:
                 print('The booking cannot proceed')
                 main()
            else:
                supplementary_item_extra_bed_list.append((SupplementaryItems('SI_Bed', 'Extra bed', 10), number_of_extra_beds))
        
        # getting a timestamp for the date 
        booking_date = datetime.date.today() 
        checkin_date = None
        checkout_date = None
        while checkin_date is None:
            try:
                checkin_date = self.__get_user_input_date('in')

                if checkin_date < booking_date:
                    raise EarlyCheckInError("Error. Check-in date cannot be earlier than today's date.")

            except InvalidDateFormatError as e:
                print(e) 
                checkin_date = None  
            except EarlyCheckInError as e:
                print(e)  
                checkin_date = None  

        while checkout_date is None:
            try:
                checkout_date = self.__get_user_input_date('out')

                if checkout_date < booking_date:
                    raise EarlyCheckOutError("Error. Check-out date cannot be earlier than the booking date.")

                if checkout_date < checkin_date:
                    raise CheckoutError("Error. Check-out date cannot be earlier than the check-in date.")

                if checkin_date == checkout_date:
                    raise SameDayCheckOutError("Error. Check-in date cannot be the same as the check-out date.")

            except InvalidDateFormatError as e:
                print(e) 
                checkout_date = None  
            except EarlyCheckOutError as e:
                print(e)  
                checkout_date = None 
            except CheckoutError as e:
                print(e) 
                checkout_date = None 
            except SameDayCheckOutError as e:
                print(e)  
                checkout_date = None 

        # calculating the amount of days 
        length_of_stay_full = checkout_date - checkin_date
        length_of_stay = length_of_stay_full.days
        
        booking_date = datetime.datetime.now()
        booking_date_string = booking_date.strftime('%d/%m/%Y').lstrip('0').replace('/0', '/')

        supplementary_items = []

        order_sup_item = input("\nWould you like to order a supplementary item? (yes/no): ").strip().lower()
        
        # If the user selects 'yes', loop to get the item details
        if order_sup_item == "yes":
            ordering_sup_items = True
            while ordering_sup_items:
                sup_item_id = ''
                item_id_flag = True
                while item_id_flag:
                    try: 
                        sup_item_id = self.__get_item_name()  
                        item_id_flag = False
                    except NotValidProductID as e:
                        print(e)

                item_quantity = self.__get_item_quantity()  

                supplementary_item = self.records.find_products(sup_item_id)

                if supplementary_item:
                    supplementary_items.append((supplementary_item, item_quantity))

                another_item = input("Would you like to order another supplementary item? (yes/no): ").strip().lower()
                if another_item == "no":
                    ordering_sup_items = False
        else:
            print("No supplementary items selected.")

        # offering to order the bundle
        order_bundle = input("\nWould you like to order a bundle? (yes/no): ").strip().lower()
        bundle_info = None 
        
        if order_bundle == "yes":
            bundle_id = ''
            bundle_id_flag = True
            while bundle_id_flag:
                try:
                    bundle_id = self.__get_bundle_name()
                    bundle_id_flag = False 
                except NotValidProductID as e:
                    print(e)

            bundle = self.records.find_products(bundle_id)  
            bundle_sub_total = float(bundle.price) 
            bundle_info = f"{bundle.ID:<6} {bundle.name:<10} {bundle.price:>9.2f}"
            
        # asking to use the rewards
        use_rewards = input("\nDo you want to use your reward points for a discount? (yes/no): ").strip().lower() == 'yes'

        apartment = self.records.find_products(apartment_name)
        # creating an instance of a class
        order = Order(guest, apartment, length_of_stay, supplementary_items=supplementary_items)
        
        # getting this variable to include in the receipt
        cost_info = order.compute_cost(use_rewards)

        print("\n" + "=" * 85)
        print(f"{'Guest name:':<20}{guest._name}")
        print(f"{'Number of guests:':<20}{num_guests}")
        print(f"{'Apartment name:':<19}{apartment.name}") 
        print(f"{'Apartment rate:':<20}${apartment.price} (AUD)") 
        print(f"{'Check-in date:':<20}{checkin_date.strftime('%d/%m/%Y')}")
        print(f"{'Check-out date:':<20}{checkout_date.strftime('%d/%m/%Y')}")
        print(f"{'Length of stay:':<20}{length_of_stay} (nights)")
        print(f"{'Booking date:':<20}{booking_date_string}")
        print(f"{'\nSub-total:':<21}${cost_info['original_total_cost']} (AUD)")
        print("-" * 85)

        # add extra beds 
        supplementary_items.extend(supplementary_item_extra_bed_list)

        # only print supplementary items section if there are any items
        if supplementary_items:
            print("Supplementary items:")
            print("ID                    Name             Quantity    Unit Price $          Cost $")
            supplementary_items_sub_total = 0 
            for item, quantity in supplementary_items:
                item_cost = float(item.price) * int(quantity)  
                supplementary_items_sub_total += item_cost 
                print(f"{item.ID:<20} {item.name:<17} {quantity:<11} ${item.price:<20} ${item_cost:<13}")

            print(f"{'\nSub-total: '}${supplementary_items_sub_total:.2f} (AUD)")
            print("-" * 85)

        if bundle_info:
            print("Bundle:")
            print("ID      Name                         Price")
            print(bundle_info)
            print(f"{'\nBundle Sub-total:':<19}${bundle_sub_total:.2f} (AUD)")
            print("-" * 85)

        # Print totals and rewards
        print(f"{'Total cost:':<28}${cost_info['final_total_cost']} (AUD)")
        print(f"{'Reward points to redeem:':<28}{cost_info['used_reward_points']} points")
        print(f"{'Discount based on points:':<28}${cost_info['discount']} (AUD)")
        print(f"{'Final total cost:':<28}${cost_info['final_total_cost']} (AUD)")
        print(f"{'Earned rewards:':<28}{cost_info['earned_rewards']} points")
        print("\nThank you for your booking!")
        print("We hope you will have an enjoyable stay.")
        print("=" * 85)


    # this method displays existing guests
    def display_guests(self):
        self.records.list_guests()

    # this method displays existing apartments
    def display_apartments(self):
        self.records.list_products('ApartmentUnit')

    # this method displays existing sup items
    def display_sup_items(self):
        self.records.list_products('SupplementaryItems')

    def display_bundles(self):
        self.records.list_products("Bundle")

    # in this method, you need to enter a vaild apartment ID and then a new price + capacity to update it 
    #  if all the user inputs are correct, update the apartment unit's price and capacity
    def update_apt_units(self):

        updating = True 

        while updating:  
            update_apt = input('\nPlease enter the apartment id, rate, and capacity (e.g. U12swan 95.0 3): ')
            update = update_apt.split() 

            if len(update) == 3: 
                apt_id = update[0]  
                
                if (apt_id.startswith('U') and len(apt_id) >= 3 and 
                    apt_id[1:3].isdigit() and apt_id[3:].isalpha()):
                    
                    apartment = self.records.find_products(apt_id) 
                    if apartment and isinstance(apartment, ApartmentUnit): 
                        try:
                            rate = float(update[1])  
                            capacity = int(update[2])  
                            
                            apartment._price = rate
                            apartment._capacity = capacity
                            print(f'\nUpdated apartment: {apt_id}, ${rate}, capacity: {capacity}.')
                            updating = False 
                        except ValueError:  
                            print('Error. Invalid format. Please enter a valid rate and capacity.')
                    else:
                        print("Error. Incorrect apartment ID.")
                else:
                    print("Error. Apartment ID must start with 'U', followed by two digits, and can have any amount of letters.")
            else:
                print('Error. Incorrect format. Please provide three elements: id, rate, and capacity.')
    
    
    #  the product is an existing product, the newly entered price will replace the
    # existing price. If the product is new, then it, its price will be added to the data collection of the program. 
    def update_sup_items(self):
        updating = True 

        while updating:
            update_items_input = input("\nPlease enter items' name & price (e.g., Car Park 25, Shampoo 9): ")
            entered_items = update_items_input.split(',')  
            added_items = [] 
            valid_input = True  

            for items in entered_items:
                update = items.rsplit(maxsplit=1) 

                if len(update) == 2:
                    item_name = update[0].strip() 
                    try:
                        item_price = float(update[1].strip()) 
                        if item_price <= 0:
                            print('Error. Invalid price.')
                            valid_input = False
                    except ValueError:
                        print('Error. Enter a valid price.')
                        valid_input = False

                    if valid_input:
                        # Find if the item already exists in the product list
                        supplementary_item = self.records.find_products(item_name)
                        if supplementary_item:
                            # If the product exists, update the price
                            if isinstance(supplementary_item, SupplementaryItems):
                                print(f"\nUpdating price of {item_name} from {supplementary_item.price} to {item_price}.")
                                supplementary_item._price = item_price 
                                added_items.append((item_name, item_price)) 
                            else:
                                print(f"Error. {item_name} is not a supplementary item.")
                        else:
                            new_sup_item = SupplementaryItems(f"SI{len(self.records._product_list) + 1}", item_name, item_price)
                            self.records._product_list.append(new_sup_item)
                            print(f"\nAdded new item: {item_name} with price ${item_price}.")
                            added_items.append((item_name, item_price))  
                else:
                    print('Error. Enter correct info.')
                    valid_input = False

            if valid_input:
                if added_items:
                    print("\nAdded/Updated items:")
                    for item, price in added_items:
                        print(f"{item}: ${price}")
                updating = False 

        print(records.list_products("SupplementaryItems"))


    # this method updates the bundle items if the bundle already exists and if not, creates a new one
    def update_bundles(self):
        updating = True  

        while updating:
            update_bundle_input = input("\nPlease enter the bundle's ID, unit ID, items, and price (e.g., 'B5 U12swan SI2 175'): ")
            entered_data = update_bundle_input.split()  
            valid_input = True 
            
            if len(entered_data) < 4:
                print("Error. Please provide at least a name, apartment unit ID, and price.")
                valid_input = False
            else:
                bundle_name = entered_data[0]
                apartment_unit_id = entered_data[1]
                component_ids = entered_data[2:-1] 
                try:
                    original_price = float(entered_data[-1]) 
                    if original_price <= 0:
                        print("Error. Price must be greater than zero.")
                        valid_input = False
                except ValueError:
                    print("Error. Invalid price format.")
                    valid_input = False

                if valid_input:
                    # check if apartment unit exists
                    apartment_unit = self.records.find_products(apartment_unit_id)
                    if apartment_unit and isinstance(apartment_unit, ApartmentUnit):
                        supplementary_items = []
                        invalid_items = False

                        # check if all supplementary items exist
                        for item_id in component_ids:
                            item = self.records.find_products(item_id)
                            if item and isinstance(item, SupplementaryItems):
                                supplementary_items.append(item_id)
                            else:
                                print(f"Error. Invalid supplementary item ID: {item_id}.")
                                invalid_items = True
                                break

                        if not invalid_items:
                            # check if the bundle already exists
                            bundle_id = f"B{len(self.records._product_list) + 1}"  # Generate new ID for the bundle
                            existing_bundle = self.records.find_products(bundle_name)
                            
                            if existing_bundle and isinstance(existing_bundle, Bundle):
                                print(f"\nUpdating existing bundle: {bundle_name}.")
                                existing_bundle._original_price = original_price
                                existing_bundle._price = original_price * 0.8  # Apply 20% discount
                                existing_bundle._unit_ID = apartment_unit_id
                                existing_bundle._supplementary_items = supplementary_items
                                print(f"Updated Bundle: {bundle_name} with discounted price ${existing_bundle.price:.2f}.")
                            else:
                                new_bundle = Bundle(bundle_id, bundle_name, apartment_unit_id, supplementary_items, original_price)
                                self.records._product_list.append(new_bundle)
                                print(f"\nAdded new bundle: {bundle_name} with discounted price ${new_bundle.price:.2f}.")
                    else:
                        print(f"Error. Invalid apartment unit ID: {apartment_unit_id}.")
                        valid_input = False

            if valid_input:
                updating = False  

        #self.records.list_products("Bundle")

    # this method is used to agjust the reward rate for all of the existing guests. Check that the inout us greater than 0 
    # and is a number
    def adjust_reward_rate(self):
        reward_rate = False  
        while not reward_rate:
            try:
                new_rate = float(input("\nEnter the new reward rate: "))

                if new_rate <= 0:
                    raise ValueError("Error. The reward rate must be greater than zero.")
                
                for guest in self.records._guest_list: 
                    guest.set_reward_rate(new_rate)
                
                print(f"Updated reward rate: {new_rate}%.")
                reward_rate = True  

            except ValueError as e:
                print(e)
                print("Error. Please enter a valid number.")



    # this method is used to agjust the redeem rate for all of the existing guests. Check that the inout us greater than 0 
    # and is a number
    def adjust_redeem_rate(self):
        redeem_rate = False 

        while not redeem_rate:
            try:
                new_rate = float(input("\nEnter the new redeem rate: "))

                if new_rate < 1:
                    raise ValueError("Error. The redeem rate must be 1% or higher.")

                for guest in self.records._guest_list:
                    guest.set_redeem_rate(new_rate)
                
                print(f"Updated redeem rate: {new_rate}%.")
                redeem_rate = True  

            except ValueError as e:
                print(e)
                print("Please enter a valid number.")



# function to display the menu
def display_user_menu():
    print("\nMenu Options:\n")
    print("1. Make a booking.")
    print("2. Display existing guests.")
    print("3. Display existing apartment units.")
    print("4. Display existing supplementary items.")
    print("5. Display existing bundles.")
    print("6. Add/update information of apartment units.")
    print("7. Add/update information of supplementary items.")
    print("8. Add/update information of bundles.")
    print("9. Adjust the reward rate of all guests.")
    print("10. Adjust the redeem rate of all guests.")
    print("0. Exit the program.\n")
        
# functions to define user's choice, once the number is entered, it goes to a specific method 
def display_user_options(user_input, operations):
        
        if user_input == "1":
            operations.make_booking()
        
        elif user_input == "2":
            operations.display_guests()

        elif user_input == "3":
            operations.display_apartments()

        elif user_input == "4":
            operations.display_sup_items()

        elif user_input == "5":
            operations.display_bundles()

        elif user_input == "6":
            operations.update_apt_units()

        elif user_input == "7":
            operations.update_sup_items()

        elif user_input == "8":
            operations.update_bundles()

        elif user_input == "9":
           operations.adjust_reward_rate()

        elif user_input == "10":
           operations.adjust_redeem_rate()

        elif user_input == "0":
            print("We hope to see you soon!")
            exit()

# all of these are custom exceptions

# when the guest name is not valid
class NotValidGuestNameException(Exception):
    pass        

# when product ID is incorrect
class NotValidProductID(Exception):
    pass

# when the qunatity is incorrect 
class NotValidQuantity(Exception):
    pass

# when the check-in date is earlier than the booking date
class EarlyCheckInError(Exception):
    pass
# when the check-out date is earlier than the booking date
class EarlyCheckOutError(Exception):
    pass

# when the check-out date is earlier than the check-in date
class CheckoutError(Exception):
    pass

# when the check-in date is the same as the check-out date
class SameDayCheckOutError(Exception):
    pass

# when the date format is invalid
class InvalidDateFormatError(Exception):
    pass

# this is the main function of the program that displays the menu options. I check for the correct number input (1-10) and if it's incorrect, 
# it keeps promting the user for the correct input
def main():
    records = Records()
    operations = Operations(records)

    operations.records.read_guests("./data/guests.csv")
    operations.records.read_products("./data/products.csv")

    while True:  
        display_user_menu()
        user_input = input("Please choose an option (1-10): ")

        # validate the user input
        while not user_input.isdigit() or not (0 <= int(user_input) <= 10):
            user_input = input("Invalid input. Please choose a correct option (1-10): ")

        display_user_options(user_input, operations)

# this function starts the whole program
if __name__=="__main__":
    main()

