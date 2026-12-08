from collections.abc import Callable

from game.dialogues import run_dialogue
from game.investigation import InvestigationState

InputFunc = Callable[[str], str]
OutputFunc = Callable[[str], None]


def _write(text: str, output_func: OutputFunc) -> None:
    """Выводит текст игры."""
    output_func(text)


def _run_dialogue(
    dialogue_id: str,
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Запускает диалог и сохраняет его результат."""
    result = run_dialogue(
        dialogue_id,
        input_func=input_func,
        output_func=output_func,
        available_information=state.flags,
    )
    state.apply_dialogue_result(dialogue_id, result)


def _find_clue(
    clue_id: str,
    state: InvestigationState,
    output_func: OutputFunc,
) -> None:
    """Добавляет улику и показывает её описание."""
    if state.add_clue(clue_id):
        clue = state.get_clue(clue_id)

        if clue is not None:
            _write(f"\nНАЙДЕНА УЛИКА: {clue.title}", output_func)
            _write(clue.description, output_func)
            _write(f"Получено очков: {clue.points}", output_func)


def _chapter_title(
    number: int,
    title: str,
    output_func: OutputFunc,
) -> None:
    """Отображает заголовок главы."""
    _write("\n" + "=" * 45, output_func)
    _write(f"ГЛАВА {number}. {title.upper()}", output_func)
    _write("=" * 45, output_func)


def _chapter_one(
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Глава 1. Первое дело."""
    _chapter_title(1, "Первое дело", output_func)

    _write(
        "\nБлэквуд. 2006 год.\n"
        "Ноа Моргенштерн недавно работает в полиции "
        "и пока не имеет большого опыта расследований.\n"
        "Однажды утром его вызывают в дом банковского "
        "служащего Джонатана Рида.\n"
        "Мужчина найден мёртвым в собственном доме. "
        "Обстановка не даёт очевидных ответов.",
        output_func,
    )

    _run_dialogue("robert_first_meeting", state, input_func, output_func)
    _run_dialogue("sally_information", state, input_func, output_func)
    _run_dialogue(
        "frederick_first_examination",
        state,
        input_func,
        output_func,
    )
    _run_dialogue("martin_conversation", state, input_func, output_func)
    _run_dialogue("martin_case_details", state, input_func, output_func)

    _write(
        "\nНоа начинает изучать личные документы и телефонные записи " "погибшего.",
        output_func,
    )

    _find_clue("jonathan_bank_documents", state, output_func)
    _find_clue("jonathan_phone_records", state, output_func)


def _chapter_two(
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Глава 2. Повторение."""
    _chapter_title(2, "Повторение", output_func)

    _write(
        "\nПроходит несколько дней. В городе обнаруживают вторую жертву — "
        "Викторию Миллер, преподавателя колледжа.\n"
        "Фредерик замечает сходства с предыдущим делом. "
        "Возможно, перед полицией уже не отдельное преступление.",
        output_func,
    )

    _run_dialogue("robert_second_case", state, input_func, output_func)
    _run_dialogue(
        "victoria_colleague",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "sally_victoria_connection",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nПри изучении личных вещей Виктории обнаруживаются " "записи о молодёжном центре «Норт-Хаус».",
        output_func,
    )

    _find_clue("victoria_notes", state, output_func)

    _run_dialogue(
        "frederick_second_case",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nВо время дальнейшего расследования Ноа знакомится "
        "с журналистом Мэттью Райтом. Тот проявляет необычный "
        "интерес к происходящему.",
        output_func,
    )

    _run_dialogue(
        "matthew_first_meeting",
        state,
        input_func,
        output_func,
    )


def _chapter_three(
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Глава 3. Ложные следы."""
    _chapter_title(3, "Ложные следы", output_func)

    _write(
        "\nРасследование приводит Ноа к нескольким людям, "
        "которые были знакомы с погибшими.\n"
        "У каждого из них есть причины что-то скрывать. "
        "Но означает ли это, что кто-то из них причастен к убийствам?",
        output_func,
    )

    _run_dialogue("robert_third_case", state, input_func, output_func)
    _run_dialogue("sally_suspect_list", state, input_func, output_func)

    _write("\nНоа начинает опрашивать подозреваемых.", output_func)

    _run_dialogue(
        "madison_interrogation",
        state,
        input_func,
        output_func,
    )
    _find_clue("madison_old_object", state, output_func)

    _run_dialogue(
        "daniel_interrogation",
        state,
        input_func,
        output_func,
    )
    _find_clue("daniel_richard_conflict", state, output_func)

    _run_dialogue(
        "elizabeth_interrogation",
        state,
        input_func,
        output_func,
    )
    _find_clue("elizabeth_old_documents", state, output_func)

    _write(
        "\nКроме подозреваемых, Ноа разговаривает со свидетелями.",
        output_func,
    )

    _run_dialogue("oliver_witness", state, input_func, output_func)
    _run_dialogue(
        "emily_witness_first",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nПока Ноа пытается разобраться в полученных сведениях, "
        "полиция получает сообщение о третьем погибшем — "
        "юристе Ричарде Кларке.",
        output_func,
    )

    _run_dialogue(
        "martin_new_victim",
        state,
        input_func,
        output_func,
    )


def _chapter_four(
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Глава 4. Старое дело."""
    _chapter_title(4, "Старое дело", output_func)

    _write(
        "\nЧетвёртая жертва — фотограф Сара Беннетт. "
        "Перед смертью она изучала историю «Норт-Хауса».\n"
        "Ноа понимает, что ответы, возможно, скрываются "
        "в событиях семилетней давности.",
        output_func,
    )

    _run_dialogue("robert_old_case", state, input_func, output_func)
    _run_dialogue(
        "frederick_fourth_case",
        state,
        input_func,
        output_func,
    )

    _run_dialogue(
        "emily_sarah_documents",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "oliver_second_interview",
        state,
        input_func,
        output_func,
    )

    _find_clue("sarah_photographs", state, output_func)

    _write(
        "\nНоа начинает изучать старые архивы молодёжного центра.",
        output_func,
    )

    _find_clue("north_house_archive", state, output_func)
    _find_clue("anna_case_record", state, output_func)
    _find_clue("matthew_articles", state, output_func)

    _run_dialogue(
        "sally_north_house_history",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "martin_matthew_articles",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "robert_north_house_report",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nПостепенно становится ясно: все четыре погибших " "были связаны с историей «Норт-Хауса».",
        output_func,
    )


def _chapter_five(
    state: InvestigationState,
    input_func: InputFunc | None,
    output_func: OutputFunc,
) -> None:
    """Глава 5. Последняя публикация."""
    _chapter_title(5, "Последняя публикация", output_func)

    _write(
        "\nНоа возвращается к материалам расследования. "
        "Имя Мэттью Райта всё чаще появляется в документах.\n"
        "Теперь предстоит выяснить, что именно связывает "
        "журналиста с трагедией 1999 года.",
        output_func,
    )

    _run_dialogue(
        "sally_final_evidence",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "robert_final_briefing",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nНоа собирает имеющиеся материалы и встречается " "с Мэттью для последнего разговора.",
        output_func,
    )

    _run_dialogue(
        "matthew_final_conversation",
        state,
        input_func,
        output_func,
    )
    _run_dialogue(
        "matthew_victims_conversation",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nВо время разговора Ноа замечает несоответствия " "в словах журналиста.",
        output_func,
    )

    _find_clue(
        "matthew_contradiction_evidence",
        state,
        output_func,
    )

    _run_dialogue(
        "matthew_contradiction",
        state,
        input_func,
        output_func,
    )

    _write(
        "\nРасследование завершено. Ноа предстоит оценить " "все собранные доказательства.",
        output_func,
    )


def run_story(
    input_func: InputFunc | None = None,
    output_func: OutputFunc = print,
) -> InvestigationState:
    """Запускает все главы и возвращает состояние расследования."""
    state = InvestigationState()

    _write(
        "\nНачинается расследование дела «Последняя публикация».",
        output_func,
    )

    _chapter_one(state, input_func, output_func)
    _chapter_two(state, input_func, output_func)
    _chapter_three(state, input_func, output_func)
    _chapter_four(state, input_func, output_func)
    _chapter_five(state, input_func, output_func)

    _write("\n" + "=" * 45, output_func)
    _write("РАССЛЕДОВАНИЕ ЗАВЕРШЕНО", output_func)
    _write(f"Найдено улик: {len(state.found_clues)}", output_func)
    _write(f"Набрано очков: {state.points}", output_func)
    _write("=" * 45, output_func)

    return state
