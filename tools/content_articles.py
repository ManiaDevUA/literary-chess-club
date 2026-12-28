"""Library articles, written for this project in Ukrainian and English."""


def bi(uk, en):
    return {"uk": uk, "en": en}


CATEGORIES = [{"id": i, "title": bi(u, e)} for i, u, e in (
    ("basics", "Основи", "Fundamentals"), ("tactics", "Тактика", "Tactics"), ("openings", "Дебюти", "Openings"),
    ("strategy", "Стратегія", "Strategy"), ("endgames", "Ендшпіль", "Endgames"),
    ("history", "Історія шахів", "Chess history"), ("players", "Шахісти", "Players"))]

SOURCES = {k: {"title": t, "url": u} for k, t, u in (
    ("fide", "FIDE Laws of Chess", "https://handbook.fide.com/chapter/E012023"),
    ("capablanca", "J. R. Capablanca, Chess Fundamentals (1921), Project Gutenberg", "https://www.gutenberg.org/ebooks/33870"),
    ("elasker", "Edward Lasker, Chess Strategy (1915), Project Gutenberg", "https://www.gutenberg.org/ebooks/5614"),
    ("iranica", "Encyclopaedia Iranica: Chess", "https://www.iranicaonline.org/articles/chess-a-board-game/"),
    ("wp-history", "Wikipedia: History of chess", "https://en.wikipedia.org/wiki/History_of_chess"),
    ("wp-champions", "Wikipedia: World Chess Championship", "https://en.wikipedia.org/wiki/World_Chess_Championship"),
    ("wp-london", "Wikipedia: London 1851 chess tournament", "https://en.wikipedia.org/wiki/London_1851_chess_tournament"),
    ("wp-hypermodern", "Wikipedia: Hypermodernism", "https://en.wikipedia.org/wiki/Hypermodernism_(chess)"),
    ("wp-steinitz", "Wikipedia: Wilhelm Steinitz", "https://en.wikipedia.org/wiki/Wilhelm_Steinitz"),
    ("wp-lasker", "Wikipedia: Emanuel Lasker", "https://en.wikipedia.org/wiki/Emanuel_Lasker"),
    ("wp-capablanca", "Wikipedia: José Raúl Capablanca", "https://en.wikipedia.org/wiki/Jos%C3%A9_Ra%C3%BAl_Capablanca"),
    ("wp-alekhine", "Wikipedia: Alexander Alekhine", "https://en.wikipedia.org/wiki/Alexander_Alekhine"),
    ("wp-botvinnik", "Wikipedia: Mikhail Botvinnik", "https://en.wikipedia.org/wiki/Mikhail_Botvinnik"),
    ("wp-tal", "Wikipedia: Mikhail Tal", "https://en.wikipedia.org/wiki/Mikhail_Tal"),
    ("wp-petrosian", "Wikipedia: Tigran Petrosian", "https://en.wikipedia.org/wiki/Tigran_Petrosian"),
    ("wp-fischer", "Wikipedia: Bobby Fischer", "https://en.wikipedia.org/wiki/Bobby_Fischer"),
    ("wp-karpov", "Wikipedia: Anatoly Karpov", "https://en.wikipedia.org/wiki/Anatoly_Karpov"),
    ("wp-kasparov", "Wikipedia: Garry Kasparov", "https://en.wikipedia.org/wiki/Garry_Kasparov"),
    ("wp-polgar", "Wikipedia: Judit Polgár", "https://en.wikipedia.org/wiki/Judit_Polg%C3%A1r"),
)}

ARTICLES = []


def article(id, category, title, intro, sections, takeaway, sources, related, **extra):
    ARTICLES.append({"id": id, "category": category, "title": bi(*title), "intro": bi(*intro),
                     "sections": [{"h": bi(h[0], h[1]), "p": bi(h[2], h[3])} for h in sections],
                     "takeaway": bi(*takeaway), "sources": sources.split(), "related": related.split(), **extra})


def pos(uk, en):
    return bi(uk, en)


# ---------------------------------------------------------------- fundamentals
article("coordinates", "basics", ("Дошка та координати", "The board and its coordinates"),
    ("Нотація дозволяє записати будь-яку партію кількома знаками.", "Notation lets a whole game be written in a few symbols."),
    [("Поля", "Squares", "Вертикалі позначають літерами a–h зліва направо з боку білих, горизонталі — цифрами 1–8 знизу вгору. Поле a1 темне, праворуч унизу в кожного гравця — світле поле.", "Files are lettered a–h from White's left, ranks numbered 1–8 from White's side. a1 is a dark square, and each player has a light square in the right-hand corner."),
     ("Запис ходів", "Writing moves", "K — король, Q — ферзь, R — тура, B — слон, N — кінь; пішака не позначають. x означає взяття, + шах, # мат, O-O і O-O-O — рокіровку. Наприклад, Nxe5 — кінь бере на e5.\nFEN описує одну позицію рядком, PGN — усю партію разом із заголовками.", "K is king, Q queen, R rook, B bishop, N knight; pawns carry no letter. x marks a capture, + check, # mate, O-O and O-O-O castling. Nxe5 means a knight captures on e5.\nFEN describes one position in a line of text; PGN records a whole game with headers.")],
    ("Перед партією перевірте: світле поле праворуч, ферзь на полі свого кольору.", "Before a game check: light square on the right, queen on her own colour."),
    "fide", "piece-moves special-moves")

article("piece-moves", "basics", ("Як ходять фігури", "How the pieces move"),
    ("Кожна фігура має власну геометрію. Сильні ходи починаються з її розуміння.", "Each piece has its own geometry; good moves start from knowing it."),
    [("Далекобійні фігури", "Long-range pieces", "Тура рухається по вертикалях і горизонталях, слон — по діагоналях, ферзь поєднує обидва напрямки. Вони не можуть перестрибувати інші фігури.", "The rook moves along files and ranks, the bishop along diagonals, the queen combines both. None can jump over pieces."),
     ("Король, кінь, пішак", "King, knight, pawn", "Король ходить на одне поле в будь-якому напрямку й не може ставати під удар. Кінь — два поля по прямій і одне вбік, перестрибуючи фігури. Пішак іде вперед на одне поле (з початкового — на два), а б'є по діагоналі вперед.", "The king moves one square in any direction and never into check. The knight goes two squares one way and one to the side, jumping over pieces. A pawn advances one square (two from its starting square) but captures diagonally forward."),
     ("Орієнтовна вартість", "Rough values", "Пішак 1, кінь і слон близько 3, тура 5, ферзь 9. Це лише орієнтир: активність фігури може важити більше.", "Pawn 1, knight and bishop about 3, rook 5, queen 9. A guide only: activity can matter more.")],
    ("Фігура в центрі зазвичай контролює більше полів, ніж на краю.", "A piece in the centre usually controls more squares than one on the edge."),
    "fide", "special-moves check-mate", fen="4k3/8/8/8/3N4/8/8/4K3 w - - 0 1",
    caption=pos("Кінь на d4 контролює вісім полів.", "A knight on d4 controls eight squares."))

