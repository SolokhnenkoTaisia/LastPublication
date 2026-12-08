
from dataclasses import dataclass, field
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from game.dialogues import DialogueResult


@dataclass(frozen=True)
class Clue:
    """Описание улики, которую можно обнаружить во время расследования."""

    clue_id: str
    title: str
    description: str
    chapter: int
    points: int = 0
    grants_flag: str | None = None


CLUES: dict[str, Clue] = {
    "jonathan_bank_documents": Clue(
        clue_id="jonathan_bank_documents",
        title="Банковские документы",
        description=(
            "Документы указывают на финансовые проблемы "
            "молодёжного центра «Норт-Хаус»."
        ),
        chapter=1,
        points=2,
    ),
    "jonathan_phone_records": Clue(
        clue_id="jonathan_phone_records",
        title="Телефонные записи Джонатана",
        description=(
            "Перед смертью Джонатан неоднократно связывался "
            "с неизвестным абонентом."
        ),
        chapter=1,
        points=2,
    ),
    "victoria_notes": Clue(
        clue_id="victoria_notes",
        title="Личные записи Виктории",
        description=(
            "В записях Виктории упоминаются люди и события, "
            "связанные с «Норт-Хаусом»."
        ),
        chapter=2,
        points=3,
        grants_flag="victoria_notes",
    ),
    "madison_old_object": Clue(
        clue_id="madison_old_object",
        title="Старая вещь",
        description=(
            "Джонатан обращался к Мэдисон с просьбой найти "
            "старую вещь, связанную с «Норт-Хаусом»."
        ),
        chapter=3,
        points=1,
    ),
    "daniel_richard_conflict": Clue(
        clue_id="daniel_richard_conflict",
        title="Конфликт Дэниела и Ричарда",
        description=(
            "Выясняется, что между Дэниелом и Ричардом "
            "существовал личный конфликт."
        ),
        chapter=3,
        points=1,
    ),
    "elizabeth_old_documents": Clue(
        clue_id="elizabeth_old_documents",
        title="Старые медицинские документы",
        description=(
            "Документы связывают Элизабет с событиями "
            "в «Норт-Хаусе»."
        ),
        chapter=3,
        points=1,
    ),
    "sarah_photographs": Clue(
        clue_id="sarah_photographs",
        title="Фотографии Сары",
        description=(
            "Фотографии Сары могут подтвердить нарушения, "
            "происходившие в молодёжном центре."
        ),
        chapter=4,
        points=3,
    ),
    "north_house_archive": Clue(
        clue_id="north_house_archive",
        title="Архив «Норт-Хауса»",
        description=(
            "Архивные материалы раскрывают обстоятельства "
            "трагедии 1999 года."
        ),
        chapter=4,
        points=3,
        grants_flag="north_house_link",
    ),
    "anna_case_record": Clue(
        clue_id="anna_case_record",
        title="Материалы дела Анны",
        description=(
            "Старые материалы помогают установить личность "
            "Анны Райт и её связь с трагедией."
        ),
        chapter=4,
        points=3,
        grants_flag="anna_identity",
    ),
    "matthew_articles": Clue(
        clue_id="matthew_articles",
        title="Старые статьи Мэттью",
        description=(
            "Публикации журналиста содержат сведения "
            "о событиях вокруг «Норт-Хауса»."
        ),
        chapter=4,
        points=2,
        grants_flag="matthew_family_checked",
    ),
    "matthew_contradiction_evidence": Clue(
        clue_id="matthew_contradiction_evidence",
        title="Противоречие в показаниях",
        description=(
            "Обнаруженная информация противоречит словам "
            "Мэттью и требует дополнительной проверки."
        ),
        chapter=5,
        points=3,
        grants_flag="matthew_contradiction",
    ),
}


@dataclass
class InvestigationState:
    """Хранит текущий прогресс расследования."""

    found_clues: set[str] = field(default_factory=set)
    information: set[str] = field(default_factory=set)
    flags: set[str] = field(default_factory=set)
    completed_dialogues: set[str] = field(default_factory=set)
    points: int = 0

    def add_clue(self, clue_id: str) -> bool:
        """Добавляет улику. Повторное добавление не приносит очков."""

        clue = CLUES[clue_id]

        if clue_id in self.found_clues:
            return False

        self.found_clues.add(clue_id)
        self.points += clue.points

        if clue.grants_flag is not None:
            self.add_flag(clue.grants_flag)

        return True

    def add_information(self, information: str) -> bool:
        """Сохраняет новую информацию, если её ещё нет."""

        if information in self.information:
            return False

        self.information.add(information)
        return True

    def add_flag(self, flag: str) -> bool:
        """Добавляет сюжетный флаг."""

        if flag in self.flags:
            return False

        self.flags.add(flag)
        return True

    def has_flag(self, flag: str) -> bool:
        """Проверяет наличие сюжетного флага."""

        return flag in self.flags

    def apply_dialogue_result(
        self,
        dialogue_id: str,
        result: "DialogueResult",
    ) -> bool:
        """Применяет результат диалога только один раз."""

        if dialogue_id in self.completed_dialogues:
            return False

        self.completed_dialogues.add(dialogue_id)
        self.points += result.points

        if result.information is not None:
            self.add_information(result.information)

        if result.granted_flag is not None:
            self.add_flag(result.granted_flag)

        return True

    def get_found_clues(self, chapter: int | None = None) -> list[Clue]:
        """Возвращает найденные улики, при необходимости — по главе."""

        found = [
            clue
            for clue_id, clue in CLUES.items()
            if clue_id in self.found_clues
        ]

        if chapter is not None:
            found = [
                clue for clue in found
                if clue.chapter == chapter
            ]

        return found

    def get_clue(self, clue_id: str) -> Clue | None:
        """Возвращает улику, если она уже найдена."""

        if clue_id not in self.found_clues:
            return None

        return CLUES[clue_id]
