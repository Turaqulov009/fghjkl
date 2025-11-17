1
def talaba_info(ism, familya, id,guruhi):
    talaba = {
        'ism': ism,
        'familya': familya,
        'id': id,
        'guruhi': guruhi
    }
    return talaba
print(talaba_info('Ali', 'Valiyev', 12345, 'A1'))

2
def tartiblangan_talaba_info(ism, familya, id, guruhi, qoshimcha_malumotlar):
    talaba = {
        'ism': ism,
        'familya': familya,
        'id': id,
        'guruhi': guruhi
    }
    for kalit, qiymat in qoshimcha_malumotlar.items():
        talaba[kalit] = qiymat
    return talaba
print(tartiblangan_talaba_info('Ali', 'Valiyev', 12345, 'A1', yosh=20, manzil='Toshkent'))
3
students = [
    {'id': 12345, 'ism': 'Ali', 'familya': 'Valiyev', 'guruhi': 'A1'},
    {'id': 23456, 'ism': 'Mariya', 'familya': 'Islomova', 'guruhi': 'B2'},
    {'id': 34567, 'ism': 'Hasan', 'familya': 'Qodirov', 'guruhi': 'C3'}
]
savol = input("1 - Barcha talabalarni ko'rsatish\n2 - ID bo'yicha talaba ma'lumotini ko'rsatish\nTanlovingizni kiriting (1 yoki 2): ")
def student_info(student):
    return f"{student['ism']} {student['familya']} ({student['guruhi']})"
if savol == '1'
    for student in students:
        print(student_info(student))    
elif savol == '2':
    id_savol = int(input("Talabaning ID raqamini kiriting: "))
    for student in students:
        if student['id'] == id_savol:
            print(student_info(student))
            break
    else:
        print("Bunday ID raqamli talaba topilmadi.")
def savol(son: int):
    if savol == '4':
     student_id = int(input("O'chiriladigan talabaning ID sini kiriting: "))
    for i, s in enumerate(students):
        if s.get('id') == student_id:
            removed = students.pop(i)
            print(f"{removed.get('ism','')} {removed.get('familya','')} (ID: {student_id}) o'chirildi.")
            break
    else:
        print("Bunday ID li talaba topilmadi.")
    possible_dict_names = ('student_dict', 'students_dict', 'talabalar', 'talabalar_dict')
    for name in possible_dict_names:
        d = globals().get(name)
        if isinstance(d, dict):
            removed_key = False
            for key in (student_id, str(student_id)):
                if key in d:
                    d.pop(key)
                    removed_key = True
            if removed_key:
                print(f"{name} dan ID {student_id} ga teng kalit o'chirildi.")






