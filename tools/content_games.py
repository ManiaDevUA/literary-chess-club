"""Famous games. Scores are historical facts; the annotations were written for this project."""


def bi(uk, en):
    return {"uk": uk, "en": en}


W = "https://en.wikipedia.org/wiki/"

GAMES = [
    {"id": "opera", "title": bi("Оперна партія", "Opera Game"), "white": "Paul Morphy",
     "black": "Duke of Brunswick & Count Isouard", "event": bi("Партія-консультація, Париж", "Consultation game, Paris"),
     "year": 1858, "opening": bi("Захист Філідора", "Philidor Defence"), "result": "1-0", "source": W + "Opera_Game",
     "intro": bi("Морфі грав проти двох суперників, які радилися між собою. Простежте, як кожен білий хід або виводить нову фігуру, або відкриває лінію.",
                 "Morphy played two opponents who consulted each other. Watch how each White move either develops a piece or opens a line."),
     "moves": "e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5 Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+ Nxb8 Rd8#",
     "notes": {
         "6": bi("3...Bg4 змушує чорних після 4.dxe5 віддати слона за коня, інакше вони втрачають пішака.", "After 3...Bg4 and 4.dxe5, Black has to give bishop for knight or lose a pawn."),
         "13": bi("Подвійна загроза: f7 і b7. Чорні захищають f7 ферзем, але той перекриває власного слона f8.", "A double threat against f7 and b7. Black defends f7 with the queen, which then blocks the f8 bishop."),
         "15": bi("Морфі не бере b7: у розмінному ендшпілі зайвий пішак був би, але розвиток обіцяє більше.", "Morphy does not take on b7: the pawn would be available, but development promises more."),
         "19": bi("Кінь віддається за два пішаки, щоб відкрити лінії проти короля, що застряг у центрі.", "The knight goes for two pawns to open lines against the king stuck in the centre."),
         "23": bi("Рокіровка одним ходом ховає короля й ставить туру на відкриту вертикаль проти зв'язаного коня.", "Castling hides the king and puts a rook on the open file against the pinned knight in one move."),
         "25": bi("Жертва якості усуває захисника. Друга тура одразу займає його місце в атаці.", "The exchange sacrifice removes a defender; the other rook takes its place at once."),
         "31": bi("Жертва ферзя відволікає коня з лінії d.", "The queen sacrifice drags the knight off the d-file."),
         "33": bi("Мат турою за підтримки слона. У білих лишилися саме ті дві фігури, які потрібні.", "Rook mates with the bishop's support: White kept exactly the two pieces needed.")},
     "takeaway": bi("Випередження в розвитку має ціну лише тоді, коли відкриваються лінії.", "A lead in development pays off once lines are opened.")},
    {"id": "immortal", "title": bi("Безсмертна партія", "Immortal Game"), "white": "Adolf Anderssen",
     "black": "Lionel Kieseritzky", "event": bi("Неофіційна партія, Лондон", "Casual game, London"), "year": 1851,
     "opening": bi("Королівський гамбіт", "King's Gambit"), "result": "1-0", "source": W + "Immortal_Game",
     "intro": bi("Романтичний стиль у чистому вигляді: білі віддають слона, обидві тури й ферзя. За розповіддю самого Кізерицького, він здався після 20.Ke2, тож останні ходи могли не бути зіграні за дошкою.",
                 "Romantic chess in pure form: White gives up a bishop, both rooks and the queen. By Kieseritzky's own account he resigned after 20.Ke2, so the final moves may never have been played."),
     "moves": "e4 e5 f4 exf4 Bc4 Qh4+ Kf1 b5 Bxb5 Nf6 Nf3 Qh6 d3 Nh5 Nh4 Qg5 Nf5 c6 g4 Nf6 Rg1 cxb5 h4 Qg6 h5 Qg5 Qf3 Ng8 Bxf4 Qf6 Nc3 Bc5 Nd5 Qxb2 Bd6 Bxg1 e5 Qxa1+ Ke2 Na6 Nxg7+ Kd8 Qf6+ Nxf6 Be7#",
     "notes": {
         "7": bi("Білий король втрачає рокіровку, але чорний ферзь стане мішенню для темпів.", "White's king loses castling, but Black's queen will become a target for tempo moves."),
         "21": bi("Білі не відступають слоном, а жертвують його, щоб гнати ферзя далі.", "Rather than retreat the bishop, White gives it up to keep chasing the queen."),
         "35": bi("Найвідоміший хід партії: білі пропонують обидві тури. Сучасний аналіз знаходить сильніші продовження, але задум вражає.", "The famous move: White offers both rooks. Modern analysis finds stronger options, yet the idea is striking."),
         "37": bi("Пішак відрізає чорного ферзя від захисту короля.", "The pawn cuts Black's queen off from the king's defence."),
         "45": bi("Мат трьома легкими фігурами проти майже повного чорного комплекту.", "Three minor pieces mate against an almost complete black army.")},
     "takeaway": bi("Матеріал, що не бере участі в захисті, не рахується. Але сучасний захист знайшов би більше ресурсів.", "Material that takes no part in defence does not count — though modern defence would find more resources.")},
    {"id": "evergreen", "title": bi("Вічнозелена партія", "Evergreen Game"), "white": "Adolf Anderssen",
     "black": "Jean Dufresne", "event": bi("Неофіційна партія", "Casual game"), "year": 1852,
     "opening": bi("Гамбіт Еванса", "Evans Gambit"), "result": "1-0", "source": W + "Evergreen_Game",
     "intro": bi("Білі віддають пішака вже на четвертому ході, щоб здобути темпи для центру.", "White gives a pawn on move four to gain tempi for the centre."),
     "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 b4 Bxb4 c3 Ba5 d4 exd4 O-O d3 Qb3 Qf6 e5 Qg6 Re1 Nge7 Ba3 b5 Qxb5 Rb8 Qa4 Bb6 Nbd2 Bb7 Ne4 Qf5 Bxd3 Qh5 Nf6+ gxf6 exf6 Rg8 Rad1 Qxf3 Rxe7+ Nxe7 Qxd7+ Kxd7 Bf5+ Ke8 Bd7+ Kf8 Bxe7#",
     "notes": {
         "7": bi("Гамбіт Еванса: пішак за темп c3 і сильний центр.", "The Evans Gambit: a pawn for the tempo c3 and a strong centre."),
         "33": bi("Кінь жертвується, щоб відкрити вертикаль e і діагоналі.", "The knight is sacrificed to open the e-file and diagonals."),
         "37": bi("Тихий хід перед бурею. У чорних є власна атака на g2, тому білі мусять бути точними.", "A quiet move before the storm. Black threatens g2, so White must be precise."),
         "39": bi("Починається форсована послідовність: кожен хід білих із шахом.", "The forcing sequence begins: every White move is now a check."),
         "43": bi("Подвійний шах слоном і турою.", "A double check from bishop and rook."),
         "47": bi("Мат двома слонами.", "Two bishops deliver mate.")},
     "takeaway": bi("Коли суперник теж атакує, вирішує темп: форсовані ходи повинні йти без паузи.", "When both sides attack, tempo decides: forcing moves must come without a pause.")},
    {"id": "century", "title": bi("Партія століття", "Game of the Century"), "white": "Donald Byrne",
     "black": "Bobby Fischer", "event": bi("Меморіал Розенвальда, Нью-Йорк", "Rosenwald Memorial, New York"), "year": 1956,
     "opening": bi("Захист Грюнфельда", "Grünfeld Defence"), "result": "0-1", "source": W + "The_Game_of_the_Century_(chess)",
     "intro": bi("Тринадцятирічний Фішер карає білих за затримку з рокіровкою.", "A thirteen-year-old Fischer punishes White for delaying castling."),
     "moves": "Nf3 Nf6 c4 g6 Nc3 Bg7 d4 O-O Bf4 d5 Qb3 dxc4 Qxc4 c6 e4 Nbd7 Rd1 Nb6 Qc5 Bg4 Bg5 Na4 Qa3 Nxc3 bxc3 Nxe4 Bxe7 Qb6 Bc4 Nxc3 Bc5 Rfe8+ Kf1 Be6 Bxb6 Bxc4+ Kg1 Ne2+ Kf1 Nxd4+ Kg1 Ne2+ Kf1 Nc3+ Kg1 axb6 Qb4 Ra4 Qxb6 Nxd1 h3 Rxa2 Kh2 Nxf2 Re1 Rxe1 Qd8+ Bf8 Nxe1 Bd5 Nf3 Ne4 Qb8 b5 h4 h5 Ne5 Kg7 Kg1 Bc5+ Kf1 Ng3+ Ke1 Bb4+ Kd1 Bb3+ Kc1 Ne2+ Kb1 Nc3+ Kc1 Rc2#",
     "notes": {
         "21": bi("Замість рокіровки білі вдруге ходять тим самим слоном. Це дає чорним удар.", "Instead of castling, White moves the same bishop again, which gives Black a blow."),
         "22": bi("Кінь іде на край дошки з темпом: брати його невигідно через Nxe4.", "The knight jumps to the rim with tempo: capturing it runs into Nxe4."),
         "34": bi("Жертва ферзя. За нього чорні отримують туру, два слони й пішака, а білий король лишається відкритим.", "The queen sacrifice. Black receives rook, two bishops and a pawn, with the white king exposed."),
         "38": bi("«Млинок»: серія відкритих шахів, під час якої кінь збирає матеріал.", "A windmill: a series of discovered checks while the knight collects material."),
         "82": bi("Усі чорні фігури узгоджено ставлять мат.", "Black's pieces finish the mate in perfect coordination.")},
     "takeaway": bi("Три активні фігури з турою можуть бути сильнішими за ферзя.", "Three active pieces and a rook can outweigh a queen.")},
    {"id": "kasparov-topalov", "title": bi("Безсмертна Каспарова", "Kasparov's Immortal"), "white": "Garry Kasparov",
     "black": "Veselin Topalov", "event": bi("Вейк-ан-Зее", "Wijk aan Zee"), "year": 1999,
     "opening": bi("Захист Пірца", "Pirc Defence"), "result": "1-0", "source": W + "Kasparov%27s_Immortal",
     "intro": bi("Жертва тури виганяє чорного короля через усю дошку.", "A rook sacrifice drives the black king across the whole board."),
     "moves": "e4 d6 d4 Nf6 Nc3 g6 Be3 Bg7 Qd2 c6 f3 b5 Nge2 Nbd7 Bh6 Bxh6 Qxh6 Bb7 a3 e5 O-O-O Qe7 Kb1 a6 Nc1 O-O-O Nb3 exd4 Rxd4 c5 Rd1 Nb6 g3 Kb8 Na5 Ba8 Bh3 d5 Qf4+ Ka7 Rhe1 d4 Nd5 Nbxd5 exd5 Qd6 Rxd4 cxd4 Re7+ Kb6 Qxd4+ Kxa5 b4+ Ka4 Qc3 Qxd5 Ra7 Bb7 Rxb7 Qc4 Qxf6 Kxa3 Qxa6+ Kxb4 c3+ Kxc3 Qa1+ Kd2 Qb2+ Kd1 Bf1 Rd2 Rd7 Rxd7 Bxc4 bxc4 Qxh8 Rd3 Qa8 c3 Qa4+ Ke1 f4 f5 Kc1 Rd2 Qa7",
     "notes": {
         "21": bi("Різнобічні рокіровки ще попереду, але білі вже готують довгу: партія обіцяє взаємні атаки.", "White castles long and the game promises mutual attacks."),
         "47": bi("Початок комбінації: тура за пішака d4.", "The combination starts: a rook for the d4 pawn."),
         "49": bi("Тура на сьомій горизонталі виганяє короля вперед. Брати її ферзем не можна без втрат.", "The rook on the seventh drives the king forward; taking it with the queen costs too much."),
         "55": bi("Білі грають не на негайний мат, а на сітку, з якої король не вийде.", "White aims not at instant mate but at a net the king cannot leave."),
         "71": bi("Тихий хід слоном після серії шахів — найважчий у розрахунку.", "A quiet bishop move after a run of checks — the hardest kind to calculate."),
         "87": bi("Чорні здалися: ферзь і пішаки білих вирішують.", "Black resigned: White's queen and pawns decide.")},
     "takeaway": bi("Далекий розрахунок спирається на прості сигнали: король без пішаків і фігури, відрізані від захисту.", "Deep calculation starts from simple signals: an uncovered king and defenders cut off from it.")},
]
