from dataclasses import dataclass, field
from datetime import date


@dataclass
class Questionnaire:
    country: str
    arrival: date
    specialist: bool
    family: bool
    participant: bool
    relative: bool

    
    @property
    def specialist_or_family(self):
        return self.specialist or self.family

    @property
    def participant_or_family(self):
        return self.participant or self.relative


@dataclass
class RoadmapItem:
    position: int
    recommendation: str
    deadline: str
    inclusion_conditions: str
    title: str
    documents: list[str]
    days_left: int | None


@dataclass
class Roadmap:
    questionnaire: Questionnaire | None = field(default=None, init=False)
    items: list[RoadmapItem] = field(default_factory=list)

    def link_questionnaire(self, questionnaire: Questionnaire) -> None:
        self.questionnaire = questionnaire

    def add_item(self, data, deadline, days_left):
        conditions = ["Гражданство — " + ", ".join(data["countries"])]
        if data["exclude_specialists"]:
            conditions.append("Исключены ВКС и члены их семей")
        if data["exclude_participants"]:
            conditions.append("Исключены участники программы переселения и члены их семей")

        self.items.append(RoadmapItem(
            position=data["position"],
            recommendation=data["recommendation"],
            deadline=deadline,
            inclusion_conditions=". ".join(conditions),
            title=data["title"],
            documents=data["documents"],
            days_left=days_left,
        ))
