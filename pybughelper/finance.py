import sys

class PyBug(Exception):
    pass

class AutomaticATM:
    def __init__(self):
        # Saved pins as strings to match future user inputs consistently
        self.user_dict = {'arnav': {'balance': 100000, 'pin': '123456'}}
        self.run_atm()

    def __AutomaticATM__(self):
      self.__init__()

    def create_account(self):
        user_name = input('Enter your username: ').strip()
        if not user_name:
            print("Username cannot be empty.")
            return

        pin = input('Enter your PIN: ').strip()
        self.user_dict[user_name] = {'balance': 0, 'pin': pin}
        print('Account Created successfully!\n')

    def menu(self):
        print("""
 ------------------------------------
      Welcome to the Automatic ATM
 ------------------------------------
 Select one of the following options:
 1. Check Balance
 2. Withdraw Money
 3. Deposit Money
 4. Change PIN
 5. Exit/Logout
 ------------------------------------""")

        choice = input('Enter choice (1-5 or name): ').strip().lower()
        return choice

    def clear_console(self):
        # Prints visual space to mimic clearing screen
        print('\n' * 5)

    def check_balance(self, username):
        balance = self.user_dict[username]['balance']
        print(f'\nYour current balance is: ₹{balance}')

    def withdraw_money(self, username):
        current_balance = self.user_dict[username]['balance']
        print(f'\nYour current balance is: ₹{current_balance}')

        try:
            to_get = int(input('Enter money to withdraw: '))
            if to_get <= 0:
                print("Amount must be greater than zero.")
            elif to_get > current_balance:
                print("Insufficient funds!")
            else:
                self.user_dict[username]['balance'] -= to_get
                print(f'Here is your ₹{to_get}')
                print(f'Your new balance is: ₹{self.user_dict[username]["balance"]}')
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    def deposit_money(self, username):
        print(f'\nYour current balance is: ₹{self.user_dict[username]["balance"]}')

        try:
            to_give = int(input('Enter money to deposit: '))
            if to_give <= 0:
                print("Amount must be greater than zero.")
            else:
                self.user_dict[username]['balance'] += to_give
                print(f'₹{to_give} deposited successfully!')
                print(f'Your new balance is: ₹{self.user_dict[username]["balance"]}')
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    def change_pin(self, username):
        old_pin = input('Enter old PIN: ').strip()
        if old_pin == self.user_dict[username]['pin']:
            new_pin = input('Enter new PIN: ').strip()
            self.user_dict[username]['pin'] = new_pin
            print('PIN changed successfully!')
        else:
            print('Incorrect PIN. Action aborted.')

    def start_machine(self, username):
        while True:
            to_do = self.menu()

            if to_do in ['1', 'check', 'balance', 'check balance']:
                self.check_balance(username)
            elif to_do in ['2', 'withdraw', 'money', 'withdraw money']:
                self.withdraw_money(username)
            elif to_do in ['3', 'deposit', 'deposit money']:
                self.deposit_money(username)
            elif to_do in ['4', 'change', 'pin', 'change pin']:
                self.change_pin(username)
            elif to_do in ['5', 'exit', 'logout']:
                print("Logged out successfully.")
                break
            else:
                print("Invalid option selected. Logging out.")
                break

            self.clear_console()

    def run_atm(self):
        # Main application loop preventing memory leak/recursion issues
        while True:
            print("\n=== ATM LOGIN ===")
            username = input('Enter your username (or type "exit" to shut down): ').strip()

            if username.lower() == 'exit':
                print("Thank you for using our ATM system. Goodbye!")
                sys.exit()

            if username in self.user_dict:
                pin = input('Enter your pin: ').strip()
                # Correctly pulling user specific pin from dictionary
                if pin == self.user_dict[username]['pin']:
                    self.start_machine(username)
                else:
                    print('Sorry! Incorrect pin!')
            else:
                print('Your account does not exist right now.')
                to_create = input('Do you want to create an account? (yes/no): ').strip().lower()
                if to_create == 'yes':
                    self.create_account()
                else:
                    print('Goodbye!')

# To run the machine:
if __name__ == "__main__":
    AutomaticATM()
