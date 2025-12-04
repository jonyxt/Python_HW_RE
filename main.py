import csv
import re

'''
Функция приведения телефонов к одному формату
'''
def phone_cleaning(contacts):
    phone_pattern = r"(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(.*доб.[\s(]*(\d{4})[\s)]*)?"
    replacement_pattern = r"+7(\2)\3-\4-\5"
    replacement_pattern_extended = r"+7(\2)\3-\4-\5 доб.\7"
    for contact in contacts:
        for pos, info in enumerate(contact):
            new_phone = re.match(phone_pattern, info)
            if new_phone:
                if new_phone.group(7):
                    contact[pos] = re.sub(phone_pattern,
                                          replacement_pattern_extended, info)
                else:
                    contact[pos] = re.sub(phone_pattern, replacement_pattern,
                                          info)

'''
Функция чтения файла
'''
def file_reading(file_name):
    with open(file_name, encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts = list(rows)
    return contacts

'''
Функция записи файла
'''
def file_recording(file_name, file_info):
    with open(file_name, "w", encoding="utf-8", newline="") as f:
        datawriter = csv.writer(f, delimiter=',')
        # Вместо contacts_list подставьте свой список
        datawriter.writerows(file_info)

'''
Функция приведения ФИО к одному формату
'''
def fio_cleaning(contacts):
    for contact in contacts:
        fio = " ".join(contact[:3]).split()
        while len(fio) < 3:
            fio.append("")
        contact[0], contact[1], contact[2] = fio[:3]

'''
Функция сравнения людей. Если ФИО равны, либо ФИ равны а О пустое, то записи объединяются
'''
def same_person(a, b):
    surname_a, name_a, middle_a = a[0], a[1], a[2]
    surname_b, name_b, middle_b = b[0], b[1], b[2]
    if surname_a != surname_b or name_a != name_b:
        return False
    if middle_a == middle_b or middle_a == "" or middle_b == "":
        return True
    return False

'''
Функция зачистки дублированных записей с сохранением данных
'''
def dub_cleaning(contacts):
    groups = []
    result = []
    for row in contacts:
        placed = False
        for group in groups:
            if same_person(group[0], row):
                group.append(row)
                placed = True
                break
        if not placed:
            groups.append([row])
    for group in groups:
        merged = group[0][:]

        for row in group[1:]:
            for i in range(len(merged)):
                if merged[i] == "" and row[i] != "":
                    merged[i] = row[i]
        result.append(merged)
    return result

if __name__ == "__main__":
    contacts_list = file_reading("phonebook_raw.csv")
    phone_cleaning(contacts_list)
    fio_cleaning(contacts_list)
    final_list = dub_cleaning(contacts_list)
    file_recording("phonebook.csv", final_list)




