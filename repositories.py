from dataclasses import asdict
from datetime import date

import psycopg
from flask import session
from psycopg.rows import dict_row

from models import Questionnaire


class QuestionnaireRepository:
    def save_current(self, questionnaire: Questionnaire) -> None:
        data = asdict(questionnaire)
        data["arrival"] = questionnaire.arrival.isoformat()
        session["questionnaire"] = data

    def find_current(self) -> Questionnaire | None:
        if "questionnaire" not in session:
            return None
        data = session["questionnaire"].copy()
        data["arrival"] = date.fromisoformat(data["arrival"])
        return Questionnaire(**data)


class ItemRepository:
    def load_items(self):
        with psycopg.connect(row_factory=dict_row, connect_timeout=5) as db:
            return db.execute("SELECT * FROM roadmap_items ORDER BY position").fetchall()
