from collections import UserDict
import re


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    '''Проста перевірка імені'''
    def __init__(self, value: str):
        value = (value or "").strip()
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)


class Phone(Field):
    '''Проста валідація: 10 цифр'''
    def __init__(self, value):
        digits = re.sub(r"\D", "", str(value))
        if len(digits) != 10:
            raise ValueError("Phone must contain exactly 10 digits")
        super().__init__(digits)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str):
        '''Додати новий контакт в словник'''
        self.phones.append(Phone(phone))

    def edit_phone(self, phone_old, phone_new):
        '''Редагує існуючий номер телефону'''
        target = self.find_phone(phone_old)
        if not target:
            return False

        new_p = Phone(phone_new)
        # Якщо новий номер уже є — просто видаляємо старий
        if any(p.value == new_p.value for p in self.phones):
            self.phones = [p for p in self.phones if p.value != phone_old]
            return True

        # Інакше замінюємо старий номер новим
        for i, p in enumerate(self.phones):
            if p.value == phone_old:
                self.phones[i] = new_p
                return True
        return False

    def find_phone(self, phone) -> Phone:
        '''Пошук телефону у списку'''
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def remove_phone(self, phone: str) -> bool:
        '''Видаляє перший збіг телефона'''
        target = self.find_phone(phone)
        if target:
            self.phones.remove(target)
            return True
        return False

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    '''Створити адресну книгу'''
    def add_record(self, record:Record) -> None:
        # Реалізовано метод add_record, який додає запис до self.data.
        key = record.name.value
        self.data[key] = record

    def find(self, name: str):
        # Реалізовано метод find, який знаходить запис за ім'ям.
        return self.data.get(name)

    def delete(self, name: str) -> bool:
        # Реалізовано метод delete, який видаляє запис за ім'ям.
        if name in self.data:
            del self.data[name]
            return True
        return False


if __name__ == "__main__":

# Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")