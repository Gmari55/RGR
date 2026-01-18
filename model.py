import psycopg2
from config import db_config
import psycopg2.errors
import time

class Model:
    def __init__(self):
        self.conn = psycopg2.connect(**db_config)
        self.cursor = self.conn.cursor()

    def __del__(self):
        if hasattr(self, 'cursor') and self.cursor:
            self.cursor.close()
        if hasattr(self, 'conn') and self.conn:
            self.conn.close()

    def get_all_sports(self):
        self.cursor.execute("SELECT * FROM sports ORDER BY id")
        return self.cursor.fetchall()

    def get_all_athletes(self):
        self.cursor.execute("SELECT * FROM athletes ORDER BY id")
        return self.cursor.fetchall()

    def get_all_competitions(self):
        self.cursor.execute("SELECT * FROM competitions ORDER BY id")
        return self.cursor.fetchall()

    def get_all_participations(self):
        self.cursor.execute("SELECT * FROM participations ORDER BY competition_id, athlete_id")
        return self.cursor.fetchall()

    # --- ATHLETES ---
    def add_athlete(self, full_name, country, birth_date):
        try:
            self.cursor.execute(
                "INSERT INTO athletes (full_name, country, birth_date) VALUES (%s, %s, %s)",
                (full_name, country, birth_date)
            )
            self.conn.commit()
            return "Успіх: Спортсмена додано."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка бази даних: {e}"

    def update_athlete(self, athlete_id, full_name, country, birth_date):
        try:
            self.cursor.execute(
                "UPDATE athletes SET full_name = %s, country = %s, birth_date = %s WHERE id = %s",
                (full_name, country, birth_date, athlete_id)
            )
            self.conn.commit()
            return "Успіх: Дані спортсмена оновлено."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка оновлення: {e}"

    def delete_athlete(self, athlete_id):
        try:
            self.cursor.execute("DELETE FROM athletes WHERE id = %s", (athlete_id,))
            self.conn.commit()
            return f"Успіх: Спортсмена з ID {athlete_id} видалено."
        except psycopg2.errors.ForeignKeyViolation:
            self.conn.rollback()
            return "Помилка: Неможливо видалити спортсмена, оскільки він бере участь у змаганнях (є пов'язані записи)."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка видалення: {e}"

    # --- SPORTS ---
    def add_sport(self, name, rules_type):
        try:
            self.cursor.execute("INSERT INTO sports (name, rules_type) VALUES (%s, %s)", (name, rules_type))
            self.conn.commit()
            return "Успіх: Вид спорту додано."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def update_sport(self, sport_id, name, rules_type):
        try:
            self.cursor.execute("UPDATE sports SET name=%s, rules_type=%s WHERE id=%s", (name, rules_type, sport_id))
            self.conn.commit()
            return "Успіх: Вид спорту оновлено."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def delete_sport(self, sport_id):
        try:
            self.cursor.execute("DELETE FROM sports WHERE id=%s", (sport_id,))
            self.conn.commit()
            return "Успіх: Вид спорту видалено."
        except psycopg2.errors.ForeignKeyViolation:
            self.conn.rollback()
            return "Помилка: Не можна видалити цей спорт, бо по ньому існують змагання."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    # --- COMPETITIONS ---
    def add_competition(self, sport_id, title, event_date):
        try:
            self.cursor.execute("INSERT INTO competitions (sport_id, title, event_date) VALUES (%s, %s, %s)", 
                                (sport_id, title, event_date))
            self.conn.commit()
            return "Успіх: Змагання додано."
        except psycopg2.errors.ForeignKeyViolation:
            self.conn.rollback()
            return "Помилка: Такого sport_id не існує."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def update_competition(self, comp_id, sport_id, title, event_date):
        try:
            self.cursor.execute("UPDATE competitions SET sport_id=%s, title=%s, event_date=%s WHERE id=%s", 
                                (sport_id, title, event_date, comp_id))
            self.conn.commit()
            return "Успіх: Змагання оновлено."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def delete_competition(self, comp_id):
        try:
            self.cursor.execute("DELETE FROM competitions WHERE id=%s", (comp_id,))
            self.conn.commit()
            return "Успіх: Змагання видалено."
        except psycopg2.errors.ForeignKeyViolation:
            self.conn.rollback()
            return "Помилка: Не можна видалити змагання, бо у ньому зареєстровані спортсмени (participations)."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    # --- PARTICIPATIONS (N:M) ---
    def add_participation(self, comp_id, ath_id, rank):
        try:
            self.cursor.execute("INSERT INTO participations (competition_id, athlete_id, rank) VALUES (%s, %s, %s)", 
                                (comp_id, ath_id, rank))
            self.conn.commit()
            return "Успіх: Участь зареєстровано."
        except psycopg2.errors.UniqueViolation:
            self.conn.rollback()
            return "Помилка: Цей спортсмен вже бере участь у цьому змаганні."
        except psycopg2.errors.ForeignKeyViolation:
            self.conn.rollback()
            return "Помилка: Невірний ID змагання або спортсмена."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def update_participation(self, comp_id, ath_id, new_rank):
        try:
            self.cursor.execute("UPDATE participations SET rank=%s WHERE competition_id=%s AND athlete_id=%s", 
                                (new_rank, comp_id, ath_id))
            self.conn.commit()
            return "Успіх: Результат оновлено."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def delete_participation(self, comp_id, ath_id):
        try:
            self.cursor.execute("DELETE FROM participations WHERE competition_id=%s AND athlete_id=%s", 
                                (comp_id, ath_id))
            self.conn.commit()
            return "Успіх: Запис про участь видалено."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    # --- ГЕНЕРАЦІЯ ДАНИХ (GENERATION) ---
    def generate_sports(self, count):
        try:
            query = """
            INSERT INTO sports (name, rules_type)
            SELECT 
                (ARRAY[
                    'Football', 'Basketball', 'Tennis', 'Swimming', 'Volleyball', 
                    'Boxing', 'Judo', 'Athletics', 'Gymnastics', 'Cycling',
                    'Hockey', 'Wrestling', 'Fencing', 'Rowing', 'Triathlon',
                    'Rugby', 'Golf', 'Karate', 'Taekwondo', 'Weightlifting'
                ])[floor(random() * 20 + 1)] || 
                CASE WHEN i > 20 THEN ' ' || i ELSE '' END, 
                
                (ARRAY['Olympic Rules', 'Unified Rules', 'Street Rules', 'Pro League Rules'])[floor(random() * 4 + 1)]
            FROM generate_series(1, %s) AS i
            ON CONFLICT DO NOTHING;
            """
            self.cursor.execute(query, (count,))
            self.conn.commit()
            return f"Успіх: Спроба додати {count} видів спорту (дублікати пропущені)."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка генерації: {e}"

    def generate_athletes(self, count):
        try:
            query = """
            INSERT INTO athletes (full_name, country, birth_date)
            SELECT 
                -- Випадкове Ім'я
                (ARRAY[
                    'Oleksandr', 'Ivan', 'Mykola', 'Dmytro', 'Serhiy', 'Andriy', 
                    'John', 'Michael', 'David', 'Robert', 'James', 'William',
                    'Anna', 'Maria', 'Olena', 'Iryna', 'Sarah', 'Jessica'
                ])[floor(random() * 18 + 1)] || ' ' || 
                
                -- Випадкове Прізвище
                (ARRAY[
                    'Shevchenko', 'Bondarenko', 'Kovalenko', 'Boyko', 'Tkachenko', 
                    'Melnyk', 'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 
                    'Miller', 'Davis', 'Garcia', 'Rodriguez', 'Wilson'
                ])[floor(random() * 16 + 1)],
                
                -- Випадкова Країна
                (ARRAY[
                    'Ukraine', 'USA', 'Great Britain', 'Germany', 'France', 
                    'Poland', 'Italy', 'Spain', 'Canada', 'Japan', 'China'
                ])[floor(random() * 11 + 1)],
                
                -- Випадкова дата (від 18 до 40 років тому)
                current_date - (floor(random() * 8000 + 6500) || ' days')::interval
            FROM generate_series(1, %s);
            """
            self.cursor.execute(query, (count,))
            self.conn.commit()
            return f"Успіх: Згенеровано {count} реалістичних спортсменів."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка генерації: {e}"

    def generate_competitions(self, count):
        try:
            query = """
            INSERT INTO competitions (sport_id, title, event_date)
            SELECT 
                (SELECT id FROM sports ORDER BY random() + (i * 0) LIMIT 1),
                
                (ARRAY[
                    'Kyiv', 'Lviv', 'Kharkiv', 'Odesa', 'Dnipro', 
                    'London', 'Paris', 'New York', 'Tokyo', 'Berlin'
                ])[floor(random() * 10 + 1)] || ' ' || 
                (ARRAY[
                    'Open', 'Championship', 'Cup', 'Grand Prix', 'Tournament'
                ])[floor(random() * 5 + 1)] || ' ' || 
                (floor(random() * 5 + 2022)::int),
                
                '2025-01-01'::date + (floor(random() * 365) || ' days')::interval
            FROM generate_series(1, %s) AS i;
            """
            self.cursor.execute(query, (count,))
            self.conn.commit()
            return f"Успіх: Згенеровано {count} змагань (тепер sport_id точно різні)."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def generate_participations(self, count):
        try:
            query = """
            INSERT INTO participations (competition_id, athlete_id, rank)
            SELECT 
                (SELECT id FROM competitions ORDER BY random() + (i * 0) LIMIT 1),
                (SELECT id FROM athletes ORDER BY random() + (i * 0) LIMIT 1),
                floor(random() * 30 + 1)::int
            FROM generate_series(1, %s) AS i
            ON CONFLICT DO NOTHING;
            """
            self.cursor.execute(query, (count,))
            self.conn.commit()
            inserted = self.cursor.rowcount
            return f"Успіх: Запитано {count}, реально додано {inserted} записів (дублікати пропущені)."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка: {e}"

    def clear_database(self):
        try:
            query = "TRUNCATE TABLE participations, competitions, athletes, sports RESTART IDENTITY CASCADE;"
            self.cursor.execute(query)
            self.conn.commit()
            return "Успіх: Базу даних повністю очищено! Лічильники ID скинуто."
        except Exception as e:
            self.conn.rollback()
            return f"Помилка очищення: {e}"

    # --- СКЛАДНИЙ ПОШУК ТА АНАЛІТИКА ---

    # Запит 1: Активність спортсменів (Фільтр: Країна + Частина назви спорту)
    # Групування: Ім'я, Країна, Назва спорту, Правила (4 атрибути)
    def search_1_athlete_activity(self, country_part, sport_part):
        start_time = time.time()
        query = """
            SELECT 
                a.full_name, 
                a.country, 
                s.name AS sport, 
                s.rules_type,
                COUNT(p.competition_id) AS total_competitions,
                MIN(p.rank) AS best_rank
            FROM athletes a
            JOIN participations p ON a.id = p.athlete_id
            JOIN competitions c ON p.competition_id = c.id
            JOIN sports s ON c.sport_id = s.id
            WHERE a.country ILIKE %s AND s.name ILIKE %s
            GROUP BY a.full_name, a.country, s.name, s.rules_type
            ORDER BY total_competitions DESC
            LIMIT 50;
        """
        self.cursor.execute(query, (f'%{country_part}%', f'%{sport_part}%'))
        results = self.cursor.fetchall()
        duration = (time.time() - start_time) * 1000 # у мілісекундах
        return results, duration

    # Запит 2: Завантаженість змагань у період часу (Фільтр: Діапазон дат)
    # Групування: Назва змагання, Дата, Спорт, Правила (4 атрибути)
    def search_2_competitions_load(self, start_date, end_date):
        start_time = time.time()
        query = """
            SELECT 
                c.title,
                c.event_date,
                s.name AS sport,
                s.rules_type,
                COUNT(p.athlete_id) AS participant_count
            FROM competitions c
            JOIN sports s ON c.sport_id = s.id
            LEFT JOIN participations p ON c.id = p.competition_id
            WHERE c.event_date BETWEEN %s AND %s
            GROUP BY c.title, c.event_date, s.name, s.rules_type
            ORDER BY participant_count DESC;
        """
        self.cursor.execute(query, (start_date, end_date))
        results = self.cursor.fetchall()
        duration = (time.time() - start_time) * 1000
        return results, duration

    # Запит 3: Статистика переможців (Фільтр: Місце не гірше ніж X + Країна)
    # Групування: Країна, Спорт, ПІБ, Рік народження (4 атрибути)
    def search_3_top_athletes(self, max_rank, country_part):
        start_time = time.time()
        query = """
            SELECT 
                a.country,
                s.name,
                a.full_name,
                a.birth_date,
                COUNT(p.competition_id) AS wins_in_category
            FROM participations p
            JOIN athletes a ON p.athlete_id = a.id
            JOIN competitions c ON p.competition_id = c.id
            JOIN sports s ON c.sport_id = s.id
            WHERE p.rank <= %s AND a.country ILIKE %s
            GROUP BY a.country, s.name, a.full_name, a.birth_date
            HAVING COUNT(p.competition_id) >= 1
            ORDER BY wins_in_category DESC
            LIMIT 50;
        """
        self.cursor.execute(query, (max_rank, f'%{country_part}%'))
        results = self.cursor.fetchall()
        duration = (time.time() - start_time) * 1000
        return results, duration
