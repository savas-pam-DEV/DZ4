print("=== Завдання 1 ===")
num = float(input("Введіть число: "))
power = int(input("Введіть степінь (0-7): "))

if 0 <= power <= 7:
    print("Результат:", num ** power)
else:
    print("Степінь повинна бути від 0 до 7")


print("\n=== Завдання 2 (FizzBuzz) ===")
n = int(input("Введіть число від 1 до 100: "))

if n < 1 or n > 100:
    print("Помилка! Число не в діапазоні 1-100")
else:
    if n % 3 == 0 and n % 5 == 0:
        print("Fizz Buzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)


print("\n=== Завдання 3 (Ресторан) ===")
print("Закуски: salad (5$), soup (7$)")
starter = input("Оберіть закуску: ")

print("Основні: chicken (10$), fish (12$)")
main = input("Оберіть основну страву: ")

print("Десерти: icecream (3$), fruits (4$)")
dessert = input("Оберіть десерт: ")

regular = input("Ви постійний клієнт? (yes/no): ")

total = 0

if starter == "salad":
    total += 5
elif starter == "soup":
    total += 7

if main == "chicken":
    total += 10
elif main == "fish":
    total += 12

if dessert == "icecream":
    total += 3
elif dessert == "fruits":
    total += 4

discount = 0

if starter != "" and main != "" and dessert != "":
    discount += 10

if total > 20:
    discount += 5

if regular == "yes":
    discount += 5

if starter == "soup" and main == "fish":
    print("Знижка 2$ на десерт")
    total -= 2

if main == "chicken" and dessert == "icecream":
    print("Бонус: безкоштовний чай ☕")

final_price = total - (total * discount / 100)

print("Сума без знижок:", total)
print("Загальна знижка:", discount, "%")
print("До сплати:", final_price)
