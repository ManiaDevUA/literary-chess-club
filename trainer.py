"""Progressive, locally saved chess training course for the Beho coach."""
from __future__ import annotations

from chess_engine import Board

LESSONS = [
    {
        "id": "loose-queen", "difficulty": 1, "topic": "Виграш фігури", "topic_en": "Winning material",
        "title": "Не залишай ферзя без захисту", "title_en": "Take the undefended queen",
        "intro": "Почнемо з уважного огляду дошки. Перш ніж шукати комбінацію, перевір, які фігури суперника стоять без захисту.", "intro_en": "Start by scanning the board carefully. Before looking for a combination, check which enemy pieces are left undefended.",
        "prompt": "Яким ходом біла тура забирає чорного ферзя?", "prompt_en": "Which move lets the white rook capture the black queen?",
        "hint": "Подивись на відкриту вертикаль d. Між турою та ферзем немає перешкод.", "hint_en": "Look along the open d-file. There are no pieces between the rook and the queen.",
        "feedback": "Тура стоїть на одній вертикалі з ферзем. Після взяття ферзь зникає з дошки, а тура залишається на d5.", "feedback_en": "The rook and queen share an open file. After the capture, the queen is removed and the rook remains on d5.",
        "fen": "7k/8/8/3q4/8/8/8/K2R4 w - - 0 1", "solution": "d1d5",
        "success": "Так. Ти помітив незахищену фігуру й не ускладнював позицію зайвими ходами.", "success_en": "Good. You spotted a loose piece and did not complicate the position with unnecessary moves.",
    },
    {
        "id": "mate-one", "difficulty": 2, "topic": "Мат в один хід", "topic_en": "Mate in one",
        "title": "Знайди матову клітку", "title_en": "Find the mating square",
        "intro": "Тепер оціни не матеріал, а безпеку короля. У нього мало вільних полів, а твій ферзь може завершити партію.", "intro_en": "Now consider king safety rather than material. The king has few free squares, and your queen can end the game.",
        "prompt": "Знайди один хід, після якого чорний король не матиме жодного порятунку.", "prompt_en": "Find the move after which the black king has no escape.",
        "hint": "Поле g7 контролює білий король. Ферзь може зайти туди з шахом.", "hint_en": "The white king controls g7. The queen can move there with check.",
        "feedback": "Ферзь на g7 захищений королем f6. Чорний король не може його взяти, а всі поля відступу перекриті.", "feedback_en": "The queen on g7 is protected by the king on f6. The black king cannot capture it, and every escape square is covered.",
        "fen": "7k/6pp/5K2/8/8/8/8/6Q1 w - - 0 1", "solution": "g1g7",
        "success": "Мат знайдено. Ти перевірив не лише шах, а й усі поля відступу короля.", "success_en": "Checkmate. You checked not only the attack, but every escape square as well.",
    },
    {
        "id": "knight-fork", "difficulty": 3, "topic": "Подвійний удар", "topic_en": "Fork",
        "title": "Один стрибок — дві цілі", "title_en": "One jump, two targets",
        "intro": "Кінь сильний тим, що атакує поля, недоступні іншим фігурам. Подвійний удар змушує суперника обирати, що рятувати.", "intro_en": "The knight attacks squares other pieces cannot reach. A fork forces the opponent to choose which target to save.",
        "prompt": "Постав коня так, щоб він одночасно напав на короля й ферзя.", "prompt_en": "Place the knight so it attacks the king and queen at the same time.",
        "hint": "Шукай поле, з якого кінь дає шах королю e6 і водночас атакує ферзя g6.", "hint_en": "Find a square from which the knight checks the king on e6 and attacks the queen on g6.",
        "feedback": "З f4 кінь атакує e6 та g6. Король мусить відповідати на шах, тому ферзь опиняється під ударом.", "feedback_en": "From f4 the knight attacks e6 and g6. The king must answer the check, leaving the queen under attack.",
        "fen": "8/8/4k1q1/8/8/8/4N3/K7 w - - 0 1", "solution": "e2f4",
        "success": "Подвійний удар спрацював: шах вимагає негайної відповіді, а ферзь залишається під атакою.", "success_en": "The fork works: the check needs an immediate answer while the queen remains under attack.",
    },
    {
        "id": "pin", "difficulty": 4, "topic": "Зв’язка", "topic_en": "Pin",
        "title": "Зв’яжи коня з королем", "title_en": "Pin the knight to the king",
        "intro": "Не кожна сильна позиція починається з взяття. Іноді достатньо поставити фігуру на лінію між чужою фігурою та королем.", "intro_en": "Not every strong idea begins with a capture. Sometimes it is enough to place a piece on the line between an enemy piece and its king.",
        "prompt": "Перемісти слона так, щоб чорний кінь c6 опинився на лінії з королем e8.", "prompt_en": "Move the bishop so the black knight on c6 is pinned to the king on e8.",
        "hint": "Діагональ має пройти через b5, c6 та d7 до короля e8.", "hint_en": "The diagonal should run through b5, c6 and d7 toward the king on e8.",
        "feedback": "Слон b5 створює зв’язку: кінь c6 стоїть між слоном і королем e8. Хід конем може відкрити короля під шах.", "feedback_en": "The bishop on b5 pins the knight on c6 to the king on e8. Moving the knight would expose the king to check.",
        "fen": "4k3/8/2n5/8/8/8/8/4KB2 w - - 0 1", "solution": "f1b5",
        "success": "Добре. Ти створив зв’язку без негайного взяття й обмежив свободу чорного коня.", "success_en": "Good. You created a pin without an immediate capture and restricted the black knight.",
    },
    {
        "id": "back-rank", "difficulty": 5, "topic": "Мат на останній горизонталі", "topic_en": "Back-rank mate",
        "title": "Закритий король", "title_en": "The trapped king",
        "intro": "Пішаки можуть захищати короля, але водночас забирають у нього поля відступу. Це слабкість останньої горизонталі.", "intro_en": "Pawns can protect a king, but they can also take away its escape squares. This is the back-rank weakness.",
        "prompt": "Знайди хід турою, який завершує партію матом.", "prompt_en": "Find the rook move that ends the game with checkmate.",
        "hint": "Восьма горизонталь відкрита. Перевір, чи можуть власні пішаки чорних звільнити королю шлях.", "hint_en": "The eighth rank is open. Check whether Black’s own pawns leave the king an escape route.",
        "feedback": "Тура e8 дає шах уздовж восьмої горизонталі. Пішаки f7, g7 та h7 перекривають королю виходи.", "feedback_en": "The rook on e8 checks along the eighth rank. The pawns on f7, g7 and h7 block the king’s exits.",
        "fen": "6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1", "solution": "e1e8",
        "success": "Мат на останній горизонталі. Ти використав не тільки відкриту лінію, а й обмежену мобільність короля.", "success_en": "Back-rank checkmate. You used the open line and the king’s limited mobility.",
    },
    {
        "id": "double-check", "difficulty": 6, "topic": "Подвійний шах", "topic_en": "Double check",
        "title": "Відкрий лінію тури", "title_en": "Open the rook’s line",
        "intro": "У подвійній атаці шах дають одразу дві фігури. Король мусить рухатися: закритися або побити одну з атакувальних фігур недостатньо.", "intro_en": "In a double check, two pieces attack the king at once. The king must move; blocking or capturing only one attacker is not enough.",
        "prompt": "Зроби хід слоном, який відкриє турі вертикаль h і сам теж дасть шах.", "prompt_en": "Move the bishop to uncover the rook on the h-file while giving check itself.",
        "hint": "Слон має перейти на діагональ f6–g7–h8. Не забудь, що після його відходу відкриється лінія тури h1.", "hint_en": "The bishop must reach the f6–g7–h8 diagonal. Moving it also opens the rook’s line from h1.",
        "feedback": "Слон f6 атакує короля h8 по діагоналі, а тура h1 — по вертикалі. Це подвійний шах.", "feedback_en": "The bishop on f6 checks along the diagonal while the rook on h1 checks up the file.",
        "fen": "7k/8/8/8/7B/8/8/K6R w - - 0 1", "solution": "h4f6",
        "success": "Подвійний шах знайдено. Ти врахував і дію слона, і відкриту лінію тури.", "success_en": "Double check. You accounted for both the bishop and the newly opened rook line.",
    },
    {
        "id": "promotion", "difficulty": 7, "topic": "Перетворення пішака", "topic_en": "Pawn promotion",
        "title": "Дорога до останньої лінії", "title_en": "Reach the last rank",
        "intro": "Пішак, що доходить до останньої горизонталі, перетворюється на іншу фігуру. У цій позиції важливо зробити це з темпом.", "intro_en": "A pawn that reaches the last rank must promote. In this position, it matters that the promotion comes with tempo.",
        "prompt": "Просунь пішака c7 на останню горизонталь і обери найсильніше перетворення з шахом.", "prompt_en": "Advance the pawn from c7 and choose the strongest promotion with check.",
        "hint": "Ферзь на c8 атакує короля h8 по восьмій горизонталі.", "hint_en": "A queen on c8 attacks the king on h8 along the eighth rank.",
        "feedback": "Пішак перетворюється на ферзя з шахом. Король h8 мусить відповідати, а ти отримуєш найсильнішу фігуру.", "feedback_en": "The pawn promotes to a queen with check. The king must respond, and you gain the strongest piece.",
        "fen": "7k/2P5/8/8/8/8/8/K7 w - - 0 1", "solution": "c7c8q",
        "success": "Чудово. Ти обрав перетворення з темпом і змусив короля реагувати на шах.", "success_en": "You chose a promotion with tempo and forced the king to answer the check.",
    },
]