article("special-moves", "basics", ("Рокіровка, взяття на проході, перетворення", "Castling, en passant and promotion"),
    ("Три правила, через які найчастіше виникають суперечки.", "Three rules that cause most disputes."),
    [("Рокіровка", "Castling", "Король переміщається на два поля до тури, а тура переходить через нього. Не можна, якщо король або ця тура вже ходили, між ними є фігури, король під шахом, проходить через атаковане поле чи потрапляє під шах.", "The king moves two squares toward a rook and the rook jumps over it. Not allowed if either has moved, pieces stand between them, or the king is in check, crosses an attacked square or lands on one."),
     ("Взяття на проході", "En passant", "Якщо пішак ходить на два поля й стає поруч із пішаком суперника, той може побити його так, ніби він пройшов одне поле. Лише наступним же ходом.", "When a pawn advances two squares and lands beside an enemy pawn, that pawn may capture it as if it had moved one — only on the very next move."),
     ("Перетворення", "Promotion", "Пішак на останній горизонталі стає ферзем, турою, слоном або конем на вибір гравця. Іноді кінь дає шах, якого не дав би ферзь.", "A pawn reaching the last rank becomes a queen, rook, bishop or knight. Sometimes a knight gives a check a queen could not.")],
    ("Право на рокіровку й взяття на проході — частина позиції: вони враховуються і в повторенні.", "Castling and en passant rights are part of the position and count for repetition."),
    "fide", "piece-moves check-mate", fen="r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1",
    caption=pos("Обидві сторони можуть рокіруватися в обидва боки.", "Both sides may castle either way."))

article("check-mate", "basics", ("Шах і мат", "Check and checkmate"),
    ("Мета партії — не взяти короля, а не залишити йому захисту.", "The aim is not to capture the king but to leave it no defence."),
    [("Три способи врятуватися", "Three ways out", "Відійти королем, побити фігуру, що атакує, або перекрити її лінію. Проти подвійного шаху допомагає лише хід королем.", "Move the king, capture the attacker or block its line. Against a double check only a king move works."),
     ("Простий мат", "A basic mate", "Тура й король проти короля: тура відрізає горизонталь, королі стають один навпроти одного, і шах по останній горизонталі стає матом.", "Rook and king against king: the rook cuts off a rank, the kings face each other, and a check on the back rank mates.")],
    ("Оголошуючи шах, спитайте себе, чи наближає він мат.", "When you give check, ask whether it actually brings mate closer."),
    "fide capablanca", "draws basic-mates", fen="6k1/8/6K1/8/8/8/8/R7 w - - 0 1", line="Ra8#")

article("draws", "basics", ("Коли партія закінчується внічию", "When a game is drawn"),
    ("Нічия — окремий результат зі своїми правилами.", "A draw is a result with rules of its own."),
    [("Пат", "Stalemate", "Гравець, чия черга ходити, не має жодного можливого ходу, але його король не під шахом. Це нічия, хоч би яка була перевага в матеріалі.", "The side to move has no legal move and is not in check. It is a draw however large the material edge."),
     ("Інші нічиї", "Other draws", "Триразове повторення позиції, 50 ходів кожної сторони без взяття й руху пішака, недостатньо матеріалу для мату, згода гравців. За правилами FIDE перші дві нічиї гравець заявляє сам, а п'ятиразове повторення і 75 ходів припиняють партію автоматично. Ця програма фіксує нічию автоматично вже на триразовому повторенні та на 50 ходах.", "Threefold repetition, fifty moves each without a capture or pawn move, insufficient material, and agreement. Under FIDE rules the first two are claimed by a player, while fivefold repetition and 75 moves end the game automatically. This program draws automatically at threefold and at fifty moves.")],
    ("З великою перевагою перед кожним ходом перевіряйте, чи має суперник куди ходити.", "When far ahead, check before every move that your opponent still has one."),
    "fide", "check-mate opposition", fen="7k/5K2/6Q1/8/8/8/8/8 b - - 0 1",
    caption=pos("Пат: хід чорних, шаху немає, ходів теж.", "Stalemate: Black to move, not in check, no moves."))

article("tactics-intro", "basics", ("Як шукати тактику", "How to look for tactics"),
    ("Комбінації не з'являються з нічого: у позиції є ознаки.", "Combinations do not come from nowhere: positions show signs."),
    [("Порядок огляду", "A search order", "Спершу шахи, потім взяття, потім загрози — свої й суперника. Ці ходи обмежують відповіді, тому їх легше порахувати.", "Checks first, then captures, then threats — yours and your opponent's. Forcing moves limit the replies and are easier to calculate."),
     ("Сигнали", "Signals", "Незахищені фігури, король і ферзь на одній лінії, перевантажений захисник, слабка остання горизонталь.", "Undefended pieces, king and queen on one line, an overworked defender, a weak back rank.")],
    ("Перед своїм ходом назвіть усі шахи й взяття, які отримає суперник.", "Before moving, name every check and capture your opponent will have."),
    "capablanca", "fork pin back-rank")

# ---------------------------------------------------------------- tactics
article("fork", "tactics", ("Вилка і подвійний удар", "Forks and double attacks"),
    ("Один хід створює дві загрози, а відповісти можна лише на одну.", "One move makes two threats and only one can be met."),
    [("Вилка конем", "The knight fork", "Кінь атакує поля, яких не перекрити. Вилка з шахом особливо сильна: король мусить відповісти негайно.", "A knight's attack cannot be blocked. A fork with check is strongest because the king must answer at once."),
     ("Інші подвійні удари", "Other double attacks", "Ферзь, слон, тура, король і навіть пішак можуть напасти на дві цілі. Шукайте незахищені фігури на одній діагоналі чи горизонталі.", "Queens, bishops, rooks, kings and even pawns can hit two targets. Look for loose pieces on a shared diagonal or rank.")],
    ("Дві незахищені цілі — привід перерахувати всі ходи ферзя й коня.", "Two loose targets are a reason to check every queen and knight move."),
    "capablanca", "tactics-intro skewer", fen="8/8/4k1q1/8/8/8/4N3/K7 w - - 0 1", line="Nf4+")

article("pin", "tactics", ("Зв'язка", "The pin"),
    ("Фігура не може або не хоче піти, бо за нею стоїть цінніша.", "A piece cannot or will not move because something more valuable stands behind it."),
    [("Абсолютна й відносна", "Absolute and relative", "Якщо позаду король, зв'язана фігура ходити з лінії не має права. Якщо ферзь чи тура — може, але ціною матеріалу.", "If the king is behind, the pinned piece may not leave the line. If a queen or rook is behind, it may, at a material price."),
     ("Як користуватися", "Using it", "Атакуйте зв'язану фігуру ще раз, найкраще пішаком. Пам'ятайте, що вона погано захищає інші поля.", "Attack the pinned piece again, ideally with a pawn. Remember that it defends poorly.")],
    ("Зв'язана фігура — ціль і поганий захисник одночасно.", "A pinned piece is both a target and a poor defender."),
    "capablanca", "skewer ruy-lopez", fen="r1bqkbnr/ppp2ppp/2np4/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 0 4", line="d4",
    caption=pos("Кінь c6 зв'язаний слоном b5, і d4 посилює тиск на e5.", "The c6 knight is pinned by the b5 bishop, and d4 adds pressure on e5."))

article("skewer", "tactics", ("Наскрізний удар", "The skewer"),
    ("Зв'язка навпаки: попереду цінніша фігура, і коли вона відходить, гине та, що позаду.", "A reversed pin: the valuable piece is in front, and when it steps aside the one behind falls."),
    [("Де виникає", "Where it arises", "Найчастіше на відкритих лініях в ендшпілі, коли король і тура чи ферзь стоять на одній прямій.", "Mostly on open lines in endgames, when a king and a rook or queen share a line."),
     ("Як захиститися", "Defending", "Не виводьте короля на одну лінію з ферзем, коли суперник має вільну туру чи слона.", "Do not leave your king in line with your queen while the opponent has a free rook or bishop.")],
    ("Шах по лінії варто перевіряти навіть тоді, коли за королем здається порожньо.", "Check every line check, even when the space behind the king looks empty."),
    "capablanca", "pin rook-endings", fen="4q3/8/8/4k3/8/8/8/R5K1 w - - 0 1", line="Re1+ Kd5 Rxe8")

