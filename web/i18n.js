(() => {
  const EN = {
    'ШАХИ':'CHESS', 'Локальна гра':'Local chess', 'Клуб-бібліотека':'Club library', 'Читальний зал':'Reading room', 'Працює локально':'Runs locally', 'Мережа лише для імпорту':'Network only for imports',
    'Головна':'Home', 'Партія':'Game', 'Навчання':'Library', 'Статистика':'Statistics', 'Профіль':'Profile', 'Налаштування':'Settings',
    'РОБОЧИЙ СТІЛ':'WORKSPACE', 'Локально':'Local',
    'ШАХОВИЙ ПРОСТІР · 00':'CHESS ROOM · 00', 'Партії, класичні позиції та власний рейтинг — на одному місці.':'Games, classic positions and your rating in one place.', 'Почати партію':'Start a game',
    'НА ДОШЦІ':'ON THE BOARD', 'АНІМАЦІЯ · 5 С':'LOOP · 5 SEC', 'АНІМАЦІЯ · 20 С':'LOOP · 20 SEC', 'Розвиток фігур · контроль центру':'Piece development · central control', 'Обхід коня · 64 стрибки':'Knight’s tour · 64 jumps',
    'КОРОТКА ІСТОРІЯ':'A SHORT HISTORY', 'Від чатуранги до сучасної дошки':'From chaturanga to the modern board',
    'Джерела':'Sources', 'ПРО ПРОЄКТ':'ABOUT THE PROJECT', 'Шахи, що залишаються на твоєму комп’ютері':'Chess that stays on your computer', 'Це локальна шахова програма: партії, профіль, рейтинг і навчальний прогрес зберігаються на пристрої. Для гри та тренувань інтернет не потрібен; мережа використовується лише тоді, коли ти сам відкриваєш зовнішні шахові ресурси або імпортуєш публічний профіль.':'This is a local chess app: games, profile, rating and training progress stay on your device. Playing and training do not need internet; a connection is only used when you open external chess resources or import a public profile.', 'Хід коня · Г-подібний стрибок':'The knight’s move · an L-shaped jump', 'Дві клітинки в одному напрямку й одна вбік. Кінь перестрибує інші фігури.':'Two squares in one direction and one to the side. The knight can jump over other pieces.', 'Кожен стрибок змінює колір поля: парні 64 ходи повертають на стартовий колір.':'Every jump changes square color. An even 64-move route returns to the starting color.', 'У центрі кінь контролює до 8 полів, у куті — 2. Його цінність — приблизно 3 пішаки; вилка атакує дві цілі за один хід.':'In the center, a knight can control up to 8 squares; in a corner, only 2. It is worth about 3 pawns, and a fork attacks two targets in one move.', 'Гра з тренером':'Play with a coach', 'ПРАКТИКА':'PRACTICE', 'Повернись до дошки':'Back to the board', 'Обери суперника, контроль часу та почни нову партію.':'Choose an opponent and a time control, then start a game.', 'Перейти до бібліотеки':'Open the library',
    'ШАХОВА ДОШКА · 01':'CHESSBOARD · 01', 'Зосередься на позиції. Решта — зайве.':'Focus on the position. Nothing else matters.', 'Нова партія':'New game',
    'Режим':'Mode', 'Гравець проти комп’ютера':'Player vs computer', 'Двоє гравців':'Two players', 'Комп’ютер проти комп’ютера':'Computer vs computer',
    'Суперник':'Opponent', 'Контроль часу':'Time control', 'Без обмеження часу':'No time limit', '5 хв':'5 min', '10 хв':'10 min', '15 хв + 10 с':'15 min + 10 sec', 'Підказки':'Move hints',
    'Білі ходять першими':'White moves first', 'Перевернути дошку':'Flip board', 'Поточний суперник':'CURRENT OPPONENT', 'Налаштувати суперника':'Configure opponent',
    'ЗАПИС ПАРТІЇ':'MOVE HISTORY', '0 ходів':'0 moves', 'Ходи з’являться тут':'Moves will appear here', 'після першого переміщення':'after the first move', 'Зберегти':'Save', 'Відкрити':'Open',
    'ШАХОВА БІБЛІОТЕКА · 02':'CHESS LIBRARY · 02', 'Нотатки з класичних книжок, показові позиції та великі добірки задач.':'Notes from classic books, annotated positions and puzzle collections.', 'Книжкова бібліотека, позиції для аналізу та персональна програма з тренером Біхо.':'A chess library, study positions and a personal course with Beho the coach.',
    'Книжкові уривки':'Book notes', 'Позиції на дошці':'Board positions', 'Тематичні задачі':'Puzzle themes', 'Партії з книжки':'Book games', 'ПОШУК':'SEARCH',
    'Назва, тема або автор…':'Title, topic or author…', 'Текстові нотатки — українські перекази ідей із зазначених видань, не дослівні уривки. Зовнішні задачі відкривають Lichess і потребують інтернету; сама шахова програма працює офлайн.':'The notes are Ukrainian summaries of ideas from the listed books, not direct quotations. External puzzle sets require an internet connection; the chess app itself works offline.',
    'ОСОБИСТИЙ ПРОФІЛЬ · 05':'PLAYER PROFILE · 05', 'Рейтинг, результати та інформація про гравця.':'Rating, results and player details.', 'Редагувати профіль':'Edit profile', 'ГРАВЕЦЬ':'PLAYER', 'Опис профілю ще не додано.':'No profile description yet.',
    'Країну не вказано':'Country not set', 'ПОТОЧНИЙ РЕЙТИНГ':'CURRENT RATING', 'Партії':'Games', 'зіграно':'played', 'Перемоги':'Wins', 'у рейтингових партіях':'in rated games', 'Відсоток перемог':'Win rate', 'від усіх партій':'of all games',
    'ІСТОРІЯ РЕЙТИНГУ':'RATING HISTORY', 'Зміни профілю записуються в локальну базу після натискання «Зберегти зміни». Експорт резервної копії доступний у вікні редагування.':'Profile changes are saved locally after selecting “Save changes”. Profile backup is available in the editor.',
    'ЗОВНІШНІЙ ВИГЛЯД · 04':'APPEARANCE · 04', 'Обери оформлення дошки та робочого простору. Зміни збережуться у профілі.':'Choose the board and workspace appearance. Changes are saved to your profile.',
    'ТЕМИ ОФОРМЛЕННЯ':'APPEARANCE THEMES', 'Вигляд шахового клубу':'Chess room appearance', 'Тема застосовується одразу до всієї програми.':'The theme is applied across the app immediately.',
    'Класична':'Classic', 'Папір, шавлія та дубова дошка':'Paper, sage and oak board', 'Темна':'Dark', 'Графіт і приглушений зелений':'Graphite and muted green', 'Солодке королівство':'Sweet kingdom', 'Полуничний крем і ваніль':'Strawberry cream and vanilla',
    'Готична':'Gothic', 'Бордо, чорнило й старий камінь':'Burgundy, ink and old stone', 'Новорічна · ранок':'New Year · morning', 'Іній, сніг і ранкове світло':'Frost, snow and morning light', 'Новорічна · вечір':'New Year · evening', 'Ялиновий ліс і теплі вогні':'Spruce forest and warm lights',
    'Налаштування зберігаються локально':'Settings are stored locally', 'Вибрана тема й мова залишаються після перезапуску та переносяться разом із резервною копією профілю.':'The selected theme and language remain after restart and are included in the profile backup.',
    'МОВА ІНТЕРФЕЙСУ':'INTERFACE LANGUAGE', 'Мова':'Language', 'Пошук доступних мов інтерфейсу.':'Search available interface languages.', 'Назва мови':'Language name', 'Пошук':'Search', 'Українська':'Ukrainian', 'English':'English', 'Застосувати':'Apply',
    'Профіль гравця':'Player profile', 'ОСОБИСТІ ДАНІ':'PROFILE DETAILS', 'БАНЕР ПРОФІЛЮ':'PROFILE BANNER', 'Аватар відображається біля імені та в профілі.':'The avatar appears next to your name and on your profile.',
    'ІМ’Я':'NAME', 'СИМВОЛ АВАТАРА, ЯКЩО НЕ ЗАВАНТАЖЕНО МЕДІА':'AVATAR SYMBOL, IF NO MEDIA IS UPLOADED', 'АВАТАР — ЗОБРАЖЕННЯ, GIF АБО ВІДЕО':'AVATAR — IMAGE, GIF OR VIDEO',
    'Прибрати медіа':'Remove media', 'PNG, JPG, WebP, GIF, MP4 або WebM · до 4 МБ.':'PNG, JPG, WebP, GIF, MP4 or WebM · up to 4 MB.', 'БАНЕР ПРОФІЛЮ':'PROFILE BANNER', 'Прибрати банер':'Remove banner',
    'PNG, JPG, WebP або GIF · до 4 МБ.':'PNG, JPG, WebP or GIF · up to 4 MB.', 'ОПИС ПРОФІЛЮ':'PROFILE DESCRIPTION', 'Кілька слів про себе, шахи або улюблений дебют…':'A few words about yourself, chess or your favourite opening…', 'До 280 символів.':'Up to 280 characters.',
    'КРАЇНА':'COUNTRY', 'Не вказано':'Not set', 'ПОТОЧНИЙ РЕЙТИНГ':'CURRENT RATING', 'Новий профіль починає з 150 Elo. Після рейтингових партій зміна рахується з K = 32.':'A new profile starts at 150 Elo. Rated games use K = 32.',
    'Експортувати профіль':'Export profile', 'Імпортувати профіль':'Import profile', 'Скасувати':'Cancel', 'Зберегти зміни':'Save changes', 'ПУБЛІЧНИЙ ПРОФІЛЬ CHESS.COM':'PUBLIC CHESS.COM PROFILE', 'Встав посилання на сторінку гравця або його нік. Пароль не потрібен.':'Paste a player profile link or username. No password is needed.', 'Знайти':'Find', 'Імпортуються нік, аватар, країна та обраний рейтинг. Опис і банер залишаються без змін. Дані беруться з відкритого PubAPI; цей проєкт не пов’язаний із Chess.com.':'Username, avatar, country and selected rating are imported. Your description and banner remain unchanged. Data comes from the public PubAPI; this project is not affiliated with Chess.com.', 'Рейтинг для імпорту':'Rating to import', 'Імпортувати в профіль':'Import to profile', 'Профіль ↗':'Profile ↗', 'ПОЛЯ FEN':'FEN FIELDS', 'Завантаження…':'Importing…', 'Пошук…':'Searching…', 'Назву мови не знайдено.':'No language found.', 'Мову не знайдено.':'No language found.', 'Не вдалося прочитати файл профілю.':'Could not read the profile file.', 'Для цього профілю Chess.com не опублікував рейтингів.':'Chess.com has not published ratings for this profile.', 'Для цього режиму Chess.com не опублікував рейтинг.':'Chess.com has not published a rating for this time control.', 'Встав посилання або нік Chess.com.':'Paste a Chess.com profile link or username.', 'Імпортовано':'Imported',
    'Показати найкращий хід':'Show best move', 'Завантажити на дошку':'Load on board', 'Завантажити позицію':'Load position', 'Оберіть фігуру':'Choose a piece',
    'Мережа лише для імпорту':'Network only for imports', 'Локальний суперник':'Local opponent', 'Хід білих':'White to move', 'Хід чорних':'Black to move', 'Білі':'White', 'Чорні':'Black',
    'Початківець':'Beginner', 'Легкий':'Easy', 'Середній':'Intermediate', 'Сильний':'Strong', 'Майстер':'Master', 'Комп’ютер':'Computer',
    'Опис профілю ще не додано.':'No profile description yet.', 'Немає легальних ходів.':'No legal moves.', 'Партію завантажено.':'Game loaded.', 'Профіль збережено на цьому пристрої.':'Profile saved on this device.',
    'Резервну копію профілю створено.':'Profile backup created.', 'Профіль, рейтинг та статистику відновлено.':'Profile, rating and statistics restored.', 'Час вичерпано.':'Time is up.',
    'Шах!':'Check!', 'Мат!':'Checkmate!', 'Нічия':'Draw', 'Перетворення пішака':'Pawn promotion', 'На яку фігуру перетворити пішака?':'Choose a piece for the pawn promotion.',
    'Ферзь':'Queen', 'Тура':'Rook', 'Слон':'Bishop', 'Кінь':'Knight', 'Пішак':'Pawn', 'Король':'King',
    'Партія готова до початку':'Ready to play', 'Ваш хід або хід білих':'Your move or White to move', 'Король під шахом — потрібно усунути загрозу':'The king is in check — remove the threat', 'Розрахунок ходу на цьому комп’ютері':'Calculating a move on this computer',
    'Вкажіть ім’я суперника.':'Enter an opponent name.', 'Суперника збережено.':'Opponent saved.', 'Нову партію розпочато.':'New game started.',
    'Країну не вказано':'Country not set', 'Позицію FEN завантажено.':'FEN position loaded.', 'Навчальну позицію завантажено на дошку.':'Study position loaded on the board.',
    'Рейтинг':'Rating', 'зіграно':'played', 'Поразки':'Losses', 'Нічиї':'Draws', 'Дебюти з’являться після завершення першої рейтингової партії.':'Opening statistics will appear after your first rated game.',
    'Показати FEN':'Show FEN', 'Налаштування суперника':'Opponent settings', 'Зберегти суперника':'Save opponent', 'Агресивний':'Aggressive', 'Захисний':'Defensive', 'Збалансований':'Balanced',
    'ПОЛЯ FEN':'FEN FIELDS', 'ГЛИБИНА ПОШУКУ':'SEARCH DEPTH', 'ВИПАДКОВІСТЬ':'RANDOMNESS', 'СТИЛЬ':'STYLE', 'СХИЛЬНІСТЬ ДО ЖЕРТВ':'SACRIFICE TENDENCY',
    'Кожний хід':'Each move', 'Рівень':'Level', 'Партію розпочато. Хід білих.':'Game started. White to move.',
  };

  Object.assign(EN, {
   "Гравець": "Player",
   "Шахи": "Chess",
   "Шахи не мають одного відомого автора. Їхнім найдавнішим чітко впізнаваним попередником вважають чатурангу — гру, що існувала в Індії приблизно у VI столітті. Через Персію та арабомовний світ вона поширилася на захід, а правила змінювалися разом із культурою й способом гри.": "Chess has no single known inventor. Its earliest clearly recognisable ancestor is chaturanga, a game played in India around the sixth century. It travelled west through Persia and the Arabic-speaking world, and its rules changed with the cultures that played it.",
   "Наприкінці XV століття в Європі ферзь і слон отримали значно більшу свободу пересування. Партії стали динамічнішими, а сучасний вигляд шахів поступово закріпився. У XIX столітті почали проводити міжнародні турніри: лондонське змагання 1851 року стало одним із перших великих турнірів такого типу. У 1886 році матч Вільгельма Стейніца та Йоганнеса Цукерторта визначив першого офіційного чемпіона світу.": "In late fifteenth-century Europe the queen and bishop gained far greater range. Games became livelier and modern chess gradually took shape. International tournaments appeared in the nineteenth century, London 1851 being one of the first great ones. In 1886 the match between Wilhelm Steinitz and Johannes Zukertort produced the first official world champion.",
   "↕ Перевернути дошку": "↕ Flip board",
   "Обери фігуру, потім поле для ходу": "Choose a piece, then a square",
   "ПОТОЧНИЙ СУПЕРНИК": "CURRENT OPPONENT",
   "Статті": "Articles",
   "Відомі партії": "Famous games",
   "Книжкові нотатки": "Book notes",
   "Статті написані для цього проєкту; книжкові нотатки — перекази ідей, не дослівні уривки. У читальному залі — повні тексти із суспільного надбання. Зовнішні задачі відкривають Lichess і потребують інтернету; сама шахова програма працює офлайн.": "The articles were written for this project; the book notes are summaries of ideas, not quotations. The reading room holds complete public-domain texts. External puzzles open on Lichess and need the internet; the app itself works offline.",
   "Статті написані для цього проєкту; книжкові нотатки — перекази ідей, не дослівні уривки. Зовнішні задачі відкривають Lichess і потребують інтернету; сама шахова програма працює офлайн.": "The articles were written for this project; the book notes are summaries of ideas, not quotations. External puzzles open on Lichess and need the internet; the app itself works offline.",
   "ОСОБИСТИЙ ПРОГРЕС · 03": "PERSONAL PROGRESS · 03",
   "Рейтинг і результати зіграних партій.": "Rating and results of your games.",
   "Оновити дані": "Refresh",
   "ДИНАМІКА РЕЙТИНГУ": "RATING OVER TIME",
   "ЧАСТІ ДЕБЮТИ": "FREQUENT OPENINGS",
   "Перші ходи": "First moves",
   "НАЛАШТУВАННЯ": "SETTINGS",
   "Параметри": "Options",
   "Шахи — головна": "Chess — home",
   "Головна навігація": "Main navigation",
   "Замкнений обхід коня всіма 64 клітинками": "A closed knight's tour of all 64 squares",
   "Кінь на шаховій дошці": "A knight on the chessboard",
   "Шахова дошка": "Chessboard",
   "Розділи бібліотеки": "Library sections",
   "Зміст бібліотеки": "Library contents",
   "Закрити": "Close",
   "Схематична шахова позиція": "Chess diagram",
   "КЛАСИЧНІ ПІДРУЧНИКИ": "CLASSIC TEXTBOOKS",
   "Мат простими фігурами": "Mating with few pieces",
   "Пішакове закінчення: король попереду": "Pawn endings: the king goes first",
   "Дебют: розвиток і центр": "The opening: development and centre",
   "Опозиція королів": "Opposition of the kings",
   "Не витрачай дебютні темпи": "Do not waste opening tempi",
   "Пішакова структура пам’ятає ходи": "Pawn structure remembers every move",
   "Центр як вузол для фігур": "The centre as a hub for pieces",
   "Відкриті вертикалі для тур": "Open files for rooks",
   "Розділ I · Simple Mates": "Chapter I · Simple Mates",
   "СЕНС РОЗДІЛУ": "WHAT THE CHAPTER SAYS",
   "У завершенні «король і тура проти короля» важливо не гнатися за шахами навмання. Власний король допомагає відрізати суперникові ряди й поступово звужує йому простір. Та сама логіка працює і в маті двома слонами: король має брати участь у фінальній операції.": "With king and rook against king, do not chase random checks. Your own king helps cut the enemy off and steadily shrinks its space. The same logic applies to mating with two bishops: the king must take part.",
   "ЩО ЗАПАМ’ЯТАТИ": "WHAT TO REMEMBER",
   "Спочатку обмежуй король суперника, потім підводь свого короля та завершуй мат.": "First restrict the enemy king, then bring up yours and finish.",
   "Спочатку обмежуй короля суперника, потім підводь свого короля та завершуй мат.": "First restrict the enemy king, then bring up your own and finish.",
   "Читати Chess Fundamentals": "Read Chess Fundamentals",
   "Переказ за розділом про прості мати; це не дослівна цитата.": "Summary of the chapter on simple mates; not a quotation.",
   "Відкрити оригінал ↗": "Open the original ↗",
   "Розділ I · Pawn Promotion": "Chapter I · Pawn Promotion",
   "У багатьох пішакових закінченнях вирішальне значення має розташування короля. Якщо король стоїть перед власним пішаком і має простір для просування, шанси на перетворення значно кращі. Не поспішай штовхати пішака: спершу активуй короля, якщо це не ставить пішака під удар.": "In many pawn endings the king's position decides. A king in front of its pawn with room to advance greatly improves the chance of promotion. Do not rush the pawn: activate the king first, if that does not leave the pawn hanging.",
   "Порівнюй не лише відстань пішака до останньої горизонталі, а й те, хто контролює ключові поля.": "Compare not only the pawn's distance to the last rank but also who controls the key squares.",
   "Переказ за розділом про перетворення пішака.": "Summary of the chapter on pawn promotion.",
   "Розділи I · General Strategy / Control of the Centre": "Chapter I · General Strategy / Control of the Centre",
   "Перші ходи мають допомагати фігурам увійти в гру. Контроль центральних полів дає фігурам більше маршрутів і дозволяє швидше перекидати сили з одного флангу на інший. Захоплення центру не означає, що кожну центральну пішака треба будь-що утримувати: важливі також розвиток і безпека короля.": "The first moves should bring pieces into play. Control of the centre gives them more routes and lets forces switch wings faster. It does not mean every centre pawn must be held at all costs: development and king safety matter too.",
   "Розвивай легкі фігури, борись за центр і не витрачай темпи на повторні ходи без причини.": "Develop minor pieces, fight for the centre and do not repeat moves without reason.",
   "ПОВ’ЯЗАНА ПОЗИЦІЯ": "RELATED POSITION",
   "Початкова позиція": "Starting position",
   "Типові початки: 1. e4 або 1. d4": "Usual first moves: 1. e4 or 1. d4",
   "Переказ за розділами про дебют і контроль центру.": "Summary of the chapters on the opening and the centre.",
   "Розділ II · The Opposition": "Chapter II · The Opposition",
   "Коли на дошці залишилися королі й пішаки, їхнє взаємне розташування визначає, хто зможе пройти вперед. У найпростішій прямій опозиції королі стоять один навпроти одного, між ними одне поле. Темп ходу важить не менше за саму геометрію позиції.": "With only kings and pawns left, the kings' relative placement decides who can advance. In direct opposition the kings face each other with one square between. Whose turn it is matters as much as the geometry.",
   "Перш ніж рухати пішака, перевір, чи не віддаєш суперникові опозицію.": "Before moving a pawn, check that you are not giving away the opposition.",
   "Переказ за розділом про опозицію.": "Summary of the chapter on the opposition.",
   "Початкові розділи про дебют": "Opening chapters",
   "Кожен зайвий рух уже розвиненою фігурою дає супернику час вивести власні сили. У дебюті зазвичай вигідніше розвивати нову фігуру, створювати загрозу або боротися за центр, ніж пересувати ту саму фігуру без конкретної потреби.": "Every needless move of a developed piece gives the opponent time to develop. In the opening it is usually better to bring out a new piece, make a threat or fight for the centre.",
   "Перед повторним ходом фігурою запитай себе: що я отримую за витрачений темп?": "Before moving a piece again ask: what do I get for the tempo?",
   "Читати Chess Strategy": "Read Chess Strategy",
   "Переказ початкових принципів Едварда Ласкера.": "Summary of Edward Lasker's opening principles.",
   "Розділ про пішакову структуру": "Chapter on pawn structure",
   "Фігура може змінити позицію й повернутися, а пішак назад не ходить. Тому перед просуванням пішака варто оцінити, які поля послабляться, які лінії відкриються і чи не залишаться позаду слабкі пішаки. Пішакова структура часто зберігає свій вплив до ендшпілю.": "A piece can move and return; a pawn cannot go back. Before advancing one, judge which squares weaken, which lines open and whether weak pawns are left behind. The structure often matters right into the endgame.",
   "Не просувай пішака лише тому, що поле попереду вільне: спершу перевір наслідки для всієї структури.": "Do not push a pawn just because the square is free: check the effect on the whole structure.",
   "Переказ думок із розділу про структуру пішаків.": "Summary of ideas from the chapter on pawn structure.",
   "Розділ про центр і пішакову побудову": "Chapter on the centre and pawn formation",
   "Фігура в центрі зазвичай має більше доступних полів, ніж така сама фігура на краю. З центральної позиції простіше підтримати атаку на різних ділянках дошки. Пішакова побудова має допомагати фігурам, а не перекривати їм маршрути.": "A central piece usually reaches more squares than the same piece on the edge, and can support play anywhere. The pawn formation should help the pieces, not block them.",
   "Оцінюй центральний контроль за активністю фігур і доступом до важливих полів, а не лише за кількістю пішаків у центрі.": "Judge central control by piece activity and access to key squares, not just by counting pawns.",
   "Розвинені фігури": "Developed pieces",
   "Переказ розділу про центр.": "Summary of the chapter on the centre.",
   "Розділ про відкриті лінії": "Chapter on open lines",
   "Коли пішаки зникають із вертикалі, тура отримує простір для активної гри. Іноді розмін центрального пішака корисний не через матеріал, а тому, що відкриває лінію для тури. Розташування тури за власним прохідним пішаком також може підтримувати його просування.": "When pawns leave a file, a rook gains room. Sometimes trading a centre pawn helps because it opens a line. A rook behind its own passed pawn also supports its advance.",
   "Після розміну пішаків одразу перевір, яка сторона першою займе відкриту вертикаль.": "After a pawn exchange, see at once which side takes the open file first.",
   "Переказ прикладів про активність тур на відкритих вертикалях.": "Summary of examples of rook activity on open files.",
   "СХЕМИ НА ДОШЦІ": "DIAGRAMS",
   "Контроль центру": "Central control",
   "Відкрита гра": "Open game",
   "Король у безпеці": "A safe king",
   "Коротка рокіровка": "Short castling",
   "Загроза на f7": "The threat on f7",
   "Пильність у дебюті": "Alertness in the opening",
   "ПОЗИЦІЇ ДЛЯ РОЗБОРУ": "POSITIONS TO STUDY",
   "Дивись на дошку, а не на відповідь": "Look at the board, not the answer",
   "Це навчальні схеми. Можна перенести будь-яку позицію в основну дошку та продовжити аналіз ходами.": "These are study diagrams. Load any of them on the main board and keep analysing.",
   "Почни з центральних пішаків і розвитку легких фігур. На схемі показано стартову розстановку перед першим ходом.": "Start with centre pawns and minor pieces. The diagram shows the set-up before move one.",
   "Білі та чорні вивели коней і слонів. Обидві сторони мають центральні пішаки; наступне рішення вже залежить від конкретного плану.": "Both sides have developed knights and bishops and hold a centre pawn; the next decision depends on the plan.",
   "Білі вже рокірувалися: король перемістився до кута, а тура вийшла ближче до центру. Сама рокіровка не завершує дебют, але допомагає узгодити фігури.": "White has castled: the king is near the corner and the rook nearer the centre. Castling does not end the opening but helps coordinate pieces.",
   "Ранній вихід ферзя створює загрозу на f7. Це не означає, що така атака завжди працює: захист чорних може розвинути фігури з темпом на ферзя.": "An early queen move threatens f7. The attack does not always work: Black can develop with tempo against the queen.",
   "ТЕМИ ЗАДАЧ": "PUZZLE THEMES",
   "добірок із різними мотивами": "sets with different motifs",
   "Усі теми на Lichess ↗": "All themes on Lichess ↗",
   "Lichess має великі відкриті набори задач із дебютів, тактики, матів та ендшпілю.": "Lichess offers large open puzzle sets on openings, tactics, mates and endgames.",
   "БАНК ТАКТИЧНИХ ПРИКЛАДІВ": "TACTICAL EXAMPLES",
   "Обери мотив і переглядай позиції": "Pick a motif and browse positions",
   "Кожна картка відкриває добірку вправ за конкретною темою. Лічильники знято 11.12.2026; на сайті вони змінюються.": "Each card opens exercises on one theme. Counts were taken on 11 December 2026 and change on the site.",
   "Вилка": "Fork",
   "Одна фігура одночасно атакує дві або більше цілей.": "One piece attacks two or more targets.",
   "Переглянути приклади ↗": "View examples ↗",
   "Зв’язка": "Pin",
   "Фігура обмежена, бо її відхід відкриває атаку на важливішу ціль.": "A piece is restricted because moving it exposes something more valuable.",
   "Відкритий напад": "Discovered attack",
   "Відійди фігурою й відкрий лінію іншої фігури.": "Move one piece and open the line of another.",
   "Подвійний шах": "Double check",
   "Королю одночасно оголошують шах дві фігури.": "Two pieces give check at once.",
   "Жертва": "Sacrifice",
   "Матеріал віддається за атаку, темп або вирішальну перевагу.": "Material is given for attack, tempo or a decisive edge.",
   "Наскрізний удар": "Skewer",
   "Відступ важливої фігури відкриває ціль позаду неї.": "The valuable piece steps away and exposes the one behind.",
   "Відволікання": "Deflection",
   "Змусь захисника залишити поле або функцію, яку він виконує.": "Force a defender off its duty.",
   "Проміжний хід": "Intermezzo",
   "Замість очікуваного розміну встав сильну проміжну загрозу.": "Insert a strong threat before the expected exchange.",
   "← Назад": "← Previous",
   "Далі →": "Next →",
   "Цугцванг": "Zugzwang",
   "Будь-який доступний хід погіршує становище гравця.": "Every available move makes things worse.",
   "Мат в один хід": "Mate in one",
   "Знайди негайний мат у поточній позиції.": "Find the immediate mate.",
   "Мат у два ходи": "Mate in two",
   "Побудуй коротку форсовану матову послідовність.": "Build a short forced mating sequence.",
   "Мат у три ходи": "Mate in three",
   "Побач кілька відповідей суперника й точний фінал.": "See the replies and the exact finish.",
   "Мат на останній горизонталі": "Back-rank mate",
   "Король затиснутий власними фігурами на першій або восьмій горизонталі.": "The king is hemmed in on the back rank by its own pieces.",
   "Задушений мат": "Smothered mate",
   "Кінь ставить мат королю, якому заважають власні фігури.": "A knight mates a king boxed in by its own pieces.",
   "Атака на короля": "Attack on the king",
   "Зосередь сили на королівському фланзі.": "Concentrate forces on the kingside.",
   "Захисний хід": "Defensive move",
   "Знайди єдиний або найточніший спосіб втримати позицію.": "Find the only or most accurate way to hold.",
   "Перетворення пішака": "Pawn promotion",
   "Проведи пішака до останньої горизонталі та обери фігуру.": "Take a pawn to the last rank and choose a piece.",
   "Перетворення не на ферзя": "Underpromotion",
   "Іноді тура, слон або кінь кращі за автоматичний вибір ферзя.": "Sometimes a rook, bishop or knight beats the automatic queen.",
   "Рокірування": "Castling",
   "Позиції, де право на рокірування впливає на тактику.": "Positions where castling rights affect the tactics.",
   "Взяття на проході": "En passant",
   "Використай спеціальне правило пішака вчасно.": "Use the special pawn rule in time.",
   "Дебютні тактики": "Opening tactics",
   "Тактичні удари на початку партії.": "Tactical blows early in the game.",
   "Мітельшпіль": "Middlegame",
   "Тактичні можливості в середині партії.": "Tactical chances in mid-game.",
   "Ендшпіль": "Endgame",
   "Точність короля, пішаків і фігур у завершенні.": "Accuracy of king, pawns and pieces at the finish.",
   "Партії майстрів": "Master games",
   "Позиції з партій титулованих шахістів.": "Positions from titled players' games.",
   "Іспанська партія": "Ruy Lopez",
   "Позиційні й тактичні ідеї одного з класичних дебютів.": "Positional and tactical ideas of a classic opening.",
   "Сицилійський захист": "Sicilian Defence",
   "Приклади з динамічної відповіді 1...c5 на 1.e4.": "Examples from the dynamic reply 1...c5 to 1.e4.",
   "ПАРТІЇ КАПАБЛАНКИ": "CAPABLANCA'S GAMES",
   "анотованих партій у книжці": "annotated games in the book",
   "Список відтворює зміст другої частини Chess Fundamentals.": "The list follows the contents of part two of Chess Fundamentals.",
   "Відкрити книжку ↗": "Open the book ↗",
   "Відкрити книжку": "Open the book",
   "ПОКАЗОВІ ПАРТІЇ · 1921": "ILLUSTRATIVE GAMES · 1921",
   "Партії з Chess Fundamentals": "Games from Chess Fundamentals",
   "Капабланка додав до підручника 14 партій з власної практики. Тут — назви з його змісту та перехід до повного оригінального тексту.": "Capablanca added 14 of his own games to the textbook. Here are the titles from its contents and a link to the full original.",
   "Ферзевий гамбіт · Матч, 1909": "Queen's Gambit · Match, 1909",
   "Ф. Маршалл — Х. Р. Капабланка": "F. Marshall — J. R. Capablanca",
   "Ферзевий гамбіт · Сан-Себастьян, 1911": "Queen's Gambit · San Sebastian, 1911",
   "А. Рубінштейн — Х. Р. Капабланка": "A. Rubinstein — J. R. Capablanca",
   "Неправильний захист · Гавана, 1913": "Irregular Defence · Havana, 1913",
   "Д. Яновський — Х. Р. Капабланка": "D. Janowski — J. R. Capablanca",
   "Французький захист · Санкт-Петербург, 1913": "French Defence · St Petersburg, 1913",
   "Х. Р. Капабланка — Е. Сноско-Боровський": "J. R. Capablanca — E. Znosko-Borovsky",
   "Іспанська партія · Санкт-Петербург, 1914": "Ruy Lopez · St Petersburg, 1914",
   "Е. Ласкер — Х. Р. Капабланка": "Em. Lasker — J. R. Capablanca",
   "Французький захист · Меморіал Райса, 1916": "French Defence · Rice Memorial, 1916",
   "О. Чаєс — Х. Р. Капабланка": "O. Chajes — J. R. Capablanca",
   "Іспанська партія · Сан-Себастьян, 1911": "Ruy Lopez · San Sebastian, 1911",
   "Х. Р. Капабланка — А. Берн": "J. R. Capablanca — A. Burn",
   "Центральний дебют · Берлін, 1913": "Centre Game · Berlin, 1913",
   "Й. Мізес — Х. Р. Капабланка": "J. Mieses — J. R. Capablanca",
   "Ферзевий гамбіт · Берлін, 1913": "Queen's Gambit · Berlin, 1913",
   "Х. Р. Капабланка — Р. Тайхман": "J. R. Capablanca — R. Teichmann",
   "Захист Петрова · Санкт-Петербург, 1914": "Petroff Defence · St Petersburg, 1914",
   "Х. Р. Капабланка — Ф. Маршалл": "J. R. Capablanca — F. Marshall",
   "Х. Р. Капабланка — Д. Яновський": "J. R. Capablanca — D. Janowski",
   "Французький захист · Нью-Йорк, 1918": "French Defence · New York, 1918",
   "Іспанська партія · Нью-Йорк, 1918": "Ruy Lopez · New York, 1918",
   "Дж. Моррісон — Х. Р. Капабланка": "J. Morrison — J. R. Capablanca",
   "Ферзевий гамбіт · Нью-Йорк, 1918": "Queen's Gambit · New York, 1918",
   "Резервна копія містить рейтинг, історію, опис, країну, медіа, тему, статистику та власних суперників. Імпорт замінює поточні дані профілю.": "The backup holds rating, history, description, country, media, theme, statistics and custom opponents. Importing replaces the current profile data.",
   "НАЛАШТУВАННЯ СУПЕРНИКА": "OPPONENT SETTINGS",
   "ІМ’Я СУПЕРНИКА": "OPPONENT NAME",
   "АВАТАР": "AVATAR",
   "СТИЛЬ ГРИ": "PLAYING STYLE",
   "Атакувальний": "Attacking",
   "ГЛИБИНА ПОШУКУ:": "SEARCH DEPTH:",
   "ВИПАДКОВІСТЬ:": "RANDOMNESS:",
   "ОРІЄНТОВНИЙ РЕЙТИНГ": "APPROXIMATE RATING",
   "Іноді віддавати фігуру за атаку": "Sometimes sacrifice a piece to attack",
   "Введення імені ZERO відкриває прихованого суперника. Він використовує Stockfish на глибині 20, якщо виконуваний файл додано до папки engines.": "Entering the name ZERO reveals a hidden opponent. It uses Stockfish at depth 20 if the executable is placed in the engines folder.",
   "Наприклад, Тактик": "For example, Tactician",
   "Поточна позиція": "Current position",
   "Можна скопіювати позицію або завантажити інший коректний FEN.": "Copy the position or load another valid FEN.",
   "Копіювати": "Copy",
   "Аватар профілю": "Profile avatar",
   "Кіт-майстер": "Cat Master",
   "Партія без зміни рейтингу": "Unrated game",
   "Партію завершено": "Game over",
   "Комп’ютер аналізує позицію": "The computer is analysing",
   "Особливий вигляд активовано": "Special look enabled",
   "Абсолютний суперник": "Ultimate opponent",
   "Таємний суперник": "Secret opponent",
   "Власний профіль": "Custom profile",
   "Початковий рівень": "Beginner level",
   "Спокійна гра": "Relaxed play",
   "Суперник для практики": "Practice opponent",
   "Потребує плану": "Needs a plan",
   "Найвищий вбудований рівень": "Strongest built-in level",
   "Білі перемогли. Мат.": "White won. Checkmate.",
   "Чорні перемогли. Мат.": "Black won. Checkmate.",
   "Нічия. Пат.": "Draw. Stalemate.",
   "Нічия. Правило 50 ходів.": "Draw. Fifty-move rule.",
   "Нічия. Трикратне повторення позиції.": "Draw. Threefold repetition.",
   "Нічия. Недостатньо матеріалу для мату.": "Draw. Insufficient mating material.",
   "Мат": "Checkmate",
   "Пат": "Stalemate",
   "Правило 50 ходів": "Fifty-move rule",
   "Трикратне повторення позиції": "Threefold repetition",
   "Недостатньо матеріалу для мату": "Insufficient mating material",
   "Шах! · хід білих": "Check! · White to move",
   "Шах! · хід чорних": "Check! · Black to move",
   "Мяу. Центр тепер мій.": "Meow. The centre is mine now.",
   "Мяу. Неонова дошка відкрита.": "Meow. The neon board is unlocked.",
   "Час вичерпано. Перемогу зараховано супернику.": "Time is up. The opponent wins.",
   "Час вичерпано. Нічия: у суперника лише король.": "Time is up. Draw: the opponent has only a king.",
   "Цей хід нелегальний.": "That move is illegal.",
   "Зараз хід недоступний.": "You cannot move right now.",
   "Зараз хід комп’ютера.": "It is the computer's turn.",
   "У режимі комп’ютер проти комп’ютера людина не ходить.": "You cannot move in computer vs computer mode.",
   "Такого уроку немає.": "No such lesson.",
   "Спочатку пройди попередній урок.": "Finish the previous lesson first.",
   "Суперник ZERO активований.": "Opponent ZERO activated.",
   "Кіт-майстер уже доступний.": "Cat Master is already available.",
   "Невідомий формат файлу партії.": "Unknown game file format.",
   "Файл партії пошкоджений.": "The game file is damaged.",
   "Контрольний FEN не збігається з історією ходів.": "The check FEN does not match the move history.",
   "Такого суперника немає у списку.": "That opponent is not in the list.",
   "Невідомий режим гри.": "Unknown game mode.",
   "Запит завеликий. Перевірте розмір зображення або відео.": "Request too large. Check the image or video size.",
   "Це не файл профілю шахів.": "This is not a chess profile file.",
   "Версія файлу профілю не підтримується.": "Unsupported profile file version.",
   "У файлі немає даних гравця.": "The file has no player data.",
   "Код країни має бути дволітерним.": "The country code must have two letters.",
   "Медіафайл завеликий.": "The media file is too large.",
   "Формат медіафайлу не підтримується.": "Unsupported media format.",
   "Профіль Chess.com не знайдено або він недоступний.": "Chess.com profile not found or unavailable.",
   "Chess.com тимчасово обмежив запити. Спробуйте трохи пізніше.": "Chess.com is rate limiting. Try again later.",
   "Chess.com відхилив запит до PubAPI. Спробуйте пізніше.": "Chess.com rejected the request. Try again later.",
   "Не вдалося з’єднатися з Chess.com. Перевірте інтернет.": "Could not reach Chess.com. Check your connection.",
   "Chess.com не відповів вчасно.": "Chess.com did not answer in time.",
   "Chess.com повернув некоректні дані профілю.": "Chess.com returned invalid profile data.",
   "Вставте посилання на профіль або нік Chess.com.": "Paste a Chess.com profile link or username.",
   "Файл має бути меншим за 4 МБ.": "The file must be under 4 MB.",
   "Підтримуються PNG, JPG, WebP, GIF, MP4 та WebM.": "PNG, JPG, WebP, GIF, MP4 and WebM are supported.",
   "Не вдалося прочитати файл.": "Could not read the file.",
   "Для банера обери зображення або GIF.": "Choose an image or GIF for the banner.",
   "Помилка локального сервера.": "Local server error.",
   "FEN скопійовано.": "FEN copied.",
   "Секрет відкрито: неонова дошка та Кіт-майстер.": "Secret unlocked: neon board and Cat Master.",
   "Налагодження": "Debug",
   "Резервна копія": "Backup",
   "Дебюти з’являться після завершення першої рейтингової партії.": "Openings appear after your first rated game.",
   "Поки немає записів рейтингу. Після першої завершеної партії тут з’явиться історія Elo.": "No rating history yet. It appears after your first finished game.",
   "Історія рейтингу з’явиться після першої завершеної партії.": "Rating history appears after your first finished game.",
   "За цим запитом нічого не знайдено.": "Nothing matches this search.",
   "Оберіть книжкову нотатку в змісті.": "Choose a note from the contents.",
   "За цим запитом позицій немає.": "No positions match.",
   "За цим запитом тем не знайдено.": "No themes match.",
   "За цим запитом партій немає.": "No games match.",
   "Французький захист": "French Defence",
   "Захист Каро — Канн": "Caro-Kann Defence",
   "Скандинавський захист": "Scandinavian Defence",
   "Захист Алехіна": "Alekhine's Defence",
   "Італійська партія": "Italian Game",
   "Дебют двох коней / захист Петрова": "Two Knights / Petrov",
   "Ферзевий гамбіт": "Queen's Gambit",
   "Староіндійський захист": "King's Indian Defence",
   "Індійський захист": "Indian Defence",
   "Закритий дебют": "Closed game",
   "Дебют королівського пішака": "King's pawn opening",
   "Дебют ферзевого пішака": "Queen's pawn opening",
   "Інший дебют": "Other opening"
  });

  const attrOriginals = new WeakMap();
  const textOriginals = new WeakMap();
  let language = 'uk';

  function translateValue(value) {
    if (language !== 'en') return value;
    if (Object.prototype.hasOwnProperty.call(EN, value)) return EN[value];
    let result = value;
    result = result.replace(/^Білі · /, 'White · ').replace(/^Чорні · /, 'Black · ');
    result = result.replace(/^Комп’ютер · /, 'Computer · ').replace(/^Рівень /, 'Level ');
    result = result.replace(/ Elo$/, ' Elo');
    result = result.replace(/^Сторінка (\d+) з (\d+) · (\d+) тем$/, 'Page $1 of $2 · $3 topics');
    result = result.replace(/^1 (ходів|хід)$/, '1 move').replace(/^([0-9]+) ходів$/, '$1 moves').replace(/^([0-9]+) ходи$/, '$1 moves');
    result = result.replace(/^Тему «(.+)» застосовано\.$/, (_, name) => `Theme "${EN[name] || name}" applied.`);
    result = result.replace(/^([0-9]+) партій$/, '$1 games');
    result = result
      .replace(/^([\d\s]+) задач$/, '$1 puzzles')
      .replace(/^([\d.]+)% від партій$/, '$1% of games')
      .replace(/^([\d.]+) півходу в середньому$/, '$1 plies on average')
      .replace(/^Сторінка (\d+) з (\d+) · (\d+) тем$/, 'Page $1 of $2 · $3 topics')
      .replace(/^(\d+) партій · /, '$1 games · ').replace('Країну не вказано', 'Country not set').replace(/ · Класична$/, ' · Classic')
      .replace(/ обмірковує хід…$/, ' is thinking…')
      .replace(/^Кіт-майстер: «(.*)»$/, (_, line) => `Cat Master: “${EN[line] || line}”`)
      .replace(/^ZERO · локальний резервний пошук$/, 'ZERO · local fallback search')
      .replace(/^ZERO · Stockfish, глибина 20$/, 'ZERO · Stockfish, depth 20')
      .replace(/^(.+) · (\d+) Elo$/, (_, label, elo) => `${EN[label] || label} · ${elo} Elo`)
      .replace(/^Найкращий хід: /, 'Best move: ').replace(/^Імпортовано /, 'Imported ')
      .replace(/^Глибина: (.+) · Вузли: (.+) · Оцінка: (.+)$/, 'Depth: $1 · Nodes: $2 · Score: $3')
      .replace(/^1 ходів$/, '1 move').replace(/^1 хід$/, '1 move').replace(/^(\d+) (хід|ходи)$/, '$1 moves')
      .replace(/^([a-h][1-8]), (Король|Ферзь|Тура|Слон|Кінь|Пішак)$/, (_, square, piece) => `${square}, ${EN[piece]}`);
    return result;
  }

  function visitText(root) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        const parent = node.parentElement;
        if (!parent || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(parent.tagName)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    let node;
    while ((node = walker.nextNode())) {
      if (!textOriginals.has(node)) textOriginals.set(node, node.nodeValue);
      const original = textOriginals.get(node);
      const leading = original.match(/^\s*/)?.[0] || '';
      const trailing = original.match(/\s*$/)?.[0] || '';
      const content = original.slice(leading.length, original.length - trailing.length || undefined);
      node.nodeValue = leading + translateValue(content) + trailing;
    }
  }

  function visitAttributes(root) {
    root.querySelectorAll?.('[placeholder], [title], [aria-label], [alt]').forEach(element => {
      for (const attr of ['placeholder', 'title', 'aria-label', 'alt']) {
        if (!element.hasAttribute(attr)) continue;
        let saved = attrOriginals.get(element);
        if (!saved) { saved = {}; attrOriginals.set(element, saved); }
        if (!(attr in saved)) saved[attr] = element.getAttribute(attr);
        element.setAttribute(attr, translateValue(saved[attr]));
      }
    });
    if (root.nodeType === Node.ELEMENT_NODE && root.matches?.('[placeholder], [title], [aria-label], [alt]')) {
      const element = root;
      let saved = attrOriginals.get(element);
      if (!saved) { saved = {}; attrOriginals.set(element, saved); }
      for (const attr of ['placeholder', 'title', 'aria-label', 'alt']) {
        if (!element.hasAttribute(attr)) continue;
        if (!(attr in saved)) saved[attr] = element.getAttribute(attr);
        element.setAttribute(attr, translateValue(saved[attr]));
      }
    }
  }

  function apply(nextLanguage) {
    language = nextLanguage === 'en' ? 'en' : 'uk';
    document.documentElement.lang = language;
    visitText(document.body);
    visitAttributes(document.body);
    const current = document.getElementById('language-current');
    if (current) current.textContent = language === 'en' ? 'English' : 'Українська';
  }

  const observer = new MutationObserver(records => {
    for (const record of records) {
      record.addedNodes.forEach(node => {
        if (node.nodeType === Node.TEXT_NODE) {
          const parent = node.parentElement;
          if (!parent || ['SCRIPT', 'STYLE'].includes(parent.tagName)) return;
          if (!textOriginals.has(node)) textOriginals.set(node, node.nodeValue);
          const original = textOriginals.get(node);
          const leading = original.match(/^\s*/)?.[0] || '';
          const trailing = original.match(/\s*$/)?.[0] || '';
          const content = original.slice(leading.length, original.length - trailing.length || undefined);
          node.nodeValue = leading + translateValue(content) + trailing;
        } else if (node.nodeType === Node.ELEMENT_NODE) {
          visitText(node);
          visitAttributes(node);
        }
      });
    }
  });
  observer.observe(document.body, {childList: true, subtree: true});

  window.APP_I18N = { apply, t: translateValue, get language() { return language; } };
})();
