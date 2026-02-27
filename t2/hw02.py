from pathlib import Path

def get_cats_info(path: str) -> list[dict[str, str, str]]:
    cats_info = []
    try:
        with open(path,mode='r',encoding='utf-8') as file:
            try:
                for line in file:
                    id, name, age = [field.strip() for field in line.split(',')]
                    cats_info.append({
                        'id': id,
                        'name': name,
                        'age': age,
                    })                    
            except ValueError:
                print(f'Файл пошкоджено, строка: {line}')   
                    
    except FileNotFoundError:
        print(f'Файл з іменем {path} не знайдено')    
    finally:
        return cats_info              

file_path = Path(__file__).parent
cats_info = get_cats_info(file_path / "cats_file.txt")
print(cats_info)