article("discovered", "tactics", ("Відкритий напад і подвійний шах", "Discovered attacks and double check"),
    ("Фігура відходить і відкриває лінію іншій.", "One piece steps away and opens a line for another."),
    [("Дві загрози", "Two threats", "Фігура, що відходить, може взяти матеріал або дати шах, поки лінія за нею вже атакує.", "The moving piece can grab material or give check while the uncovered line attacks something else."),
     ("Подвійний шах", "Double check", "Якщо обидві фігури дають шах, ні взяти, ні перекрити їх одним ходом не можна — король мусить тікати.", "When both give check, neither blocking nor capturing helps: the king must run.")],
    ("Ваші фігури на одній лінії з чужим ферзем — це прихована загроза.", "Two of your pieces lined up with an enemy queen form a hidden threat."),
    "capablanca", "pin fork", fen="3q3k/7p/8/8/8/3B4/8/3R2K1 w - - 0 1", line="Bxh7 Kxh7 Rxd8",
    caption=pos("Слон віддається, щоб відкрити туру проти ферзя.", "The bishop is given to open the rook against the queen."))

article("attraction", "tactics", ("Відволікання й заманювання", "Deflection and attraction"),
    ("Інколи ціль захищена, але захисника можна змусити піти або фігуру — прийти туди, де їй гірше.", "Sometimes a target is defended, but the defender can be forced away, or a piece lured somewhere worse."),
    [("Відволікання", "Deflection", "Жертва змушує фігуру залишити поле чи лінію, які вона охороняла.", "A sacrifice forces a piece off the square or line it guarded."),
     ("Заманювання", "Attraction", "Жертва притягує короля чи фігуру на поле, де чекає вилка або мат. У прикладі тура мусить узяти ферзя й замуровує власного короля.", "A sacrifice drags the king or a piece to a square where a fork or mate waits. In the example the rook must take the queen and buries its own king.")],
    ("Спитайте, яку саме роботу виконує кожен захисник.", "Ask what job each defender is doing."),
    "capablanca", "back-rank overloading", fen="r6k/6pp/7N/8/2Q5/8/8/6K1 w - - 0 1", line="Qg8+ Rxg8 Nf7#",
    caption=pos("Задушений мат: жертва ферзя на g8.", "Smothered mate after a queen sacrifice on g8."))

article("zwischenzug", "tactics", ("Проміжний хід і звільнення лінії", "Zwischenzug and clearance"),
    ("Очікуваний хід не обов'язково треба робити зараз.", "The expected move need not be played yet."),
    [("Проміжний хід", "Zwischenzug", "Замість того щоб одразу відповісти на взяття, гравець вставляє шах чи сильнішу загрозу, а матеріал повертає потім — уже на кращих умовах.", "Instead of recapturing at once, a player inserts a check or bigger threat and takes the material back later on better terms."),
     ("Звільнення поля або лінії", "Clearance", "Власна фігура заважає: її віддають або відводять з темпом, щоб на це поле чи лінію вийшла інша.", "Your own piece is in the way: give it up or move it with tempo so another can use the square or line.")],
    ("Під час розмінів рахуйте не лише взяття, а й шахи між ними.", "During exchanges, calculate the checks in between as well as the captures."),
    "capablanca", "discovered tactics-intro")

article("overloading", "tactics", ("Перевантаження захисника", "Overloading"),
    ("Одна фігура не може виконувати дві термінові роботи.", "One piece cannot do two urgent jobs."),
    [("Як знайти", "Finding it", "Випишіть, що захищає кожна фігура суперника. Якщо вона тримає два поля, атакуйте одне й змусьте залишити друге.", "List what each enemy piece defends. If one holds two points, attack one and make it abandon the other."),
     ("Приклад ідеї", "The idea", "Тура, яка прикриває останню горизонталь і водночас захищає коня, не зможе взяти на коні без ризику дістати мат.", "A rook guarding the back rank and a knight at once cannot recapture for the knight without allowing mate.")],
    ("Захисник, зайнятий двома справами, по суті не захищає жодної.", "A defender with two duties often performs neither."),
    "capablanca", "attraction back-rank")

article("back-rank", "tactics", ("Слабкість останньої горизонталі", "Back-rank weakness"),
    ("Пішаки, що захищають короля, можуть забрати в нього всі виходи.", "The pawns that shelter a king can also take away its exits."),
    [("Ознаки", "Signs", "Король на першій чи восьмій горизонталі, пішаки перед ним не рухалися, а на горизонталі мало захисників.", "The king on its first rank, unmoved pawns in front and few defenders along the rank."),
     ("Профілактика", "Prevention", "Вчасний хід h3 чи g3 дає королю кватирку. Але робіть його, коли є час: кожен пішаковий хід щось послаблює.", "A timely h3 or g3 makes a loophole. Do it when there is time: every pawn move weakens something.")],
    ("Перш ніж вивести останню туру з першої горизонталі, перевірте шахи на ній.", "Before moving the last rook off your back rank, check for checks there."),
    "capablanca", "attraction rook-endings", fen="3r2k1/5ppp/8/8/8/8/4QPPP/4R1K1 w - - 0 1", line="Qe8+ Rxe8 Rxe8#")

# ---------------------------------------------------------------- openings
article("open-games", "openings", ("Відкриті, напіввідкриті та закриті дебюти", "Open, semi-open and closed games"),
    ("Перші два ходи визначають характер боротьби.", "The first two moves set the character of the fight."),
    [("Три групи", "Three groups", "Відкриті починаються 1.e4 e5; напіввідкриті — 1.e4 з іншою відповіддю; закриті — 1.d4 d5. Окремо стоять індійські захисти та флангові початки.", "Open games start 1.e4 e5; semi-open games answer 1.e4 differently; closed games start 1.d4 d5. Indian defences and flank openings stand apart."),
     ("Спільні принципи", "Shared principles", "Боротися за центр, розвивати коней і слонів, сховати короля, поєднати тури. Типові помилки: багато ходів однією фігурою й ранній вихід ферзя.", "Fight for the centre, develop knights and bishops, castle, connect the rooks. Typical mistakes: moving one piece repeatedly and bringing the queen out early.")],
    ("Дебют треба розуміти: запитуйте, що кожен хід робить для центру й розвитку.", "Understand the opening: ask what each move does for the centre and development."),
    "elasker capablanca", "italian ruy-lopez sicilian", after="e4 e5")

article("italian", "openings", ("Італійська партія", "Italian Game"),
    ("Природний розвиток і швидкий тиск на f7.", "Natural development and quick pressure on f7."),
    [("Ідеї білих", "White's ideas", "Слон c4 дивиться на f7. Плани: c3 і d4 для сильного центру або спокійне d3 з маневром коня b1–d2–f1–g3.", "The c4 bishop eyes f7. Plans: c3 and d4 for a big centre, or a quiet d3 with the knight route b1–d2–f1–g3."),
     ("Ідеї чорних і помилки", "Black's ideas and pitfalls", "Чорні відповідають Bc5 або Nf6, вчасно грають d6 чи d5. Поширена помилка — h6 замість розвитку, коли загрози ще немає.", "Black replies with Bc5 or Nf6 and times d6 or d5. A common error is an early h6 instead of developing when nothing is threatened.")],
    ("Центр d4 сильний лише тоді, коли фігури готові його підтримати.", "A d4 centre is strong only when the pieces are ready to back it."),
    "elasker", "ruy-lopez open-games", after="e4 e5 Nf3 Nc6 Bc4 Bc5")

