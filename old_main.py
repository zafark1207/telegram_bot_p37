from models import Film

# if __name__ == '__main__':
#     data = [
#         {
#             'name': 'Buxoro'
#         },
#         {
#             'name': 'Samarqand'
#         }
#     ]

# Film.bulk_create(data)
# print("Qo'shildi")

while True:
    print("""
    1.Filmlarni ko`rish
    2.Film qo`shish
    3.Film o`zgartirish
    4.Film o`chirish
    5.Exit
    """)

    user_choice = input("--> ")
    if user_choice == '1':
        for film in Film.get_all():
            print(film)

    if user_choice == '2':
        film_name = input("Film nomi: ")
        data = {'title': film_name}
        Film.create(**data)
        print('Qo`shildi')

    if user_choice == '3':
        _id = int(input("Film id : "))
        film_new_name = input("Filmning yangi nomi: ")
        data = {'title': film_new_name}
        Film.update(_id, **data)
        print('O`zgardi!')

    if user_choice == '4':
        for film in Film.get_all():
            print(film)
        film_id = input("O`chirilishi kerak bo`lgan film ID sini kiriting : ")
        Film.delete(film_id)
        print('O`chirildi')

    if user_choice == '5':
        break
