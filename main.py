#def() define a funtion
# while loop run until condition runs false
# condtion 'True' so loop will run forever until we say stop
contact_file = 'data/contact.txt'

def add_contact():
    name = input("Enter the contant's name:")
    phone = input("Enter the contact's phone #:")
    
    with open(contact_file, 'a') as f:
        f.write(f'{name}: {phone}\n')
 #if successful:
    print(f'{name} has been added to your contacts!')


def view_contact():
    try:
        with open(contact_file, 'r') as f:
            contacts = f.readlines()

            if not contacts:
                print('Your contact list is empty')
            else: 
                print('Your contact list:')
                for contact in contacts:
                    print(contact, end='')
    except FileNotFoundError:
        raise FileNotFoundError('Your Contact list is empty')


def main():
    
    while True:
        print('\nConcat list Application')
        print('1. Add Contact') 
        print('2. View Contact')
        print('3. Quit')
        choice = input('Enter your choice:')

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contact()
        elif choice == '3':
            print('Goodbye')
            break
        else:
            print('invalid, please try again')

    
#this code below makes sure function is not run upon import
#only run upon calling, not upon import

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")