article("ruy-lopez", "openings", ("Іспанська партія", "Ruy Lopez"),
    ("Тиск на коня, який захищає центральний пішак e5.", "Pressure on the knight that guards e5."),
    [("Задум", "The point", "3.Bb5 не виграє пішака одразу, але створює довгий тиск. Після 3...a6 4.Ba4 Nf6 5.O-O білі будують центр ходами Re1, c3, d4.", "3.Bb5 does not win a pawn at once but creates lasting pressure. After 3...a6 4.Ba4 Nf6 5.O-O White builds with Re1, c3 and d4."),
     ("Плани чорних", "Black's plans", "Відігнати слона пішаками a6 і b5, тримати e5 ходом d6, контратакувати ...c5 або ...d5. Не квапитися з ходами, що лишають слабкі поля на ферзевому фланзі.", "Chase the bishop with a6 and b5, hold e5 with d6, counter with ...c5 or ...d5, and avoid careless queenside weaknesses.")],
    ("Іспанська вчить терпінню: перевага виростає з дрібниць.", "The Ruy Lopez teaches patience: the edge grows from small things."),
    "elasker capablanca", "italian pin", after="e4 e5 Nf3 Nc6 Bb5")

article("sicilian", "openings", ("Сицилійський захист", "Sicilian Defence"),
    ("Чорні борються за d4 флангом і отримують несиметричну гру.", "Black fights for d4 from the flank and gets an unbalanced game."),
    [("Структура", "Structure", "Після 2.Nf3 і 3.d4 cxd4 білі мають більше простору, а чорні — зайвий центральний пішак і напіввідкриту вертикаль c.", "After 2.Nf3 and 3.d4 cxd4 White has more space; Black has an extra central pawn and the half-open c-file."),
     ("Плани й помилки", "Plans and mistakes", "Білі часто атакують на королівському фланзі, чорні тиснуть по лінії c. Чорним небезпечно забути про розвиток і короля; білим — атакувати без підготовки.", "White often attacks on the kingside, Black presses down the c-file. Black must not neglect development and king safety; White must not attack unprepared.")],
    ("Несиметрія дає шанси обом: той, хто грає пасивно, програє першим.", "Asymmetry gives both sides chances; the passive player loses them."),
    "elasker", "french caro-kann", after="e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3")

article("french", "openings", ("Французький захист", "French Defence"),
    ("Міцний центр і боротьба за рахунок пішакових ланцюгів.", "A solid centre and a fight of pawn chains."),
    [("Ланцюг", "The chain", "Після 3.e5 білі мають простір на королівському фланзі. Чорні атакують основу ланцюга ходом ...c5, пізніше ...f6.", "After 3.e5 White has kingside space. Black attacks the base of the chain with ...c5 and later ...f6."),
     ("Проблемний слон", "The problem bishop", "Слон c8 замкнений пішаком e6. Чорні намагаються його обміняти або вивести після ...b6.", "The c8 bishop is shut in by e6. Black tries to exchange it or free it with ...b6.")],
    ("Атакуйте основу пішакового ланцюга, а не його вершину.", "Attack the base of a pawn chain, not its tip."),
    "elasker", "caro-kann pawn-structures", after="e4 e6 d4 d5 e5")

article("caro-kann", "openings", ("Захист Каро–Канн", "Caro-Kann Defence"),
    ("Чорні готують ...d5, не замикаючи білопольного слона.", "Black prepares ...d5 without shutting in the light bishop."),
    [("Перевага задуму", "The idea's merit", "1...c6 і 2...d5 дають міцну структуру, а слон виходить на f5 або g4 до ходу ...e6.", "1...c6 and 2...d5 give a sound structure, and the bishop comes out to f5 or g4 before ...e6."),
     ("Що пильнувати", "What to watch", "Чорні трохи відстають у просторі. Після 3.e5 Bf5 важливо вчасно зіграти ...c5 і не дати зловити слона ходами g4 та h4.", "Black has slightly less space. After 3.e5 Bf5, time ...c5 and do not let the bishop be trapped by g4 and h4.")],
    ("Міцність — не пасивність: контрудар у центрі все одно потрібен.", "Solidity is not passivity: the central counterblow is still needed."),
    "elasker", "french slav", after="e4 c6 d4 d5 e5 Bf5")

article("queens-gambit", "openings", ("Ферзевий гамбіт", "Queen's Gambit"),
    ("Білі пропонують фланговий пішак, щоб відтягнути чорних із центру.", "White offers a wing pawn to draw Black off the centre."),
    [("Прийнятий і відхилений", "Accepted and declined", "Після 2...dxc4 білі зазвичай повертають пішака: спроба його втримати коштує чорним позиції. Після 2...e6 виникає міцна, але тіснувата структура.", "After 2...dxc4 White normally regains the pawn: clinging to it costs Black the position. After 2...e6 Black is solid but a little cramped."),
     ("Плани", "Plans", "Білі грають по лінії c, інколи проводять атаку меншості b4–b5. Чорні звільняються ходами ...c5 або ...e5.", "White uses the c-file and sometimes a minority attack with b4–b5. Black frees the game with ...c5 or ...e5.")],
    ("Це не справжня жертва: головна ставка — центр.", "It is not a real sacrifice: the stake is the centre."),
    "elasker capablanca", "slav open-files", after="d4 d5 c4")

article("slav", "openings", ("Слов'янський захист", "Slav Defence"),
    ("Пішак c6 підтримує d5 і залишає слону c8 дорогу.", "The c6 pawn supports d5 and leaves the c8 bishop free."),
    [("Задум", "The point", "Порівняно з 2...e6 чорні можуть вивести слона на f5. У головних варіантах вони беруть на c4 й повертаються до боротьби за e4.", "Unlike 2...e6, Black can develop the bishop to f5. In main lines Black takes on c4 and then contests e4."),
     ("Типова помилка", "A typical mistake", "Розвинути слона раніше, ніж перевірено Qb3: пішак b7 залишається без захисника.", "Developing the bishop without checking Qb3, which hits the now undefended b7 pawn.")],
    ("Перед виходом слона з c8 перевірте, хто захистить b7.", "Before the c8 bishop leaves, check who will guard b7."),
    "elasker", "queens-gambit caro-kann", after="d4 d5 c4 c6 Nf3 Nf6 Nc3 dxc4 a4 Bf5")

article("indian", "openings", ("Індійські захисти", "Indian Defences"),
    ("Чорні спершу контролюють центр фігурами, а пішаками атакують пізніше.", "Black first controls the centre with pieces and strikes with pawns later."),
    [("Основні гілки", "Main branches", "Староіндійський (...g6, ...Bg7, ...d6), Німцовича (...e6, ...Bb4), ферзевоіндійський (...e6, ...b6), Грюнфельда (...g6, ...d5).", "King's Indian (...g6, ...Bg7, ...d6), Nimzo-Indian (...e6, ...Bb4), Queen's Indian (...e6, ...b6), Grünfeld (...g6, ...d5)."),
     ("Ризик", "The risk", "Якщо контрудар ...e5, ...c5 чи ...d5 запізнюється, великий білий центр просто задушить чорних.", "If the counterblow ...e5, ...c5 or ...d5 comes too late, White's big centre simply squeezes Black.")],
    ("Віддаючи центр, заздалегідь знайте, чим його атакуватимете.", "If you concede the centre, know how you will attack it."),
    "wp-hypermodern", "queens-gambit hypermodern", after="d4 Nf6 c4 g6 Nc3 Bg7 e4 d6")

