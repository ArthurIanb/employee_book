from sqlalchemy import Column, String, Date, func, Enum, Computed, Index
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from datetime import date
import enum

# Для пола
class GenderEnum(enum.Enum):
    male = "Male"
    female = "Female"


class Base(DeclarativeBase):
    ...


class EmployeeBase(Base):
    __tablename__ = 'employees'

    # id - это full_name + ' ' + birthday, при этом создание двух людей с одинковыми ФИО, но разным днем рождения запрещено
    id = Column(String(90), Computed("full_name || ' ' || CAST(birthday as TEXT)", persisted=True))
    full_name: Mapped[str] = mapped_column(String(70), primary_key=True)
    birthday = Column(Date())
    # Можно было использовать Boolean
    gender: Mapped[GenderEnum] = mapped_column(Enum(GenderEnum), default=GenderEnum.male, nullable=False)
    
    # Функция для вычисления полных лет
    def calculate_age(self):
        if self.birthday:
            age = date.today().year - self.birthday.year
            if (date.today().month, date.today().day) < (self.birthday.month, self.birthday.day):
                age -= 1
            return age
        return 0

    def __str__(self):
        return f"({self.id}: {self.full_name}, age {self.calculate_age()}, born in {self.birthday}, {self.gender})"

    def __repr__(self):
        return f"({self.id}: {self.full_name}, age {self.calculate_age()}, born in {self.birthday}, {self.gender})"


# Индекс по полу и первому символу ФИО
idx__gender__full_name = Index("idx__gender__full_name", EmployeeBase.gender, func.substr(EmployeeBase.full_name, 1, 1))