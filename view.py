class View:
    def show_menu(self):
        print("\n--- ГОЛОВНЕ МЕНЮ ---")
        print("1. Види спорту")
        print("2. Спортсмени")
        print("3. Змагання")
        print("4. Участь")
        print("5. Генерація даних") 
        print("6. ПОШУК І АНАЛІТИКА (Query 1-3)")  
        print("9. ОЧИСТИТИ БАЗУ")
        print("0. Вихід")
        return input("Оберіть дію: ")

    def show_list(self, title, data):
        print(f"\n--- {title} ---")
        if not data:
            print("Дані відсутні.")
        else:
            for row in data:
                print(row)
    
    def show_message(self, message):
        print(f"\n>> {message}")

    def get_athlete_input(self):
        print("\n--- Введення даних спортсмена ---")
        name = input("Введіть ПІБ: ")
        country = input("Введіть країну: ")
        birth_date = input("Введіть дату народження (РРРР-ММ-ДД): ")
        return name, country, birth_date

    def get_id(self, entity_name):
        while True:
            value = input(f"Введіть ID {entity_name}: ")
            if value.isdigit():
                return int(value)
            print("Помилка: ID має бути числом. Спробуйте ще раз.")

    def get_athlete_update_input(self):
        print("\n--- Оновлення даних ---")
        athlete_id = self.get_id("спортсмена для редагування")
        name, country, date = self.get_athlete_input()
        return athlete_id, name, country, date

    # Введення для Sports
    def get_sport_input(self):
        print("\n--- Дані виду спорту ---")
        name = input("Назва: ")
        rules = input("Тип правил: ")
        return name, rules

    # Введення для Competitions
    def get_competition_input(self):
        print("\n--- Дані змагання ---")
        sport_id = self.get_id("виду спорту (Sport ID)")
        title = input("Назва змагання: ")
        date = input("Дата (YYYY-MM-DD): ")
        return sport_id, title, date

    # Введення для Participations (тут треба два ID)
    def get_participation_input(self):
        print("\n--- Дані участі ---")
        comp_id = self.get_id("змагання (Competition ID)")
        ath_id = self.get_id("спортсмена (Athlete ID)")
        rank = input("Місце (Rank): ")
        return comp_id, ath_id, rank

    # Меню операцій (Sub-menu)
    def show_entity_menu(self, entity_name):
        print(f"\n--- УПРАВЛІННЯ: {entity_name.upper()} ---")
        print("1. Переглянути всі")
        print("2. Додати")
        print("3. Редагувати")
        print("4. Видалити")
        print("5. ЗГЕНЕРУВАТИ (Auto-Gen)") 
        print("0. Назад")
        return input("Оберіть дію: ")

    def get_generation_count(self):
        while True:
            val = input("Скільки записів згенерувати? (наприклад, 1000): ")
            if val.isdigit() and int(val) > 0:
                return int(val)
            print("Введіть коректне ціле число > 0.")

    def get_confirmation(self):
        print("\n!!! УВАГА: ВИ ЗБИРАЄТЕСЬ ВИДАЛИТИ ВСІ ДАНІ З УСІХ ТАБЛИЦЬ !!!")
        choice = input("Ви впевнені? Напишіть 'yes' для підтвердження: ")
        return choice.lower() == 'yes'

    # --- МЕТОДИ ДЛЯ ПОШУКУ ---
    
    def show_search_menu(self):
        print("\n--- АНАЛІТИКА ТА ПОШУК (GROUP BY) ---")
        print("1. Активність спортсменів (фільтр: країна, спорт)")
        print("2. Завантаженість змагань (фільтр: дати)")
        print("3. Топ атлети (фільтр: макс. місце, країна)")
        print("0. Назад")
        return input("Оберіть запит: ")

    def get_search_1_input(self):
        print("\n--- Аналіз активності ---")
        country = input("Введіть частину назви країни (напр. Ukr): ")
        sport = input("Введіть частину назви спорту (напр. Ball): ")
        return country, sport

    def get_search_2_input(self):
        print("\n--- Аналіз змагань за період ---")
        d1 = input("З дати (YYYY-MM-DD): ")
        d2 = input("По дату (YYYY-MM-DD): ")
        return d1, d2

    def get_search_3_input(self):
        print("\n--- Пошук кращих результатів ---")
        rank = self.get_id("Максимальне місце (напр. 3 - це топ-3): ")
        country = input("Введіть частину назви країни: ")
        return rank, country

    # Універсальний вивід результатів з часом
    def show_search_results(self, columns, data, duration_ms):
        print(f"\n--- РЕЗУЛЬТАТИ ПОШУКУ ({len(data)} рядків) ---")
        print(f"Час виконання запиту: {duration_ms:.4f} ms")
        print("-" * 60)
        print(" | ".join(columns))
        print("-" * 60)
        
        if not data:
            print("Нічого не знайдено.")
        else:
            for row in data:
                print(" | ".join(str(x) for x in row))
        print("-" * 60)