# ---------------------------------------------------------------- strategy
article("pawn-structures", "strategy", ("Пішакові структури", "Pawn structures"),
    ("Пішаки не ходять назад, тому структура диктує плани надовго.", "Pawns never go back, so the structure dictates plans for a long time."),
    [("Слабкості", "Weaknesses", "Ізольований пішак не має сусідів, здвоєні стоять один за одним, відсталий не може просунутися. Їх атакують фігурами.", "An isolated pawn has no neighbours, doubled pawns stand in file, a backward pawn cannot advance. Pieces attack them."),
     ("Сила", "Strengths", "Прохідний пішак і пішакова більшість на фланзі дають план на ендшпіль. Ізольований пішак у центрі натомість дає простір і активність у мітельшпілі.", "A passed pawn or a wing majority gives an endgame plan. An isolated centre pawn, on the other hand, offers space and activity in the middlegame.")],
    ("Перед ходом пішаком спитайте, які поля він залишає назавжди.", "Before a pawn move, ask which squares it abandons for good."),
    "elasker", "weak-squares planning")

article("open-files", "strategy", ("Відкриті вертикалі", "Open files"),
    ("Турам потрібні лінії без власних пішаків.", "Rooks need files free of their own pawns."),
    [("Захоплення лінії", "Taking the file", "Поставте туру на відкриту вертикаль, підтримайте другою, шукайте поле вторгнення на сьомій горизонталі.", "Put a rook on the open file, double behind it and look for an entry point on the seventh rank."),
     ("Коли лінія нічого не дає", "When a file gives nothing", "Якщо всі поля вторгнення захищені, сама лінія не є перевагою. Тоді створіть другу слабкість.", "If every entry square is covered, the file alone is no advantage; create a second weakness.")],
    ("Цінність відкритої лінії — в полях, куди по ній можна зайти.", "An open file is worth the squares it lets you enter."),
    "elasker capablanca", "rook-endings piece-activity")

article("weak-squares", "strategy", ("Слабкі поля й форпости", "Weak squares and outposts"),
    ("Поле слабке, якщо його вже не захистити пішаком.", "A square is weak when no pawn can defend it any more."),
    [("Форпост", "The outpost", "Кінь, підтриманий пішаком на слабкому полі в чужому таборі, часто сильніший за туру. Його важко прогнати.", "A pawn-supported knight on a weak square in enemy territory can rival a rook and is hard to dislodge."),
     ("Боротьба", "Fighting it", "Захисник намагається обміняти фігуру, яка може зайняти слабке поле, або не допустити її туди.", "The defender tries to exchange the piece that could use the square, or keep it away.")],
    ("Спершу знайдіть поле, потім — фігуру, яку туди вести.", "Find the square first, then the piece to take there."),
    "elasker", "pawn-structures exchanges")

article("piece-activity", "strategy", ("Активність фігур і простір", "Piece activity and space"),
    ("Фігура варта стільки, скільки вона робить.", "A piece is worth what it does."),
    [("Найгірша фігура", "The worst piece", "Якщо плану немає, знайдіть найменш активну фігуру й поліпшіть її.", "With no plan in sight, find your least active piece and improve it."),
     ("Перевага в просторі", "Space advantage", "Більше простору — легше перекидати фігури. Володар простору зазвичай уникає розмінів, тісна сторона їх шукає.", "More space makes regrouping easier. The side with space usually avoids exchanges; the cramped side seeks them.")],
    ("Добрий маневр часто сильніший за загрозу в один хід.", "A good manoeuvre is often stronger than a one-move threat."),
    "elasker capablanca", "open-files exchanges")

article("king-safety", "strategy", ("Безпека короля", "King safety"),
    ("Атакувати можна лише маючи тил.", "You can only attack with your own rear secure."),
    [("Укриття", "Shelter", "Три пішаки перед рокірованим королем — найміцніше укриття, поки вони не рухалися.", "Three unmoved pawns in front of a castled king are the sturdiest shelter."),
     ("Коли атакувати", "When to attack", "Коли фігур біля чужого короля більше, ніж захисників, є відкриті лінії, а центр під контролем.", "When you have more pieces near the enemy king than it has defenders, lines are open and the centre is under control.")],
    ("Не рухайте пішаків перед королем без конкретної причини.", "Do not move the pawns in front of your king without a concrete reason."),
    "elasker", "back-rank planning")

article("exchanges", "strategy", ("Розміни", "Exchanges"),
    ("Важливо не те, що знято з дошки, а те, що залишилося.", "What matters is not what leaves the board but what stays."),
    [("Коли мінятися", "When to trade", "Маючи зайвий матеріал, міняйте фігури, а не пішаків. Обмінюйте свою пасивну фігуру на активну чужу.", "Ahead in material, trade pieces rather than pawns. Trade your passive piece for an active enemy one."),
     ("Коли ні", "When not to", "Не міняйтеся, якщо атакуєте або маєте більше простору. Перед кожним розміном уявіть позицію після нього.", "Keep pieces when attacking or holding more space. Picture the position after each trade first.")],
    ("Розмін — це вибір ендшпілю.", "Every exchange is a choice of endgame."),
    "capablanca elasker", "piece-activity king-pawn")

article("planning", "strategy", ("План і профілактика", "Planning and prophylaxis"),
    ("План — це відповідь на те, чого вимагає позиція.", "A plan answers what the position asks for."),
    [("Скласти план", "Making a plan", "Порівняйте королів, структуру, активність і відкриті лінії. Виберіть одну ціль, яку реально посилити за два-три ходи.", "Compare kings, structure, activity and open lines. Choose one goal you can advance in two or three moves."),
     ("Профілактика", "Prophylaxis", "Спитайте, що зробив би суперник, якби був його хід. Інколи найсильніше — запобігти цьому.", "Ask what the opponent would do if it were their move. Sometimes the strongest choice is to prevent it.")],
    ("Поганий план можна виправити; гра без плану просто пливе.", "A flawed plan can be corrected; planless play just drifts."),
    "elasker capablanca", "pawn-structures weak-squares")

# ---------------------------------------------------------------- endgames
article("basic-mates", "endgames", ("Мати самотньому королю", "Mating a lone king"),
    ("Перевагу треба вміти довести до кінця.", "An advantage still has to be converted."),
    [("Тура чи ферзь", "Rook or queen", "Відріжте королю горизонталі, підведіть свого короля, відтісніть на край. З ферзем стережіться пату: тримайтеся на відстані ходу коня.", "Cut off ranks, bring up your king, drive the enemy to the edge. With a queen, beware stalemate: keep a knight's move away."),
     ("Два слони", "Two bishops", "Слони поруч створюють стіну по діагоналях; мат можливий у куті з допомогою короля.", "Bishops side by side build a diagonal wall; mate happens in a corner with the king's help.")],
    ("Без участі власного короля ці мати не ставляться.", "None of these mates works without your king."),
    "capablanca", "check-mate draws", fen="6k1/8/6K1/8/8/8/8/R7 w - - 0 1", line="Ra8#")

