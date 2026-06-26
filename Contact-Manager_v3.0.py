contacts = {}

print('Welcome To Your Contact Book')
print('Please Select an Option')
print('(1) Add a Contact')
print('(2) View Your Contact Details')
print('(3) Search a Contact')
print('(4) Update a Contact')
print('(5) Remove a Contact')
print('(6) Exit')

choice = int(input('Enter your choice:- '))

def add_contact():
    add_name = input('Enter The Name Of Contact You Want To Add:- ')
    add_number = input('Enter The Number Of Contact You Want To Add:- ')
    contacts.update({add_name: add_number})
    print('Contact Added Successfully')
    choice = int(input('Enter your choice:- '))
    return choice

def view_contact():
    if contacts == {}:
        print('Contact Not Found')
        choice = int(input('Enter your choice:- '))
        return choice

    else:
        for item in contacts:
            print(item, '-', contacts[item])
        choice = int(input('Enter your choice:- '))
        return choice

def search_contact():
    search = input('Enter The Name Of Contact You Want To Search:- ')
    if search in contacts:
        print(f'{search} : {contacts[search]}')
        choice = int(input('Enter your choice:- '))
        return choice
    else:
        print('Contact Not Found')
        choice = int(input('Enter your choice:- '))
        return choice

def update_contact():
    update = input('Enter The Name Of Contact You Want To Update:- ')
    if update in contacts:
        new_number = input('Enter The Number Of Contact You Want To Update To:- ')
        contacts.update({update: new_number})
        choice = int(input('Enter your choice:- '))
        return choice
    else:
        print('Contact Not Found')
        choice = int(input('Enter your choice:- '))
        return choice

def remove_contact():
    rem_name = input('Enter The Name Of Contact You Want To Remove:- ')
    if rem_name in contacts:
        contacts.pop(rem_name)
        print('Contact Removed Successfully')
        choice = int(input('Enter your choice:- '))
        return choice
    else:
        print('Contact Not Found')
        choice = int(input('Enter your choice:- '))
        return choice


while choice != 6:

    if choice == 1:
       choice = add_contact()

    elif choice == 2:
        print("These are The Added Contacts:- ")
        choice = view_contact()

    elif choice == 3:
       choice = search_contact()

    elif choice == 4:
       choice = update_contact()

    elif choice == 5:
       choice = remove_contact()

print('Thank You for using our application')



