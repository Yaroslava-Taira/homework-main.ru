#1 список
my_list = [1,2,3]
print(my_list)
my_list[0] = 100
print(my_list)
#список изменяемый,поэтому первый элемент изменился

#2 кортеж
my_tuple = (1,2,3)
print(my_tuple)
my_tuple[0] = 100
print(my_tuple)
# неизменяемый, поэтому выходит ошибка TypeError: 'tuple' object does not support item assignment

#3 строка
my_string = "cat"
print(my_string)
my_string[0] = "b"
print(my_string)
# неизменяемый, поэтому выходит ошибка TypeError: 'string' object does not support item assignment