article("king-pawn", "endgames", ("Правило квадрата", "The rule of the square"),
    ("Чи наздожене король прохідного пішака — видно без розрахунку ходів.", "Whether a king catches a passed pawn can be seen without calculating."),
    [("Квадрат", "The square", "Уявіть квадрат від пішака до поля перетворення. Якщо король, маючи хід, може в нього вступити, він наздоганяє.", "Draw a square from the pawn to its promotion square. If the king, to move, can step inside, it catches the pawn."),
     ("Винятки", "Exceptions", "Пішак на початковій горизонталі ходить на два поля, тому квадрат рахують із наступної. Фігури на шляху короля теж важать.", "A pawn on its starting rank may move two, so count from one rank further. Obstacles in the king's path matter too.")],
    ("Перед розміном останньої фігури порахуйте квадрат.", "Before trading the last piece, count the square."),
    "capablanca", "opposition wrong-bishop", fen="8/8/8/8/1k5P/8/8/K7 w - - 0 1", line="h5 Kc5 h6 Kd6 h7 Ke7 h8=Q")

article("opposition", "endgames", ("Опозиція й ключові поля", "Opposition and key squares"),
    ("У пішаковому ендшпілі важливо не лише де стоять королі, а й чий хід.", "In pawn endings it matters not only where the kings are but who is to move."),
    [("Опозиція", "Opposition", "Королі на одній лінії через одне поле: той, хто має ходити, мусить поступитися.", "Kings on one line with a square between: the side to move must give way."),
     ("Ключові поля", "Key squares", "Для пішака на 2–4 горизонталі це три поля на два ряди попереду нього. Якщо сильніший король зайняв одне з них, пішак пройде. Крайові пішаки підкоряються іншим правилам.", "For a pawn on ranks 2–4 they are the three squares two ranks ahead. If the stronger king reaches one, the pawn queens. Rook pawns follow other rules.")],
    ("Спочатку вперед іде король, потім пішак.", "The king goes first, the pawn follows."),
    "capablanca", "king-pawn draws", fen="8/8/4k3/8/4K3/8/4P3/8 w - - 0 1",
    caption=pos("Хід білих: опозиція в чорних, але запасний хід пішаком e3 повертає її білим.", "White to move: Black holds the opposition, but the spare pawn move e3 hands it back to White."))

article("rook-endings", "endgames", ("Принципи турових закінчень", "Principles of rook endings"),
    ("Турові ендшпілі трапляються найчастіше.", "Rook endings are the most common of all."),
    [("Активність", "Activity", "Активна тура часто варта пішака. Ставте туру позаду прохідного пішака — свого чи чужого.", "An active rook is often worth a pawn. Put it behind a passed pawn, yours or the opponent's."),
     ("Король", "The king", "Відрізаний від пішака король — головна причина поразок. Відрізайте чужого короля по вертикалі.", "A king cut off from the pawn is the main cause of defeat. Cut the enemy king off along a file.")],
    ("Вивчіть дві позиції: Лусени й Філідора.", "Learn two positions: Lucena and Philidor."),
    "capablanca", "lucena philidor")

article("lucena", "endgames", ("Позиція Лусени", "The Lucena position"),
    ("Головний спосіб виграти туровий ендшпіль із пішаком на сьомій.", "The key winning method with a pawn on the seventh."),
    [("Задум", "The idea", "Король стоїть перед пішаком і не може вийти через шахи. Тура відтісняє чужого короля й будує «міст» на четвертій горизонталі.", "The king stands before its pawn and cannot escape the checks. The rook pushes the enemy king away and builds a bridge on the fourth rank."),
     ("Міст", "The bridge", "Коли король виходить униз назустріч шахам, тура перекриває останній із них — і пішак перетворюється.", "As the king walks down toward the checking rook, your rook blocks the final check and the pawn queens.")],
    ("Спершу відсуньте чужого короля, потім виводьте свого.", "First push the enemy king away, then bring yours out."),
    "capablanca", "philidor rook-endings", fen="1K1k4/1P6/8/8/8/8/r7/2R5 w - - 0 1",
    line="Rd1+ Ke7 Rd4 Ra1 Kc7 Rc1+ Kb6 Rb1+ Kc6 Rc1+ Kb5 Rb1+ Rb4")

article("philidor", "endgames", ("Захист Філідора", "The Philidor defence"),
    ("Надійний спосіб зробити нічию без пішака.", "A reliable drawing method a pawn down."),
    [("Шоста горизонталь", "The sixth rank", "Король захисника стоїть перед пішаком, тура тримає шосту горизонталь (третю зі свого боку) й не пускає чужого короля.", "The defending king stands before the pawn and the rook holds the third rank from its side, keeping the attacking king out."),
     ("Перехід за спину", "Going behind", "Щойно пішак ступає на шосту, тура йде вниз і шахує ззаду: королю білих уже нема де сховатися.", "The moment the pawn advances to the sixth, the rook drops back and checks from behind; the king has no shelter left.")],
    ("Чекайте на ряду, доки пішак не рушить, і тоді йдіть у тил.", "Wait on the rank until the pawn moves, then go behind."),
    "capablanca", "lucena rook-endings", fen="4k3/7R/r7/4PK2/8/8/8/8 w - - 0 1", line="e6 Ra1 Kf6 Rf1+")

article("wrong-bishop", "endgames", ("Легкі фігури: «не той» слон", "Minor pieces: the wrong bishop"),
    ("Зайві слон і пішак не завжди виграють.", "An extra bishop and pawn do not always win."),
    [("Крайовий пішак", "The rook pawn", "Якщо слон не контролює поле перетворення крайового пішака, а король захисника дістався кута, виграшу немає.", "If the bishop cannot control the rook pawn's promotion square and the defending king reaches that corner, there is no win."),
     ("Коні та слони", "Knights and bishops", "Слон сильніший у відкритих позиціях із пішаками на двох флангах, кінь — у закритих. Один кінь чи слон без пішаків мату не ставить.", "A bishop excels in open positions with pawns on both wings, a knight in closed ones. A lone minor piece cannot mate.")],
    ("Перед спрощенням перевірте колір кутового поля.", "Before simplifying, check the colour of the corner square."),
    "capablanca", "king-pawn exchanges", fen="7k/8/5K1P/8/8/8/8/5B2 w - - 0 1",
    caption=pos("Нічия: світлопольний слон не проганяє короля з h8.", "A draw: the light-squared bishop cannot drive the king from h8."))

# ---------------------------------------------------------------- history
article("origins", "history", ("Походження шахів", "The origins of chess"),
    ("Одного автора в шахів немає.", "Chess has no single inventor."),
    [("Індія та Персія", "India and Persia", "Найдавнішим виразним попередником вважають індійську чатурангу, відому приблизно з VI століття. У Персії гра стала шатранджем.", "The earliest clear ancestor is the Indian chaturanga, known from about the sixth century. In Persia it became shatranj."),
     ("Шлях у Європу", "The road to Europe", "Через арабомовний світ гра дісталася Іспанії та Італії близько X століття. Фігури тоді рухалися повільніше: ферзь — на одне поле по діагоналі.", "Through the Arabic-speaking world the game reached Spain and Italy around the tenth century. Pieces were slower then: the queen's ancestor moved one square diagonally.")],
    ("Сучасні шахи — результат довгого шляху між культурами.", "Modern chess is the product of a long passage between cultures."),
    "iranica wp-history", "modern-rules")

