import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from flask import Flask, g, request

from controllers import QuestionnaireController, RoadmapController
from repositories import ItemRepository, QuestionnaireRepository
from services import QuestionnaireService, RoadmapService
from views import QuestionnaireView, RoadmapView

load_dotenv()
app = Flask(__name__)
app.config.update(SECRET_KEY=os.environ["SECRET_KEY"], SESSION_COOKIE_SAMESITE="Lax")

questionnaires = QuestionnaireRepository()
form_service = QuestionnaireService(questionnaires)
map_service = RoadmapService(questionnaires, ItemRepository())
form_controller = QuestionnaireController(form_service)
map_controller = RoadmapController(map_service)

app.add_url_rule("/", view_func=QuestionnaireView.as_view("questionnaire", form_controller))
app.add_url_rule("/roadmap", view_func=RoadmapView.as_view("roadmap", map_controller))


@app.before_request
def load_form_for_display():
    if request.endpoint in ("questionnaire", "roadmap"):
        g.questionnaire = questionnaires.find_current()


@app.after_request
def prevent_cache(response):
    if response.mimetype == "text/html":
        response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    with psycopg.connect(connect_timeout=5) as db:
        db.execute(Path(__file__).with_name("schema.sql").read_text(encoding="utf-8"))
    app.run(host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "5052")))
