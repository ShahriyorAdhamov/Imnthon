# доделать меню -> категориии после нажатия кнопки меню 
#  вы должны были достать категории из бд и на их основе сделать кнопки с категориями

def get_all_categories(self):
        sql = '''
            SELECT * FROM categories
        '''
        return self.manager(sql, fetchall=True)

def generate_categories(categories: list):
    buttons = []
    for category in categories:
        btn = KeyboardButton(text=category)
        buttons.append(btn)
    back = KeyboardButton(text='🔙 Назад')
    buttons.append(back)
    result = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
    markup = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=result)
    return markup
