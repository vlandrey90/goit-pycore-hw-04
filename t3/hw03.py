from colorama import Fore, Style
from pathlib import Path
import sys

def path_tree(path:str,indent = 0) -> None:
    try:
        file = Path(path)
        if not file.exists():
            raise FileNotFoundError        
        if file.is_dir():
            print(f'{" "*indent}{Fore.BLUE}{file.name}{Style.RESET_ALL}')    
            for child_path in file.iterdir():
                path_tree(child_path,indent + 4)
        elif file.is_file():
            print(f'{" "*indent}{Fore.GREEN}{file.name}{Style.RESET_ALL}')
    except FileNotFoundError:
        print(f'{Fore.RED}Вказаний шлях не існує: {Fore.WHITE}{path}{Style.RESET_ALL}')     
        return None   
    
if __name__ == '__main__':    
    if len(sys.argv) != 2:
        print(f'{Fore.YELLOW}Необхідно передати абсолютний шлях до директорії в якості аргументу командного рядка '
              f'для візуалізації структури цієї директорії.{Style.RESET_ALL}')
        sys.exit()
    path_tree(sys.argv[1])    