import json

class FileManager:    
    def __init__(self, filename):
        self.filename = filename
    
    def write_file(self, content, mode='w'):
        try:
            with open(self.filename, mode, encoding='utf-8') as file:
                file.write(content)
            print(f"Данные успешно записаны в файл {self.filename}")
        except Exception as e:
            print(f"Ошибка при записи в файл: {e}")
    
    def read_file(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                content = file.read()
            return content
        except FileNotFoundError:
            print(f"Файл {self.filename} не найден")
            return None
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
            return None
    
    def append_file(self, content):
        self.write_file(content, mode='a')
    
    def write_json(self, data):
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
            print(f"JSON данные записаны в файл {self.filename}")
        except Exception as e:
            print(f"Ошибка при записи JSON: {e}")
    
    def read_json(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
            return data
        except FileNotFoundError:
            print(f"Файл {self.filename} не найден")
            return None
        except json.JSONDecodeError:
            print(f"Ошибка декодирования JSON в файле {self.filename}")
            return None


fm = FileManager("example.txt")


fm.write_file("Привет, мир!\nЭто тестовый файл.")
print("Содержимое файла:", fm.read_file())

fm.append_file("\nДобавленная строка.")
print("Обновленное содержимое:", fm.read_file())

data = {"имя": "Иван", "возраст": 25, "город": "Москва"}
fm_json = FileManager("data.json")
fm_json.write_json(data)
print("JSON данные:", fm_json.read_json())