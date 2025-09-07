# your_name = input("Ваше имя: ")
# your_address = input("Ваш адрес проживания (город, область, индекс): ")
# your_telephone = input("Ваш номер телефона: ")
# your_skill = input("Ваша специальность: ")
# print(f"""Ваши данные:
# Имя: {your_name}
# Адрес проживания: ***{your_address:^10}***
# Номер телефона: ***{your_telephone:^10}***
# Специальность: ***{your_skill:^10}***
# """)

# total_amount = int(input("Введите сумму общего объема продаж: "))
# pth = 0.23
# print(total_amount / 100 * 0.23)

# akro = int(input("Введите общее количество квадратных метров: "))
# sfd = 4046.86
# print(akro / sfd)

# first_product = int(input("Введите цену первого товара: "))
# second_product = int(input("Введите цену второго товара: "))
# third_product = int(input("Введите цену третьего товара: "))
# fourth_product = int(input("Введите цену четвертого товара: "))
# fifth_product = int(input("Введите цену пятого товара: "))
# sumero = first_product + second_product + third_product + fourth_product + fifth_product
# nalog = sumero * 0.07
# sumef = sumero + nalog
# print(f'Вся стоимость товаров: {sumero} ')
# print(f'С учетом налога: {sumef}')

# speed = int(input('Введите скорость: '))
# print(f'Скорость составляет: {speed}')
# while speed == 70:
#        hours = int(input('Введите кол-во часов: '))
#        print(f'Время составляет: {hours}')
#        if hours == 6 or hours == 10 or hours == 15:
#            distance = speed * hours
#           print(f'Distance is {distance:,d}')
#            continue
#        elif hours < 6:
#            print('Посиди дома, плиз.')
#            break
#        elif hours > 15:
#            print(f'''Distance is...
# Так, стоп...
#Ты что, чокнулся?! Притормози, парень, ради бога.
# ''')
#            break
# else:
#    print('Ты дурак', end='? ')
#    print()

# purchase_value = int(input('Введите величину покупки: '))
# federal_nalog = purchase_value * 0.05
# region_nalog = purchase_value * 0.025
# print(f'Региональный и федеральный налоги составляют: {region_nalog}, {federal_nalog}')
# print(f'Общий налог составляет: {federal_nalog + region_nalog}')
# print(f'Общая сумма составляет: {federal_nalog + region_nalog + purchase_value}')
# Перепрыгиваем на фигурки, что более проще, потому что задачи хочется проверить. Вдруг голова опять дырявая?
import turtle
turtle.hideturtle()
turtle.pensize(2)
turtle.fillcolor('black')
# Первый ромб
turtle.penup()
turtle.setheading(180)
turtle.forward(200)
turtle.showturtle()
turtle.pendown()
turtle.begin_fill()
turtle.setheading(45)
turtle.forward(80)
turtle.setheading(315)
turtle.forward(80)
turtle.setheading(225)
turtle.forward(80)
turtle.setheading(135)
turtle.forward(80)
turtle.end_fill()
turtle.hideturtle()
turtle.penup()
turtle.setheading(0)
turtle.forward(111)
turtle.begin_fill()
# Второй ромб
turtle.pendown()
turtle.showturtle()
turtle.setheading(45)
turtle.forward(80)
turtle.setheading(315)
turtle.forward(80)
turtle.setheading(225)
turtle.forward(80)
turtle.setheading(135)
turtle.forward(80)
turtle.hideturtle()
turtle.penup()
turtle.end_fill()
turtle.setheading(0)
turtle.goto(50, -58)
# Треугольник
turtle.showturtle()
turtle.pendown()
turtle.setheading(65)
turtle.forward(180)
turtle.setheading(295)
turtle.forward(180)
turtle.setheading(180)
turtle.forward(151)
turtle.hideturtle()
turtle.pendown()
turtle.showturtle()
turtle.fillcolor('black')
turtle.begin_fill()
turtle.setheading(32.5)
turtle.forward(90)
turtle.setheading(328)
turtle.forward(90)
turtle.penup()
turtle.hideturtle()
turtle.setheading(180)
turtle.forward(151)
turtle.end_fill()
# Ось
turtle.goto(-70, -350)
turtle.pendown()
turtle.showturtle()
turtle.setheading(90)
turtle.forward(140)
turtle.write(' Север ')
turtle.penup()
turtle.hideturtle()
turtle.backward(140)
turtle.write(' Юг ')
turtle.forward(70)
turtle.pendown()
turtle.showturtle()
turtle.setheading(0)
turtle.forward(140)
turtle.write(' Восток ')
turtle.backward(280)
turtle.write(' Запад ')
turtle.hideturtle()

turtle.done()

