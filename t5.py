import json
from datetime import datetime
from typing import Any, Dict

class JSONSerializer:
    @staticmethod
    def to_json(obj: Any, indent: int = 2) -> str:
        def default_serializer(o):
            if isinstance(o, datetime):
                return o.isoformat()
            elif hasattr(o, '__dict__'):
                return {k: v for k, v in o.__dict__.items() if not k.startswith('_')}
            elif isinstance(o, set):
                return list(o)
            else:
                raise TypeError(f"Объект типа {type(o)} не сериализуем")
        
        try:
            return json.dumps(obj, default=default_serializer, 
                            ensure_ascii=False, indent=indent)
        except TypeError as e:
            return f"Ошибка сериализации: {e}"
    
    @staticmethod
    def from_json(json_str: str) -> Any:
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            print(f"Ошибка десериализации JSON: {e}")
            return None
    
    @staticmethod
    def save_to_file(obj: Any, filename: str, indent: int = 2):
        json_str = JSONSerializer.to_json(obj, indent)
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(json_str)
            print(f"Объект сохранен в файл {filename}")
        except Exception as e:
            print(f"Ошибка при сохранении в файл: {e}")
    
    @staticmethod
    def load_from_file(filename: str) -> Any:
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            return JSONSerializer.from_json(content)
        except FileNotFoundError:
            print(f"Файл {filename} не найден")
            return None
        except Exception as e:
            print(f"Ошибка при загрузке из файла: {e}")
            return None

class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email
        self.created_at = datetime.now()
    
    def __str__(self):
        return f"Person(name='{self.name}', age={self.age}, email='{self.email}')"

def demo_serializer():
    test_data = {
        "person": Person("Иван", 30, "ivan@example.com"),
        "numbers": [1, 2, 3, 4, 5],
        "nested_dict": {
            "key1": "value1",
            "key2": [1, 2, 3]
        },
        "timestamp": datetime.now(),
        "unique_numbers": {1, 2, 3, 4, 5}  # set
    }
    
    json_string = JSONSerializer.to_json(test_data)
    print("Сериализованный JSON:")
    print(json_string)
    
    JSONSerializer.save_to_file(test_data, "test_data.json")

    loaded_data = JSONSerializer.load_from_file("test_data.json")
    print("\nЗагруженные данные:")
    print(loaded_data)

demo_serializer()