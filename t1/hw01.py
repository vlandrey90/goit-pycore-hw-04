from pathlib import Path

def total_salary(path: str) -> tuple[float,float]:
    total = 0
    average = 0
    salaries_count = 0
    try:
        with open(path,mode='r',encoding='utf-8') as file:            
            try:
                for line in file:                
                    salary_data = line.strip().split(',')                        
                    _, salary_amount = salary_data
                    total += float(salary_amount)
                    salaries_count += 1                                    
            except ValueError:    
                print(f'Файл пошкоджено, строка: {line}')
                total = 0
                salaries_count = 0    
        
        if (salaries_count > 0):
            average = total / salaries_count    
                                
    except FileNotFoundError:
        print(f'Файл з іменем {path} не знайдено')
    finally:
        return total, average                   

file_path = Path(__file__).parent
total, average = total_salary(file_path / "salary_file.txt")

print(f"Загальна сума заробітної плати: {total:.2f}, Середня заробітна плата: {average:.2f}")