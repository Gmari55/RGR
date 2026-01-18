from model import Model
from view import View

class Controller:
    def __init__(self):
        self.model = Model()
        self.view = View()

    def run(self):
        while True:
            choice = self.view.show_menu()
            if choice == '0':
                break
            elif choice == '1':
                self.handle_sports()
            elif choice == '2':
                self.handle_athletes()
            elif choice == '3':
                self.handle_competitions()
            elif choice == '4':
                self.handle_participations()
            elif choice == '6':
                self.handle_search()
            elif choice == '9':
                if self.view.get_confirmation():
                    self.view.show_message(self.model.clear_database())
                else:
                    self.view.show_message("Очищення скасовано.")
            else:
                self.view.show_message("Невірний вибір.")

    # --- SPORTS LOGIC ---
    def handle_sports(self):
        while True:
            action = self.view.show_entity_menu("Sports")
            if action == '0': break
            elif action == '1':
                self.view.show_list("Sports", self.model.get_all_sports())
            elif action == '2':
                name, rules = self.view.get_sport_input()
                self.view.show_message(self.model.add_sport(name, rules))
            elif action == '3':
                uid = self.view.get_id("Sport ID для зміни")
                name, rules = self.view.get_sport_input()
                self.view.show_message(self.model.update_sport(uid, name, rules))
            elif action == '4':
                uid = self.view.get_id("Sport ID для видалення")
                self.view.show_message(self.model.delete_sport(uid))
            elif action == '5':
                cnt = self.view.get_generation_count()
                self.view.show_message(self.model.generate_sports(cnt))

    # --- ATHLETES LOGIC ---
    def handle_athletes(self):
        while True:
            action = self.view.show_entity_menu("Athletes")
            if action == '0': break
            elif action == '1':
                self.view.show_list("Athletes", self.model.get_all_athletes())
            elif action == '2':
                name, country, date = self.view.get_athlete_input()
                self.view.show_message(self.model.add_athlete(name, country, date))
            elif action == '3':
                uid = self.view.get_id("Athlete ID для зміни")
                name, country, date = self.view.get_athlete_input()
                self.view.show_message(self.model.update_athlete(uid, name, country, date))
            elif action == '4':
                uid = self.view.get_id("Athlete ID для видалення")
                self.view.show_message(self.model.delete_athlete(uid))
            elif action == '5':
                cnt = self.view.get_generation_count()
                self.view.show_message(self.model.generate_athletes(cnt))

    # --- COMPETITIONS LOGIC ---
    def handle_competitions(self):
        while True:
            action = self.view.show_entity_menu("Competitions")
            if action == '0': break
            elif action == '1':
                self.view.show_list("Competitions", self.model.get_all_competitions())
            elif action == '2':
                sid, title, date = self.view.get_competition_input()
                self.view.show_message(self.model.add_competition(sid, title, date))
            elif action == '3':
                cid = self.view.get_id("Competition ID для зміни")
                sid, title, date = self.view.get_competition_input()
                self.view.show_message(self.model.update_competition(cid, sid, title, date))
            elif action == '4':
                cid = self.view.get_id("Competition ID для видалення")
                self.view.show_message(self.model.delete_competition(cid))
            elif action == '5':
                cnt = self.view.get_generation_count()
                self.view.show_message(self.model.generate_competitions(cnt))

    # --- PARTICIPATIONS LOGIC (Складніший ключ) ---
    def handle_participations(self):
        while True:
            action = self.view.show_entity_menu("Participations")
            if action == '0': break
            elif action == '1':
                self.view.show_list("Participations", self.model.get_all_participations())
            elif action == '2':
                cid, aid, rank = self.view.get_participation_input()
                self.view.show_message(self.model.add_participation(cid, aid, rank))
            elif action == '3':
                print("Для редагування введіть ID пари:")
                cid = self.view.get_id("Competition ID")
                aid = self.view.get_id("Athlete ID")
                rank = input("Нове місце: ")
                self.view.show_message(self.model.update_participation(cid, aid, rank))
            elif action == '4':
                print("Для видалення введіть ID пари:")
                cid = self.view.get_id("Competition ID")
                aid = self.view.get_id("Athlete ID")
                self.view.show_message(self.model.delete_participation(cid, aid))
            elif action == '5':
                cnt = self.view.get_generation_count()
                self.view.show_message(self.model.generate_participations(cnt))

    def handle_search(self):
        while True:
            choice = self.view.show_search_menu()
            if choice == '0': 
                break
            
            elif choice == '1':
                # Запит 1
                c, s = self.view.get_search_1_input()
                data, time_ms = self.model.search_1_athlete_activity(c, s)
                cols = ["ПІБ", "Країна", "Спорт", "Правила", "К-сть змагань", "Краще місце"]
                self.view.show_search_results(cols, data, time_ms)

            elif choice == '2':
                # Запит 2
                d1, d2 = self.view.get_search_2_input()
                try:
                    data, time_ms = self.model.search_2_competitions_load(d1, d2)
                    cols = ["Змагання", "Дата", "Спорт", "Правила", "К-сть учасників"]
                    self.view.show_search_results(cols, data, time_ms)
                except Exception as e:
                    self.view.show_message(f"Помилка дати: {e}")

            elif choice == '3':
                # Запит 3
                rank, country = self.view.get_search_3_input()
                data, time_ms = self.model.search_3_top_athletes(rank, country)
                cols = ["Країна", "Спорт", "Атлет", "Дата нар.", "К-сть входжень у топ"]
                self.view.show_search_results(cols, data, time_ms)


if __name__ == "__main__":
    app = Controller()
    app.run()
