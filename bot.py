# Словарь с вопросами и ответами
dict = {
    "Как тебя зовут?": "Я простой бот",
    "Какая сегодня погода?": "К сожалению, я не могу проверить погоду.",
    "Сколько времени?": "У меня нет доступа к текущему времени.",
    "Как дела?": "У меня всё отлично, спасибо!",
    "Что ты умеешь?": "Я отвечаю на простые вопросы.",
    "Сложи числа": "Введите числа для сложения через пробел (например: 5 3 10)",
    "Умножь числа": "Введите числа для умножения через пробел (например: 2 4 5)"
}
print("Привет! Я простой бот. Задай мне вопрос или напиши 'выход' для завершения:")
while True:
    question = input("\nТвой вопрос: ").strip()
    if question.lower() in ['выход', 'exit', 'quit']:
        print("До свидания!")
        break
    if question in dict:
        # Обработка математических операций
        if question == "Сложи числа":
            numbers_input = input("Введите числа для сложения через пробел: ")
            try:
                numbers = [float(num) for num in numbers_input.split()]
                result = sum(numbers)
                print(f"Ответ: Сумма чисел {numbers} = {result}")
            except ValueError:
                print("Ошибка! Введите числа корректно (например: 5 3.5 10)")
        elif question == "Умножь числа":
            numbers_input = input("Введите числа для умножения через пробел: ")
            try:
                numbers = [float(num) for num in numbers_input.split()]
                result = 1
                for num in numbers:
                    result *= num
                print(f"Ответ: Произведение чисел {numbers} = {result}")
            except ValueError:
                print("Ошибка! Введите числа корректно (например: 2 4 5)")
        else:
            print(f"Ответ: {dict[question]}")
    else:
        print("Извини, я не знаю ответа на этот вопрос.")