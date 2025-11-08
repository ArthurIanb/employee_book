from models import EmployeeBase, Base, GenderEnum, Index
from sqlalchemy import create_engine, select, func, or_, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
import os

session = None

# Проверка существования базы данных
if os.path.exists('db.db'):
    engine = create_engine("sqlite:///db.db")
    # Создание таблицы и сессии для работы с таблицей
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()


# Надстройка над EmployeeBase
# для улучшения читаемости
class EmployeeHelper:

    def commit_changes(self):
        session.commit()
    
    # Подготовка записей к сохранению
    def prepare_record(self, emp: EmployeeBase):
        try:
            session.add(emp)
        except IntegrityError:
            session.rollback()
            print("Integrity error")
            raise
        except:
            session.rollback()
            print("Error")
            raise

    def create_only_record(self, empl: EmployeeBase):
        # Создание единственной записи
        self.prepare_record(empl)
        self.commit_changes()
    
    def create_many_records(self, empls: list[EmployeeBase]):
        # Создание множества записей
        for i in empls:
            try:
                self.prepare_record(i)
            except Exception as e:
                print(e)
                break
        self.commit_changes()

    def get_records_started_with_f(self):
        # Запрос с использование индекса
        result = session.query(EmployeeBase
                              ).filter(EmployeeBase.gender == GenderEnum.male, 
                                        func.substr(EmployeeBase.full_name, 1, 1) == 'F'
                              ).order_by(EmployeeBase.full_name).all()
        return result
    
    def get_records_brute_forced(self):
        # Запрос без использования индекса, простым перебором
        result = session.query(EmployeeBase).all()
        return [e for e in result if e.full_name[0] == 'F' and e.gender == GenderEnum.male]

    def get_records_sorted_by_fullname(self):
        return session.query(EmployeeBase).all()
    
    def clear_db(self):
        # очистка базы данных
        session.query(EmployeeBase).delete()
        self.commit_changes()

