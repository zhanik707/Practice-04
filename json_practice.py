import json

# 1. Парсинг JSON (строка -> словарь)
json_string = '{"name": "Nurayim", "university": "KBTU", "course": 1}'
data = json.loads(json_string)
print(f"Имя из JSON: {data['name']}")

# 2. Конвертация Python в JSON (словарь -> строка)
user_data = {
    "project": "Sairan Ziplines",
    "status": "In progress",
    "year": 2026
}
json_output = json.dumps(user_data, indent=4)
print("Сгенерированный JSON:")
print(json_output)

# 3. Чтение из файла (если файл sample-data.json существует)
try:
    with open('sample-data.json', 'r') as file:
        file_data = json.load(file)
        print("Файл успешно прочитан")
except FileNotFoundError:
    print("Файл sample-data.json не найден, создайте его для практики.")