# -- coding: cp1251 -- 
import xml.etree.ElementTree as ET
import csv
import os

def create_test_xml(filename="library.xml"):
    """Створює файл XML, якщо його не існує, щоб програма мала з чим працювати"""
    if not os.path.exists(filename):
        root = ET.Element("library")
        
        
        data = [
            ("Python для Data Science", "Джейк Вандер", 2020, 850.00),
            ("Вивчаємо Python", "Марк Лутц", 2019, 1200.50),
            ("Чистий код", "Роберт Мартін", 2018, 600.00),
            ("Алгоритми і структури", "Томас Кормен", 2021, 1500.00),
            ("Вступ до XML", "Ерік Рей", 2015, 300.00)
        ]

        for title, author, year, price in data:
            book = ET.SubElement(root, "book")
            ET.SubElement(book, "title").text = title
            ET.SubElement(book, "author").text = author
            ET.SubElement(book, "year").text = str(year)
            ET.SubElement(book, "price").text = str(price)

        tree = ET.ElementTree(root)
        
        tree.write(filename, encoding="utf-8", xml_declaration=True)
        print(f"[SYSTEM] Створено тестовий файл '{filename}'")

def parse_xml_data(filename):
    """Парсинг XML файлу та перетворення даних у список словників"""
    dataset = []
    try:
        tree = ET.parse(filename)
        root = tree.getroot()

        for item in root.findall('book'):
            try:
                book = {
                    'title': item.find('title').text,
                    'author': item.find('author').text,
                    'year': int(item.find('year').text),
                    'price': float(item.find('price').text)
                }
                dataset.append(book)
            except (ValueError, AttributeError):
                print(f"[WARNING] Помилка даних в одному із записів XML. Пропуск.")
                continue
                
        return dataset

    except FileNotFoundError:
        print(f"[ERROR] Файл '{filename}' не знайдено.")
        return []
    except ET.ParseError:
        print(f"[ERROR] Помилка структури XML файлу.")
        return []

def filter_by_price(data, max_price):
    """Фільтрація списку книг за ціною"""
    result = [b for b in data if b['price'] <= max_price]
    return result

def save_to_csv(data, filename="filtered_books.csv"):
    """Збереження даних у CSV"""
    if not data:
        print("[INFO] Немає даних для збереження.")
        return
    
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["title", "author", "year", "price"])
            writer.writeheader()
            writer.writerows(data)
        print(f"[SUCCESS] Дані успішно збережено у '{filename}'")
    except Exception as e:
        print(f"[ERROR] Помилка запису файлу: {e}")

def main():
    xml_file = "library.xml"
    create_test_xml(xml_file) 
    
    current_books = []
    
    while True:
        print("\n" + "="*40)
        print(" СИСТЕМА ОБРОБКИ КНИГ (XML PARSER)")
        print("="*40)
        print("1. Завантажити дані з XML")
        print("2. Показати всі книги")
        print("3. Фільтрувати за ціною (Пошук дешевих)")
        print("4. Зберегти результат у CSV")
        print("0. Вихід")
        print("-" * 40)
        
        choice = input("Оберіть дію: ").strip()

        if choice == '1':
            current_books = parse_xml_data(xml_file)
            print(f"[INFO] Завантажено {len(current_books)} записів.")
        
        elif choice == '2':
            if not current_books:
                print("[INFO] Список порожній. Завантажте дані (пункт 1).")
            else:
                print(f"{'Назва':<30} | {'Ціна (грн)':<10}")
                print("-" * 45)
                for b in current_books:
                    print(f"{b['title']:<30} | {b['price']:<10}")

        elif choice == '3':
            if not current_books:
                print("[INFO] Спочатку завантажте дані.")
                continue
            try:
                limit = float(input("Введіть максимальну ціну: "))
                filtered = filter_by_price(current_books, limit)
                print(f"\nЗнайдено книг: {len(filtered)}")
                for b in filtered:
                    print(f" -> {b['title']} - {b['price']} грн")
                
             
                if input("Зберегти цей список? (так/ні): ").lower() == 'так':
                    save_to_csv(filtered)
            except ValueError:
                print("[ERROR] Введіть коректне число!")

        elif choice == '4':
            save_to_csv(current_books, "all_books_export.csv")
            
        elif choice == '0':
            print("Робота завершена.")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")

if __name__ == "__main__":
    main()