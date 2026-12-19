from datetime import date, timedelta

from models import Questionnaire, Roadmap

COUNTRIES = ("Азербайджан", "Молдова", "Таджикистан", "Узбекистан", "Украина", "Другое")
QUESTIONS = {
    "specialist": "Вы высококвалифицированный специалист (ВКС)?",
    "family": "Вы член семьи ВКС?",
    "participant": "Вы участвуете в госпрограмме переселения соотечественников?",
    "relative": "Вы член семьи участника этой программы?",
}


class QuestionnaireService:
    def __init__(self, questionnaires):
        self.questionnaires = questionnaires

    @staticmethod
    def _check_fields(form): # заполнение анкеты
        errors = {}
        if form.get("country") not in COUNTRIES:
            errors["country"] = "Выберите гражданство"
        try:
            arrival = date.fromisoformat(form.get("arrival", ""))
            if arrival > date.today():
                errors["arrival"] = "Дата въезда не может быть в будущем"
        except ValueError:
            errors["arrival"] = "Укажите дату въезда"

        for key in QUESTIONS:
            if form.get(key) not in ("yes", "no"):
                errors[key] = "Выберите ответ"
        return errors

    def submit(self, form): # создание анкеты
        errors = self._check_fields(form)
        if errors:
            return errors

        answers = {key: form[key] == "yes" for key in QUESTIONS}
        questionnaire = Questionnaire(form["country"], date.fromisoformat(form["arrival"]), **answers)
        self.questionnaires.save_current(questionnaire)
        return {}


class RoadmapService:
    def __init__(self, questionnaires, items):
        self.questionnaires = questionnaires
        self.items = items

    @staticmethod
    def _matches(item, questionnaire):  # проверка условий пунктов
        if questionnaire.country not in item["countries"]:
            return False
        if item["exclude_specialists"] and questionnaire.specialist_or_family:
            return False
        if item["exclude_participants"] and questionnaire.participant_or_family:
            return False
        return True

    @staticmethod
    def _deadline(arrival, item, today): # расчет срока
        days = item["days_from_entry"]
        if days is None:
            return item["deadline_note"], None
        due = arrival + timedelta(days=days)
        return f"До {due:%d.%m.%Y} включительно · {days} дн. со дня въезда", (due - today).days

    def build(self): # формированание дорожной карты
        questionnaire = self.questionnaires.find_current()
        if questionnaire is None:
            return None
        selected = [item for item in self.items.load_items() if self._matches(item, questionnaire)]
        if not selected:
            return None
        roadmap = Roadmap()
        roadmap.link_questionnaire(questionnaire)
        today = date.today()
        for item in selected:
            deadline, days_left = self._deadline(questionnaire.arrival, item, today)
            roadmap.add_item(item, deadline, days_left)
        return roadmap
