from datetime import datetime, timedelta

# 1. Текущая дата
now = datetime.now()
print(f"Сейчас: {now}")

# 2. Вычитание дней (например, 5 дней назад)
five_days_ago = now - timedelta(days=5)
print(f"5 дней назад было: {five_days_ago}")

# 3. Форматирование даты (strftime)
print(f"Красивый формат: {now.strftime('%A, %d %B %Y %H:%M:%S')}")

# 4. Разница между двумя датами
new_year = datetime(2027, 1, 1)
diff = new_year - now
print(f"До Нового года осталось: {diff.days} дней")