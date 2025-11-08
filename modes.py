
from database import EmployeeHelper
from models import GenderEnum, EmployeeBase
from datetime import datetime, date
from random import randint, choice, shuffle

helper = EmployeeHelper()

def create_db():
    file = open('db.db', 'w')
    file.close()

def print_records(records):
    print("id    |FULL NAME                                          | BIRTH DAY  | GENDER | YEARS")
    print("---------------------------------------------------------------------------------------")
    i = 1
    for emp in records:
        gender = "male" if emp.gender == GenderEnum.male else "female"
        print(f"{i}{' ' * (6-len(str(i)))}|"
              f" {emp.full_name}{' ' * (50-len(emp.full_name))}|"
              f" {emp.birthday}{' ' * (10 - len(str(emp.birthday)))} |"
              f" {gender}{" " * (6-len(gender))} |"
              f" {emp.calculate_age()}")
        i += 1

def print_records_start_with_f():
    print_records(helper.get_records_started_with_f())

def print_all_records():
    print_records(helper.get_records_sorted_by_fullname())

def create_record(argv: list[str]):
    if len(argv) != 3:
        print("Wrong argument amount")
        return 1
    try:
        birthday = datetime.strptime(argv[1], "%Y-%m-%d")
    except:
        print("Wrong date format")
        return 1
    gender = GenderEnum.male
    if argv[2].lower() not in ('male', 'female'):
        print("Wrong gender")
        return 1
    if argv[2].lower() == 'female':
        gender = 'female'
    try:
        helper.create_only_record(EmployeeBase(full_name=argv[0], birthday=birthday, gender=gender))
    except:
        print("ALready exists")
        return 1
    return 0

def clean_db():
    helper.clear_db()

def generate_100_males_starts_with_f():
    # Создание 100 записей, где пол-мужской, а фио начинается на "F"
    f_surnames = []
    with open('dataset/f_males.txt') as f:
        for i in f.readlines():
            f_surnames.append(i.strip())
    with open('dataset/names_male_en.txt') as f:
        male_names = [e.strip() for e in f.readlines()]
    with open('dataset/third_name_male.txt') as f:
        male_third_names = [e.strip() for e in f.readlines()]
    
    records = []
    for i in f_surnames:
        fio = f"{i} {choice(male_names)} {choice(male_third_names)}"
        bd = date(randint(1950, 2007), randint(1, 12), randint(1, 28))
        records.append(EmployeeBase(full_name=fio, birthday=bd, gender=GenderEnum.male))
    return records

    
    
    
def generate_million_records():
    families = []
    female_names = []
    male_names = []
    male_third_names = []
    female_third_names = []

    with open('dataset/families_en.txt') as f:
        families = [e.strip() for e in f.readlines()]

    with open('dataset/names_male_en.txt') as f:
        male_names = [e.strip() for e in f.readlines()]

    with open('dataset/names_female_en.txt') as f:
        female_names = [e.strip() for e in f.readlines()]

    with open('dataset/third_name_female.txt') as f:
        female_third_names = [e.strip() for e in f.readlines()]
    with open('dataset/third_name_male.txt') as f:
        male_third_names = [e.strip() for e in f.readlines()]
    
    male_list = []
    female_list = []

    # Генерируем объекты( 1_017_227 объектов)
    for familia in families:
        for m_name in range(len(male_names)):
            for mt_name in range(len(male_third_names)):
                if familia[0] != 'F':
                    bd = date(randint(1950, 2007), randint(1, 12), randint(1, 28))
                    fio = f"{familia} {male_names[m_name]} {male_third_names[mt_name]}"
                    male_list.append(EmployeeBase(full_name=fio, birthday=bd, gender=GenderEnum.male))

                bd = date(randint(1950, 2007), randint(1, 12), randint(1, 28))
                fio = f"{familia} {female_names[m_name]} {female_third_names[mt_name]}"
                female_list.append(EmployeeBase(full_name=fio, birthday=bd, gender=GenderEnum.female))
    print("Generating data...")
    male_f = generate_100_males_starts_with_f()
    full_list = male_f + male_list + female_list
    shuffle(full_list)
    print("DONE")
    print("Uploading...")
    helper.create_many_records(full_list)
    print("Done")
    
