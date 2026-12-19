class QuestionnaireController:
    def __init__(self, service):
        self.service = service

    def send_answers(self, answers):
        return self.service.submit(answers)


class RoadmapController:
    def __init__(self, service):
        self.service = service

    def get_roadmap(self):
        return self.service.build()