article("modern-rules", "history", ("Народження сучасних правил", "How the modern rules arose"),
    ("Наприкінці XV століття гра різко прискорилася.", "At the end of the fifteenth century the game became much faster."),
    [("Новий ферзь", "The new queen", "В Іспанії та Італії ферзь і слон отримали сучасну далекобійність. Мат у кілька ходів став реальним, і дебют набув ваги.", "In Spain and Italy the queen and bishop gained their modern range. Quick mates became possible and openings began to matter."),
     ("Поступове узгодження", "Slow standardisation", "Рокіровка, пат і перетворення ще століттями трактувалися по-різному. Єдині міжнародні правила утвердилися з появою FIDE (1924).", "Castling, stalemate and promotion varied for centuries. Uniform international rules settled after FIDE was founded in 1924.")],
    ("Правила — теж частина історії гри.", "The rules themselves have a history."),
    "wp-history fide", "origins romantic-era", )

article("romantic-era", "history", ("Романтична доба й перші турніри", "The Romantic era and early tournaments"),
    ("У XIX столітті цінували атаку й жертву.", "The nineteenth century prized attack and sacrifice."),
    [("Стиль", "The style", "Гамбіти приймали з честі, захист вважали другорядним. Андерсен і Морфі лишили партії, які вивчають досі.", "Gambits were accepted as a matter of honour and defence was secondary. Anderssen and Morphy left games still studied today."),
     ("Лондон 1851", "London 1851", "Один із перших великих міжнародних турнірів виграв Адольф Андерсен.", "Adolf Anderssen won one of the first great international tournaments.")],
    ("Романтичні партії найкраще показують силу розвитку й відкритих ліній.", "Romantic games are the clearest lessons in development and open lines."),
    "wp-london wp-history", "modern-rules classical-school steinitz")

article("classical-school", "history", ("Класична школа", "The classical school"),
    ("Атака повинна мати підстави.", "An attack needs grounds."),
    [("Ідея Стейніца", "Steinitz's idea", "Оцінювати позицію за сталими ознаками: структурою, слабкими полями, активністю. Накопичувати дрібні переваги й захищатися впевнено.", "Judge a position by lasting features: structure, weak squares, activity. Accumulate small edges and defend with confidence."),
     ("Продовження", "Continuation", "Зігберт Тарраш популяризував ці принципи, наголошуючи на просторі й рухливості фігур.", "Siegbert Tarrasch popularised these principles, stressing space and mobility.")],
    ("Спершу перевага, потім атака.", "First an advantage, then the attack."),
    "wp-steinitz wp-history", "romantic-era hypermodern steinitz")

article("hypermodern", "history", ("Гіпермодернізм", "Hypermodernism"),
    ("У 1920-х центр навчилися тримати здалеку.", "In the 1920s players learned to control the centre from afar."),
    [("Постаті", "The figures", "Арон Німцович, Ріхард Реті та інші показали, що великий пішаковий центр може стати ціллю.", "Aron Nimzowitsch, Richard Réti and others showed that a big pawn centre can become a target."),
     ("Спадок", "Legacy", "Фіанкетто й індійські захисти увійшли в повсякденну практику й доповнили класичні принципи, а не скасували їх.", "Fianchetto and Indian defences became everyday practice, complementing classical principles rather than replacing them.")],
    ("Контроль центру не тотожний його заняттю.", "Controlling the centre is not the same as occupying it."),
    "wp-hypermodern", "classical-school indian")

article("championship", "history", ("Звання чемпіона світу", "The world championship"),
    ("Від приватних матчів до системи відбору.", "From private matches to a qualification system."),
    [("Матчі", "Matches", "1886 року Стейніц переміг Цукерторта в матчі, який вважають першим офіційним. Довго умови матчу визначав чинний чемпіон.", "In 1886 Steinitz beat Zukertort in what counts as the first official match. For decades the champion set the terms."),
     ("FIDE і розкол", "FIDE and the split", "Після смерті Алехіна FIDE 1948 року провела матч-турнір. У 1993–2006 роках існували дві лінії чемпіонів, які потім об'єднали.", "After Alekhine's death FIDE held a match-tournament in 1948. From 1993 to 2006 there were two lines of champions, later reunified.")],
    ("Перелік чемпіонів — зручна вісь для вивчення розвитку ідей.", "The line of champions is a useful thread for following the development of ideas."),
    "wp-champions", "steinitz botvinnik kasparov")


# ---------------------------------------------------------------- players
def player(id, name, years, intro, life, style, takeaway, related):
    article(id, "players", name, intro,
            [("Життя та титули", "Life and titles", f"{years[0]} {life[0]}", f"{years[1]} {life[1]}"),
             ("Стиль і внесок", "Style and legacy", style[0], style[1])],
            takeaway, "wp-" + id, related)


player("steinitz", ("Вільгельм Стейніц", "Wilhelm Steinitz"), ("Народився 14 травня 1836 року в Празі, помер 12 серпня 1900 року в Нью-Йорку.", "Born 14 May 1836 in Prague, died 12 August 1900 in New York."),
    ("Перший офіційний чемпіон світу й теоретик позиційної гри.", "The first official world champion and the theorist of positional play."),
    ("Чемпіон світу 1886–1894. Титул втратив у матчі з Ласкером.", "World champion 1886–1894; lost the title to Lasker."),
    ("Почавши як атакувальний гравець, дійшов до думки, що атака виправдана лише за наявності переваги. Його принципи стали основою класичної школи.", "Beginning as an attacker, he concluded that an attack is justified only by an existing advantage. His principles founded the classical school."),
    ("Вчіться в нього оцінювати, перш ніж атакувати.", "Learn from him to evaluate before attacking."), "classical-school lasker championship")
player("lasker", ("Емануїл Ласкер", "Emanuel Lasker"), ("Народився 24 грудня 1868 року в Берліхені, помер 11 січня 1941 року в Нью-Йорку.", "Born 24 December 1868 in Berlinchen, died 11 January 1941 in New York."),
    ("Чемпіон, який утримував титул найдовше.", "The champion who held the title longest."),
    ("Чемпіон світу 1894–1921. Був також доктором математики.", "World champion 1894–1921; he also held a doctorate in mathematics."),
    ("Грав практично: вибирав продовження, незручні саме для цього суперника, чудово захищався й вигравав ендшпілі. Не плутайте його з Едвардом Ласкером, автором Chess Strategy.", "A practical fighter who chose lines awkward for the particular opponent, defended superbly and excelled in endgames. Not to be confused with Edward Lasker, author of Chess Strategy."),
    ("Важка позиція ще не програна: створюйте проблеми.", "A hard position is not yet lost: keep posing problems."), "steinitz capablanca")
player("capablanca", ("Хосе Рауль Капабланка", "José Raúl Capablanca"), ("Народився 19 листопада 1888 року в Гавані, помер 8 березня 1942 року в Нью-Йорку.", "Born 19 November 1888 in Havana, died 8 March 1942 in New York."),
    ("Майстер ясної гри та ендшпілю.", "A master of clarity and the endgame."),
    ("Чемпіон світу 1921–1927. Титул виграв у Ласкера, поступився Алехіну.", "World champion 1921–1927; took the title from Lasker and lost it to Alekhine."),
    ("Прості ходи, гармонія фігур, бездоганна техніка. Його Chess Fundamentals досі радять початківцям.", "Simple moves, harmonious pieces, fine technique. His Chess Fundamentals is still recommended to learners."),
    ("Ясність — сила: не ускладнюйте без потреби.", "Clarity is strength: do not complicate without need."), "alekhine exchanges rook-endings")