def lesson_public(index: int, progress: dict) -> dict:
    item = LESSONS[index]
    board = Board(item["fen"])
    topic_mistakes = progress.get("topic_mistakes", {})
    mistake_count = int(topic_mistakes.get(item["id"], 0))
    coach_note = item["hint"]
    coach_note_en = item["hint_en"]
    if mistake_count >= 2:
        coach_note += " Спробуй спершу назвати всі фігури, які контролюють це поле."
        coach_note_en += " First, list every piece that controls the target square."
    return {
        "index": index,
        "id": item["id"],
        "number": index + 1,
        "total": len(LESSONS),
        "difficulty": item["difficulty"],
        "topic": item["topic"],
        "title": item["title"], "title_en": item["title_en"],
        "topic_en": item["topic_en"],
        "intro": item["intro"], "intro_en": item["intro_en"],
        "prompt": item["prompt"], "prompt_en": item["prompt_en"],
        "hint": coach_note, "hint_en": coach_note_en,
        "pieces": board.board,
        "fen": board.fen(),
        "legal_moves": [move.uci() for move in board.legal_moves()],
        "mistakes": mistake_count,
        "completed": index < int(progress.get("completed", 0)),
    }


def check_answer(index: int, uci: str) -> tuple[bool, str, str]:
    if not 0 <= index < len(LESSONS):
        raise ValueError("Такого уроку немає.")
    board = Board(LESSONS[index]["fen"])
    if uci not in [move.uci() for move in board.legal_moves()]:
        raise ValueError("Цей хід нелегальний.")
    if uci != LESSONS[index]["solution"]:
        return False, "Цей хід не розв’язує завдання. Зупинись на мить і перевір шахи, взяття та незахищені фігури.", "That move does not solve the task. Pause and check checks, captures and undefended pieces."
    board.push_uci(uci)
    return True, LESSONS[index]["success"], LESSONS[index]["success_en"]


def course_index() -> list[dict]:
    return [{"index": i, "number": i + 1, "title": item["title"], "title_en": item["title_en"],
             "topic": item["topic"], "topic_en": item["topic_en"],
             "difficulty": item["difficulty"]} for i, item in enumerate(LESSONS)]
