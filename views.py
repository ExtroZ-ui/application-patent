import secrets
from dataclasses import asdict
from datetime import date

import psycopg
from flask import abort, current_app, flash, g, redirect, render_template, request, session, url_for
from flask.views import MethodView

from services import COUNTRIES, QUESTIONS


class QuestionnaireView(MethodView):
    def __init__(self, controller):
        self.controller = controller

    def get(self):
        session.setdefault("token", secrets.token_hex(24))
        values = asdict(g.questionnaire) if g.questionnaire else {}
        if values:
            for key in QUESTIONS:
                values[key] = "yes" if values[key] else "no"
        return self.show_form(values, {})

    def post(self):
        if not session.get("token") or request.form.get("token") != session["token"]:
            abort(400, "Обновите страницу и заполните анкету ещё раз.")
        errors = self.controller.send_answers(request.form)
        if errors:
            return self.show_form(request.form, errors)
        flash("Анкета успешно заполнена", "success")
        return redirect(url_for("roadmap"), code=303)

    @staticmethod
    def show_form(values, errors):
        return render_template(
            "questionnaire.html", countries=COUNTRIES, questions=QUESTIONS,
            values=values, errors=errors, today=date.today().isoformat(),
        )


class RoadmapView(MethodView):
    def __init__(self, controller):
        self.controller = controller

    def get(self):
        if g.questionnaire is None:
            return redirect(url_for("questionnaire"))
        try:
            roadmap = self.controller.get_roadmap()
        except psycopg.Error:
            current_app.logger.exception("Ошибка загрузки пунктов карты")
            return render_template("roadmap.html", unavailable=True), 503
        return render_template("roadmap.html", roadmap=roadmap)
