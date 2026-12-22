# 1


stroka = ' Привет, Python! '
stroka = stroka.strip()
print(stroka, end=' / ')
print(stroka.upper(), end=' / ')
print(stroka.lower())

# 2


word = 'программа'
print(word[0], end=' / ')
print(word[-1], end=' / ')
print(word[:], end=' / ')
print(word[::-1])

# 3


stroka_2 = "Иванова Марья Ивановна"
parts = stroka_2.split()
print(*parts, sep='\n')
result = " | ".join(parts)
print(result)

# 4


fruits = {"яблоко": 80, "груша": 120}
fruits["слива"] = 150
fruits["яблоко"] = 90
del fruits["груша"]
print(fruits, end=' ')
quantity = len(fruits)
print(f"Количество оставшихся пар: {quantity}")

# 5


student_profile = {"name": "Саша",
                   "group": "ИВТ-21"}
print(student_profile.get("name"), end=" / ")
print(student_profile.get("age", "не указан"), end=" / ")
print("group" in student_profile)

# 6


score = {"Аня": 85,
          "Дима": 54,
          "Лера": 91
}
print("Ожидаемый вывод:")
for name, score  in score.items():
      if score >= 60:
        print(f"{name} — {score}")

# 7


stroka_3 = "москва санкт-петербург москва"
counts = {}
words = stroka_3.split() # разбила строку на список слов с помощью.split()

# создам список pairs и закину в него строки из словаря
pairs = []
for city in words:
    counts[city] = counts.get(city, 0) + 1

for city, count in counts.items():
    print(f"{city} {count}", end=" / ")
    # создам список pairs и закину в него строки из словаря
    print(" / ".join(pairs))