player("alekhine", ("Олександр Алехін", "Alexander Alekhine"), ("Народився 31 жовтня 1892 року в Москві, помер 24 березня 1946 року в Ешторілі.", "Born 31 October 1892 in Moscow, died 24 March 1946 in Estoril."),
    ("Чемпіон із рідкісною комбінаційною фантазією.", "A champion of rare combinative imagination."),
    ("Чемпіон світу 1927–1935 і 1937–1946. Єдиний, хто помер, володіючи титулом. Значну частину життя прожив у Франції.", "World champion 1927–1935 and 1937–1946, the only champion to die holding the title. He lived much of his life in France."),
    ("Глибока підготовка й динамічна гра по всій дошці. На його репутацію лягла тінь антисемітських статей, опублікованих під його ім'ям під час німецької окупації.", "Deep preparation and dynamic play across the whole board. His reputation is shadowed by antisemitic articles published under his name during the German occupation."),
    ("Атака народжується з активної позиції та праці над аналізом.", "Attacks grow from active positions and serious analysis."), "capablanca botvinnik")
player("botvinnik", ("Михайло Ботвинник", "Mikhail Botvinnik"), ("Народився 17 серпня 1911 року в Куоккалі, помер 5 травня 1995 року в Москві.", "Born 17 August 1911 in Kuokkala, died 5 May 1995 in Moscow."),
    ("Чемпіон, який зробив підготовку наукою.", "The champion who turned preparation into a science."),
    ("Чемпіон світу 1948–1957, 1958–1960 і 1961–1963. Інженер-електротехнік за фахом.", "World champion 1948–1957, 1958–1960 and 1961–1963; an electrical engineer by profession."),
    ("Системна робота над дебютами, фізичною формою та власними помилками. Згодом очолював відому шахову школу.", "Systematic work on openings, fitness and his own mistakes. He later led a well-known chess school."),
    ("Аналізуйте власні поразки — це найдешевший учитель.", "Analyse your own losses; they are the cheapest teacher."), "tal petrosian kasparov")
player("tal", ("Михайло Таль", "Mikhail Tal"), ("Народився 9 листопада 1936 року в Ризі, помер 28 червня 1992 року в Москві.", "Born 9 November 1936 in Riga, died 28 June 1992 in Moscow."),
    ("«Чарівник із Риги», майстер жертв.", "The Magician from Riga, a master of sacrifice."),
    ("Чемпіон світу 1960–1961: переміг Ботвинника й поступився йому в матчі-реванші.", "World champion 1960–1961: he beat Botvinnik and lost the return match."),
    ("Створював позиції, де розрахувати все неможливо, а ініціатива вирішує. Грав на найвищому рівні попри слабке здоров'я.", "He created positions too complex to calculate fully, where initiative decided, and stayed at the top despite poor health."),
    ("Ініціатива має практичну ціну, навіть коли аналіз не дає повної відповіді.", "Initiative has practical value even when analysis cannot settle the matter."), "botvinnik petrosian")
player("petrosian", ("Тигран Петросян", "Tigran Petrosian"), ("Народився 17 червня 1929 року в Тбілісі, помер 13 серпня 1984 року в Москві.", "Born 17 June 1929 in Tbilisi, died 13 August 1984 in Moscow."),
    ("Неперевершений майстер профілактики.", "An unrivalled master of prophylaxis."),
    ("Чемпіон світу 1963–1969: переміг Ботвинника, захистив титул проти Спаського 1966 року й поступився йому 1969-го.", "World champion 1963–1969: he beat Botvinnik, defended against Spassky in 1966 and lost to him in 1969."),
    ("Бачив загрози задовго до того, як вони виникали, і часто жертвував якість заради позиційної надійності.", "He saw threats long before they appeared and often gave up the exchange for positional security."),
    ("Запобігти загрозі зазвичай легше, ніж відбити її.", "Preventing a threat is usually easier than meeting it."), "planning tal fischer")
player("fischer", ("Боббі Фішер", "Bobby Fischer"), ("Народився 9 березня 1943 року в Чикаго, помер 17 січня 2008 року в Рейк'явіку.", "Born 9 March 1943 in Chicago, died 17 January 2008 in Reykjavik."),
    ("Одинак, який перервав гегемонію радянської школи.", "The lone player who broke the Soviet hold on the title."),
    ("Чемпіон світу 1972–1975: переміг Спаського в Рейк'явіку. 1975 року не захищав титул, і чемпіоном оголосили Карпова.", "World champion 1972–1975 after beating Spassky in Reykjavik. He did not defend in 1975 and Karpov was named champion."),
    ("Точна, енергійна гра, чудова дебютна підготовка. Пізніші публічні висловлювання Фішера, зокрема антисемітські, були широко засуджені.", "Precise, energetic play and superb opening preparation. His later public statements, antisemitic ones included, were widely condemned."),
    ("Ясний план і точність здатні перемогти цілу систему.", "A clear plan and accuracy can overcome a whole system."), "karpov championship")
player("karpov", ("Анатолій Карпов", "Anatoly Karpov"), ("Народився 23 травня 1951 року в Златоусті.", "Born 23 May 1951 in Zlatoust."),
    ("Віртуоз позиційного тиску.", "A virtuoso of positional pressure."),
    ("Чемпіон світу 1975–1985 та чемпіон FIDE 1993–1999. Провів із Каспаровим кілька матчів за титул.", "World champion 1975–1985 and FIDE champion 1993–1999; he played several title matches against Kasparov."),
    ("Обмежував можливості суперника тихими ходами й використовував найменшу неточність.", "He restricted the opponent with quiet moves and used the slightest inaccuracy."),
    ("Спершу відберіть у суперника активність.", "First take away the opponent's activity."), "kasparov piece-activity")
player("kasparov", ("Гаррі Каспаров", "Garry Kasparov"), ("Народився 13 квітня 1963 року в Баку.", "Born 13 April 1963 in Baku."),
    ("Динаміка, підготовка й енергія на найвищому рівні.", "Dynamics, preparation and energy at the highest level."),
    ("Беззаперечний чемпіон світу 1985–1993, класичний — 1993–2000; поступився Крамнику. 1997 року програв матч комп'ютеру Deep Blue.", "Undisputed world champion 1985–1993 and classical champion until 2000, when he lost to Kramnik. In 1997 he lost a match to the computer Deep Blue."),
    ("Ініціатива з перших ходів, глибокі дебютні новинки, складний розрахунок.", "Initiative from the first moves, deep opening novelties and complex calculation."),
    ("Динаміка компенсує матеріал, якщо фігури працюють разом.", "Activity can repay material when the pieces work together."), "karpov polgar championship")
player("polgar", ("Юдіт Полгар", "Judit Polgár"), ("Народилася 23 липня 1976 року в Будапешті.", "Born 23 July 1976 in Budapest."),
    ("Найсильніша шахістка в історії.", "The strongest woman player in history."),
    ("Стала гросмейстеринею 1991 року у 15 років. Найвищий рейтинг — 2735 (2005), входила до світової десятки. Завершила кар'єру 2014 року.", "Became a grandmaster in 1991 at fifteen. Peak rating 2735 (2005); she reached the world top ten and retired in 2014."),
    ("Гостра атакувальна гра й участь у відкритих турнірах нарівні з чоловіками.", "Sharp attacking play, competing in open events on equal terms with men."),
    ("Рівень визначають праця й практика проти сильних суперників.", "Strength comes from work and practice against strong opposition."), "kasparov tal")
