import sys
import re

def parse_input(user_input: str) -> tuple[str, list[str]]:
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def is_valid_name(name: str) -> bool:
    return re.fullmatch(r'\w{2,}',name) != None

def is_valid_phone(phone: str) -> bool:
    return re.fullmatch(r'\d{12}',phone) != None

def add_contact(args: list[str], contacts: list[dict]) -> str:
    if (len(args) != 2):
        raise ValueError('Please enter the contact name and phone number separated by a space.')
    name, phone = args
    if not is_valid_name(name):
        raise ValueError('Name of contact is not valid. It should consist only of letters.')
    if contacts.get(name):
        raise ValueError(f"Contact {name} is already exists.")
    if not is_valid_phone(phone):
        raise ValueError('Phone is not valid. It must consist of 12 digits.')
    if phone in contacts.values():
        raise ValueError('The phone is already assigned to another contact.')
    contacts[name] = phone
    return "Contact added."

def change_contact(args: list[str], contacts: list[dict]) -> str:
    if (len(args) != 2):
        raise ValueError('Please enter the contact name and phone number separated by a space.')
    name, phone = args
    if not is_valid_name(name):
        raise ValueError('Name of contact is not valid. It should consist only of letters.')
    if not contacts.get(name):
        raise ValueError(f'Contact {name} not found.')
    if not is_valid_phone(phone):
        raise ValueError('Phone is not valid. It must consist of 12 digits.')
    if contacts[name] == phone:
        raise ValueError('The same contact number was entered.')
    if phone in contacts.values():
        raise ValueError('The phone is already assigned to another contact.')
    contacts[name] = phone
    return f"Contact {name} changed."

def show_phone(args: list[str], contacts: list[dict]) -> str:
    if (len(args) != 1):
        raise ValueError('Please, enter contact name only.')
    name = args[0]
    if not name in contacts:
        raise ValueError(f"Contact {name} not found.")
    return contacts.get(name)

def show_all(args:list[str], contacts: list[dict]) -> str:
    if (len(args) > 0):
        raise ValueError('Please, enter command without arguments.')
    return '\n'.join([f'{name} {phone}' for name, phone in contacts.items()])

def handle_command(command: str,args: list[str],contacts: list[dict]) -> None:
    try:
        if command in ["close", "exit"]:
            print("Good bye!")
            sys.exit()
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts)) 
        elif command == "all":
            print(show_all(args, contacts))        
        else:
            print("Invalid command.")
    except ValueError as e:
        print(e)
        

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        handle_command(command,args,contacts)
        
if __name__ == "__main__":
    main()