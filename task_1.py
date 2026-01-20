import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        #список name_items с перечнем товаров в чеке
        self.__name_items = []
        #переменную number_items с количеством товаров в чеке;
        self.__number_items = 0
        #словарь item_price, где перечислены товары магазина и их стоимость;
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        #словарь tax_rate, где записана налоговая ставка на товары.
        # Она составляет 10% или 20% от стоимости.
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    #геттеры
    @property
    def get_name_items(self):
        return self.__name_items
    @property
    def get_number_items(self):
        return self.__number_items

    #метод добавляет товары в чек.
    def add_item_to_cheque(self,name):
        # name - название товара
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError ('Позиция отсутствует в товарном справочнике')
        else:
            self.__item_price[name] += self.__item_price[name]
            #добавляем товар в name_items
            self.__name_items.append(name)
            # увеличиваем значение number_items на 1.
            self.__number_items += 1

    #метод убирает товары из чека
    def delete_item_from_check(self,name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            #удаляем товар из name_items
            self.__name_items.remove(name)
            # уменьшает number_items на 1
            self.__number_items -= 1

    #метод считает общую сумму покупок
    def check_amount(self):
        #список total в него будут добавлены цены товаров из списка name_items.
        total = []
        for name_item in self.__name_items:
            total.append(self.__item_price[name_item])
        total_sum = sum(total)
        #Если в чеке больше 10 товаров, сумма чека возвращается со скидкой 10%;
        if self.__number_items > 10:
            total_sum *= 0.9
        #В остальных случаях возвращается полная сумма.
        return total_sum

    #метод рассчитывает НДС товаров, у которых налоговая ставка 20%
    def twenty_percent_tax_calculation(self):
        #список для товаров из списка name_items с ставков 20%.
        twenty_percent_tax = []
        #список цен товаров, в которые включили в twenty_percent_tax.
        total = []
        #Скидка при количестве товаров больше 10
        discount = 0.9 if self.__number_items > 10 else 1.0

        for name_item in self.__name_items:
            if self.__tax_rate.get(name_item, 0) == 20:
                twenty_percent_tax.append(self.__tax_rate[name_item])
                total.append(self.__item_price[name_item] * discount)
        #стоимость товара * 0,2.
        nds_sum = sum(total) * 0.2
        return nds_sum

    #метод вычисляет НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        # Скидка при количестве товаров больше 10
        discount = 0.9 if self.__number_items > 10 else 1.0
        for name_item in self.__name_items:
            if self.__tax_rate.get(name_item, 0) == 10:
                ten_percent_tax.append(self.__tax_rate[name_item])
                total.append(self.__item_price[name_item] * discount)
            # стоимость товара * 0,2.
        nds_sum = sum(total) * 0.1
        return nds_sum

    #метод возвращает общую сумму НДС по чеку.
    def total_tax(self):
        total_nds = (self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation())
        return total_nds

    #статический метод get_telephone_number.- возвращает номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        # На вход метод принимает аргумент telephone_number. Это десять цифр после +7.
        #Если передано не целое число
        if not isinstance(telephone_number, int):
            raise ValueError ('Необходимо ввести цифры')
        #eсли в аргументе больше 10 символов
        elif telephone_number > 9999999999:
            raise ValueError ('Необходимо ввести 10 цифр после "+7"')
        return f"+7{telephone_number}"

    #статический методвозвращает дату и время покупки в
    # формате: ['часы: 13', 'минуты: 31', 'день: 10', 'месяц: 7', 'год: 2023']
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]

        for date_name, lambda_func in date:
             date_and_time.append(f"{date_name}: {lambda_func(now)}")
        return date_and_time

if __name__ == '__main__':
    register = OnlineSalesRegisterCollector()
    # Добавляем товары в чек
    register.add_item_to_cheque('молоко')
    register.add_item_to_cheque('чипсы')
    register.add_item_to_cheque('кола')
    print(f"Товары: {register.get_name_items}")
    print(f"Количество товаров: {register.get_number_items}")
    print(f"Стоимость товаров: {register.check_amount()}")
    print(f"Общая стоимость товаров: {register.check_amount()}")
    print(f"НДС для товаров со ставкой 20%: {register.twenty_percent_tax_calculation()}")
    print(f"НДС для товаров со ставкой 10% {register.ten_percent_tax_calculation()}")
    print(f"Общая сумма НДС для товаров: {register.total_tax()}")
    print(f"Номер телефона покупателя {register.get_telephone_number(1234567890)}")
    print(f"Сегодня :  {register.get_date_and_time()}")