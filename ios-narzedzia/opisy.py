# Opisy Slingshot do App Store – wszystkie języki. Limity Apple: podtytuł 30, słowa kluczowe 100, tekst promocyjny 170 znaków.
T = {}
def add(loc, sub, kw, promo, intro, bul, end):
    T[loc] = dict(subtitle=sub, keywords=kw, promo=promo, desc=intro + "\n\n" + "\n".join("• " + b for b in bul) + "\n\n" + end)
add("en-US", "Aim. Shoot. Oops!", "smash,destroy,physics,3d,aim,ball,break,satisfying,casual,offline,crash,wreck,relax,chain,catapult",
 "One slingshot, three balls and a room full of fragile things. Pull back, let go and watch the chain reaction!",
 """Pull back. Let go. Oops!

Grandma's kitchen, a museum, a pirate ship, a space station… every place is packed with things that are just begging to be broken. You have three balls and one slingshot. Cause as much damage as you can!

Think before you shoot: cut the rope and the chandelier crashes onto the table. Hit the right shelf and everything on it comes tumbling down. One good shot is worth more than three random ones.""",
 ["320 levels in 32 places, from a bakery to a haunted house", "Real 3D physics: glass shatters, shelves collapse, towers fall", "9 kinds of balls: bouncy, triple, heavy, bomb, magnet, lightning, tornado and even a chicken", "6 slingshots, the better ones with special powers", "Chain reactions that add up to a huge bill", "Free spin of the lucky wheel every day", "One-finger controls, perfect for a short break", "Play offline"],
 "How big a mess can you make with three balls?")
for l in ("en-GB", "en-AU", "en-CA"): T[l] = dict(T["en-US"])
add("pl", "Celuj. Strzelaj. Ups!", "proca,demolka,rozwałka,fizyka,3d,strzelanie,kulka,niszczenie,relaks,zręczność,offline,rozbijanie",
 "Jedna proca, trzy kulki i pokój pełen kruchych rzeczy. Naciągnij, puść i patrz na reakcję łańcuchową!",
 """Naciągnij. Puść. Ups!

Kuchnia babci, muzeum, statek piracki, stacja kosmiczna… Każde miejsce jest pełne rzeczy, które aż proszą się o rozbicie. Masz trzy kulki i jedną procę. Narób jak największych szkód!

Pomyśl, zanim strzelisz: przetnij linę, a żyrandol runie na stół. Traf w dobrą półkę, a spadnie wszystko, co na niej stoi. Jeden celny strzał jest wart więcej niż trzy na oślep.""",
 ["320 plansz w 32 miejscach, od cukierni po nawiedzony dom", "Prawdziwa fizyka 3D: szkło pęka, półki się walą, wieże się sypią", "9 rodzajów kulek: skacząca, potrójna, ciężka, bomba, magnes, błyskawica, tornado, a nawet kurczak", "6 proc, a ulepszone mają własne moce", "Reakcje łańcuchowe i coraz wyższy rachunek za szkody", "Codziennie darmowy obrót kołem fortuny", "Sterowanie jednym palcem, w sam raz na krótką przerwę", "Działa bez internetu"],
 "Jaki bałagan zrobisz trzema kulkami?")
add("de-DE", "Zielen. Schießen. Ups!", "schleuder,zerstören,physik,3d,zielen,kugel,kaputt,entspannung,offline,geschick,chaos,zwille,spiel",
 "Eine Schleuder, drei Kugeln und ein Raum voller zerbrechlicher Dinge. Zieh, lass los und genieße die Kettenreaktion!",
 """Ziehen. Loslassen. Ups!

Omas Küche, ein Museum, ein Piratenschiff, eine Raumstation … Überall stehen Dinge, die geradezu darum betteln, kaputtzugehen. Du hast drei Kugeln und eine Schleuder. Richte so viel Schaden an, wie du kannst!

Erst denken, dann schießen: Triff das Seil, und der Kronleuchter kracht auf den Tisch. Triff das richtige Regal, und alles stürzt herunter. Ein guter Schuss zählt mehr als drei zufällige.""",
 ["320 Level an 32 Orten, von der Bäckerei bis zum Spukhaus", "Echte 3D-Physik: Glas splittert, Regale brechen, Türme fallen", "9 Kugelarten: Gummi, Dreifach, Schwer, Bombe, Magnet, Blitz, Tornado und sogar ein Huhn", "6 Schleudern mit eigenen Kräften", "Kettenreaktionen treiben die Rechnung in die Höhe", "Jeden Tag eine Gratis-Drehung am Glücksrad", "Steuerung mit einem Finger, ideal für kurze Pausen", "Offline spielbar"],
 "Wie viel Chaos schaffst du mit drei Kugeln?")
add("fr-FR", "Vise. Tire. Oups !", "lance-pierre,détruire,physique,3d,viser,bille,casser,relaxant,casual,hors ligne,chaos,adresse,jeu",
 "Un lance-pierre, trois billes et une pièce pleine d'objets fragiles. Tire, relâche et savoure la réaction en chaîne !",
 """Tire. Relâche. Oups !

La cuisine de mamie, un musée, un bateau pirate, une station spatiale… Chaque lieu est rempli d'objets qui ne demandent qu'à être cassés. Tu as trois billes et un lance-pierre. Fais le plus de dégâts possible !

Réfléchis avant de tirer : coupe la corde et le lustre s'écrase sur la table. Touche la bonne étagère et tout dégringole. Un bon tir vaut mieux que trois au hasard.""",
 ["320 niveaux dans 32 lieux, de la pâtisserie à la maison hantée", "Vraie physique 3D : le verre éclate, les étagères cèdent, les tours tombent", "9 sortes de billes : rebondissante, triple, lourde, bombe, aimant, éclair, tornade et même un poulet", "6 lance-pierres aux pouvoirs différents", "Des réactions en chaîne qui font grimper la facture", "Un tour de roue gratuit chaque jour", "Se joue d'un seul doigt, idéal pour une pause", "Jouable hors ligne"],
 "Quel bazar sauras-tu mettre avec trois billes ?")
T["fr-CA"] = dict(T["fr-FR"])
add("es-ES", "Apunta. Dispara. ¡Ups!", "tirachinas,romper,destruir,física,3d,puntería,bola,relajante,sin conexión,caos,destrozo,juego",
 "Un tirachinas, tres bolas y una habitación llena de cosas frágiles. ¡Tira, suelta y mira la reacción en cadena!",
 """Tira. Suelta. ¡Ups!

La cocina de la abuela, un museo, un barco pirata, una estación espacial… Cada lugar está lleno de cosas que piden a gritos que las rompas. Tienes tres bolas y un tirachinas. ¡Causa todos los destrozos que puedas!

Piensa antes de disparar: corta la cuerda y la lámpara caerá sobre la mesa. Dale a la estantería adecuada y todo se vendrá abajo. Un buen tiro vale más que tres al azar.""",
 ["320 niveles en 32 lugares, de la pastelería a la casa encantada", "Física 3D real: el cristal estalla, las estanterías ceden, las torres caen", "9 tipos de bolas: saltarina, triple, pesada, bomba, imán, rayo, tornado y hasta un pollo", "6 tirachinas con poderes propios", "Reacciones en cadena que disparan la factura", "Un giro gratis de la ruleta cada día", "Se juega con un dedo, ideal para una pausa", "Juega sin conexión"],
 "¿Cuánto desastre puedes armar con tres bolas?")
T["es-MX"] = dict(T["es-ES"], keywords="resortera,romper,destruir,física,3d,puntería,bola,relajante,sin internet,caos,destrozo,juego", desc=T["es-ES"]["desc"].replace("un tirachinas", "una resortera").replace("6 tirachinas", "6 resorteras"), promo=T["es-ES"]["promo"].replace("Un tirachinas", "Una resortera"))
add("it", "Mira. Tira. Ops!", "fionda,distruggere,fisica,3d,mirare,pallina,rompere,rilassante,offline,caos,abilità,gioco",
 "Una fionda, tre palline e una stanza piena di cose fragili. Tira, lascia andare e goditi la reazione a catena!",
 """Tira. Lascia andare. Ops!

La cucina della nonna, un museo, una nave pirata, una stazione spaziale… Ogni luogo è pieno di oggetti che chiedono solo di essere rotti. Hai tre palline e una fionda. Fai più danni che puoi!

Pensa prima di tirare: taglia la corda e il lampadario si schianta sul tavolo. Colpisci la mensola giusta e viene giù tutto. Un buon tiro vale più di tre a caso.""",
 ["320 livelli in 32 luoghi, dalla pasticceria alla casa stregata", "Vera fisica 3D: il vetro va in pezzi, le mensole cedono, le torri cadono", "9 tipi di palline: rimbalzante, tripla, pesante, bomba, magnete, fulmine, tornado e persino un pollo", "6 fionde con poteri diversi", "Reazioni a catena che fanno salire il conto", "Un giro gratis della ruota ogni giorno", "Si gioca con un dito, perfetto per una pausa", "Gioca offline"],
 "Quanto disastro riesci a fare con tre palline?")
add("pt-BR", "Mire. Atire. Ops!", "estilingue,destruir,física,3d,mira,bola,quebrar,relaxante,offline,caos,bagunça,jogo,casual",
 "Um estilingue, três bolas e uma sala cheia de coisas frágeis. Puxe, solte e veja a reação em cadeia!",
 """Puxe. Solte. Ops!

A cozinha da vovó, um museu, um navio pirata, uma estação espacial… Cada lugar está cheio de coisas que pedem para ser quebradas. Você tem três bolas e um estilingue. Cause o maior estrago que puder!

Pense antes de atirar: corte a corda e o lustre despenca na mesa. Acerte a prateleira certa e tudo vem abaixo. Um bom tiro vale mais que três ao acaso.""",
 ["320 fases em 32 lugares, da confeitaria à casa mal-assombrada", "Física 3D de verdade: o vidro estilhaça, prateleiras cedem, torres caem", "9 tipos de bolas: saltitante, tripla, pesada, bomba, ímã, raio, tornado e até uma galinha", "6 estilingues com poderes próprios", "Reações em cadeia que aumentam a conta", "Um giro grátis da roleta por dia", "Controle com um dedo, perfeito para uma pausa", "Jogue offline"],
 "Que bagunça você faz com três bolas?")
add("pt-PT", "Aponta. Dispara. Ups!", "fisga,destruir,física,3d,pontaria,bola,partir,relaxante,offline,caos,confusão,jogo",
 "Uma fisga, três bolas e uma sala cheia de coisas frágeis. Puxa, larga e vê a reação em cadeia!",
 """Puxa. Larga. Ups!

A cozinha da avó, um museu, um navio pirata, uma estação espacial… Cada lugar está cheio de coisas que estão mesmo a pedir para serem partidas. Tens três bolas e uma fisga. Causa o maior estrago que conseguires!

Pensa antes de disparar: corta a corda e o candeeiro cai em cima da mesa. Acerta na prateleira certa e vem tudo abaixo. Um bom tiro vale mais do que três ao acaso.""",
 ["320 níveis em 32 lugares, da pastelaria à casa assombrada", "Física 3D a sério: o vidro estilhaça, as prateleiras cedem, as torres caem", "9 tipos de bolas: saltitona, tripla, pesada, bomba, íman, relâmpago, tornado e até uma galinha", "6 fisgas com poderes próprios", "Reações em cadeia que fazem subir a conta", "Uma volta grátis na roda da sorte todos os dias", "Joga-se com um dedo, ideal para uma pausa", "Joga offline"],
 "Que confusão consegues armar com três bolas?")
add("nl-NL", "Mik. Schiet. Oeps!", "katapult,slopen,kapot,fysica,3d,mikken,bal,ontspannen,offline,chaos,behendigheid,spel",
 "Eén katapult, drie ballen en een kamer vol breekbare spullen. Trek, laat los en geniet van de kettingreactie!",
 """Trek. Laat los. Oeps!

Oma's keuken, een museum, een piratenschip, een ruimtestation… Elke plek staat vol spullen die erom vragen kapot te gaan. Je hebt drie ballen en één katapult. Richt zoveel mogelijk schade aan!

Denk na voor je schiet: raak het touw en de kroonluchter klettert op tafel. Raak de juiste plank en alles komt naar beneden. Eén goed schot is meer waard dan drie willekeurige.""",
 ["320 levels op 32 plekken, van bakkerij tot spookhuis", "Echte 3D-fysica: glas versplintert, planken breken, torens vallen", "9 soorten ballen: stuiterend, drievoudig, zwaar, bom, magneet, bliksem, tornado en zelfs een kip", "6 katapulten met eigen krachten", "Kettingreacties die de rekening laten oplopen", "Elke dag een gratis draai aan het rad", "Speel met één vinger, ideaal voor een korte pauze", "Offline te spelen"],
 "Hoeveel rommel maak jij met drie ballen?")
add("tr", "Nişan al. Fırlat. Hop!", "sapan,kırma,yıkım,fizik,3d,nişan,top,rahatlatıcı,çevrimdışı,kaos,parçala,oyun",
 "Bir sapan, üç top ve kırılacak eşyalarla dolu bir oda. Çek, bırak ve zincirleme reaksiyonu izle!",
 """Çek. Bırak. Hop!

Büyükannenin mutfağı, bir müze, korsan gemisi, uzay istasyonu… Her yer kırılmayı bekleyen eşyalarla dolu. Üç topun ve bir sapanın var. Verebildiğin kadar zarar ver!

Atmadan önce düşün: ipi kes, avize masaya çakılsın. Doğru rafı vur, üstündeki her şey insin. İyi bir atış, rastgele üç atıştan değerlidir.""",
 ["Pastaneden perili eve 32 mekânda 320 bölüm", "Gerçek 3D fizik: cam parçalanır, raflar çöker, kuleler devrilir", "9 çeşit top: zıplayan, üçlü, ağır, bomba, mıknatıs, şimşek, kasırga ve hatta tavuk", "Kendi gücü olan 6 sapan", "Hesabı kabartan zincirleme reaksiyonlar", "Her gün ücretsiz bir çark çevirme", "Tek parmakla oynanır, kısa molalar için ideal", "İnternetsiz oyna"],
 "Üç topla ne kadar dağıtabilirsin?")
add("ru", "Целься. Стреляй. Ой!", "рогатка,разрушение,физика,3d,меткость,шарик,ломать,антистресс,офлайн,хаос,погром,игра",
 "Одна рогатка, три шарика и комната, полная хрупких вещей. Тяни, отпускай и смотри на цепную реакцию!",
 """Тяни. Отпускай. Ой!

Бабушкина кухня, музей, пиратский корабль, космическая станция… Всюду полно вещей, которые так и просятся, чтобы их разбили. У тебя три шарика и одна рогатка. Нанеси как можно больше ущерба!

Подумай, прежде чем стрелять: перебей верёвку, и люстра рухнет на стол. Попади в нужную полку, и всё полетит вниз. Один точный выстрел ценнее трёх случайных.""",
 ["320 уровней в 32 местах, от кондитерской до дома с привидениями", "Настоящая 3D-физика: стекло бьётся, полки рушатся, башни падают", "9 видов шариков: прыгучий, тройной, тяжёлый, бомба, магнит, молния, торнадо и даже курица", "6 рогаток со своими способностями", "Цепные реакции и растущий счёт за ущерб", "Каждый день бесплатный оборот колеса удачи", "Управление одним пальцем, удобно в короткий перерыв", "Играй без интернета"],
 "Какой погром ты устроишь тремя шариками?")
add("uk", "Цілься. Стріляй. Ой!", "рогатка,руйнування,фізика,3d,влучність,кулька,ламати,антистрес,офлайн,хаос,розгром,гра",
 "Одна рогатка, три кульки й кімната, повна крихких речей. Тягни, відпускай і дивись на ланцюгову реакцію!",
 """Тягни. Відпускай. Ой!

Бабусина кухня, музей, піратський корабель, космічна станція… Усюди повно речей, які так і просять, щоб їх розбили. У тебе три кульки й одна рогатка. Завдай якнайбільше збитків!

Подумай, перш ніж стріляти: перебий мотузку, і люстра впаде на стіл. Влуч у потрібну полицю, і все полетить униз. Один влучний постріл вартий більше, ніж три навмання.""",
 ["320 рівнів у 32 місцях, від кондитерської до будинку з привидами", "Справжня 3D-фізика: скло б'ється, полиці падають, вежі валяться", "9 видів кульок: стрибуча, потрійна, важка, бомба, магніт, блискавка, торнадо й навіть курка", "6 рогаток із власними здібностями", "Ланцюгові реакції та дедалі більший рахунок", "Щодня безкоштовний оберт колеса фортуни", "Керування одним пальцем, зручно в коротку перерву", "Грай без інтернету"],
 "Який розгром ти влаштуєш трьома кульками?")
add("cs", "Miř. Střílej. Jejda!", "prak,ničení,rozbíjení,fyzika,3d,míření,kulička,relax,offline,chaos,demolice,hra",
 "Jeden prak, tři kuličky a pokoj plný křehkých věcí. Natáhni, pusť a sleduj řetězovou reakci!",
 """Natáhni. Pusť. Jejda!

Babiččina kuchyně, muzeum, pirátská loď, vesmírná stanice… Všude je plno věcí, které si o rozbití přímo říkají. Máš tři kuličky a jeden prak. Napáchej co největší škodu!

Než vystřelíš, mysli: přetni lano a lustr se zřítí na stůl. Zasáhni správnou polici a všechno spadne dolů. Jedna dobrá rána má větší cenu než tři náhodné.""",
 ["320 úrovní na 32 místech, od cukrárny po strašidelný dům", "Skutečná 3D fyzika: sklo se tříští, police padají, věže se hroutí", "9 druhů kuliček: skákavá, trojitá, těžká, bomba, magnet, blesk, tornádo a dokonce kuře", "6 praků s vlastními schopnostmi", "Řetězové reakce, které zvedají účet", "Každý den jedno zatočení kolem štěstí zdarma", "Ovládání jedním prstem, ideální na krátkou pauzu", "Hraj offline"],
 "Jaký nepořádek uděláš třemi kuličkami?")
add("ja", "ねらって、撃って、あらら！", "パチンコ,破壊,物理,3d,爽快,暇つぶし,ストレス解消,ボール,壊す,オフライン,カジュアル,ゲーム",
 "スリングショット1つ、ボール3つ、壊れやすいモノだらけの部屋。引いて、放して、連鎖を楽しもう！",
 """引いて、放して、あらら！

おばあちゃんのキッチン、博物館、海賊船、宇宙ステーション…どの場所も「壊してくれ」と言わんばかりのモノでいっぱい。ボールは3つ、スリングショットは1つ。できるだけ派手に壊そう！

撃つ前に考えよう。ロープを切ればシャンデリアがテーブルに落下。狙う棚が当たれば、上のモノが全部落ちてくる。いい一発は、適当な三発に勝る。""",
 ["ケーキ屋からお化け屋敷まで、32の場所に320ステージ", "本格3D物理：ガラスは砕け、棚は崩れ、塔は倒れる", "ボールは9種類：はねる、3連、重い、爆弾、磁石、稲妻、竜巻、さらにニワトリ", "能力の違うスリングショット6種", "連鎖で被害額がどんどん増える", "毎日1回、無料でルーレット", "指1本で操作、短い休憩にぴったり", "オフラインでプレイ可能"],
 "ボール3つで、どこまで散らかせる？")
add("ko", "조준하고, 쏘고, 앗!", "새총,부수기,파괴,물리,3d,조준,공,스트레스해소,힐링,오프라인,캐주얼,게임",
 "새총 하나, 공 세 개, 깨지기 쉬운 물건으로 가득한 방. 당겼다 놓고 연쇄 반응을 즐기세요!",
 """당기고, 놓고, 앗!

할머니의 부엌, 박물관, 해적선, 우주 정거장… 어디를 가나 깨 달라고 조르는 물건들로 가득합니다. 공은 세 개, 새총은 하나. 최대한 크게 부숴 보세요!

쏘기 전에 생각하세요. 줄을 끊으면 샹들리에가 식탁 위로 떨어집니다. 선반을 제대로 맞히면 위에 있던 것이 모두 쏟아지죠. 잘 쏜 한 발이 아무렇게나 쏜 세 발보다 낫습니다.""",
 ["빵집부터 유령의 집까지 32곳, 320개 레벨", "실감 나는 3D 물리: 유리는 산산조각, 선반은 와르르, 탑은 우르르", "공 9종: 탱탱볼, 3연발, 무거운 공, 폭탄, 자석, 번개, 회오리, 심지어 닭까지", "저마다 능력이 다른 새총 6종", "연쇄 반응으로 치솟는 청구서", "매일 무료 행운의 룰렛 1회", "한 손가락 조작, 짧은 휴식에 딱", "오프라인 플레이"],
 "공 세 개로 얼마나 어질러 놓을 수 있을까요?")
add("zh-Hans", "瞄准，发射，哎呀！", "弹弓,破坏,物理,3d,瞄准,小球,解压,休闲,离线,打碎,连锁,小游戏",
 "一把弹弓、三颗小球、满屋子易碎品。拉开、松手，尽情欣赏连锁反应！",
 """拉开，松手，哎呀！

奶奶的厨房、博物馆、海盗船、空间站……每个地方都摆满了等着被打碎的东西。你有三颗小球和一把弹弓，尽可能制造最大的破坏吧！

发射前先想一想：打断绳子，吊灯就会砸向餐桌；击中关键的架子，上面的东西会全部掉下来。一次精准的射击，胜过三次乱射。""",
 ["从糕点店到鬼屋，32个场景共320关", "真实3D物理：玻璃粉碎、架子坍塌、高塔倒下", "9种小球：弹跳、三连、重球、炸弹、磁铁、闪电、龙卷风，甚至还有一只鸡", "6把能力各异的弹弓", "连锁反应让赔偿账单越来越高", "每天免费转一次幸运转盘", "单指操作，适合碎片时间", "支持离线游玩"],
 "三颗小球，你能弄得多乱？")
add("zh-Hant", "瞄準，發射，哎呀！", "彈弓,破壞,物理,3d,瞄準,小球,紓壓,休閒,離線,打碎,連鎖,小遊戲",
 "一把彈弓、三顆小球、滿屋子易碎品。拉開、鬆手，盡情欣賞連鎖反應！",
 """拉開，鬆手，哎呀！

奶奶的廚房、博物館、海盜船、太空站……每個地方都擺滿了等著被打碎的東西。你有三顆小球和一把彈弓，盡可能製造最大的破壞吧！

發射前先想一想：打斷繩子，吊燈就會砸向餐桌；擊中關鍵的架子，上面的東西會全部掉下來。一次精準的射擊，勝過三次亂射。""",
 ["從糕點店到鬼屋，32個場景共320關", "真實3D物理：玻璃粉碎、架子坍塌、高塔倒下", "9種小球：彈跳、三連、重球、炸彈、磁鐵、閃電、龍捲風，甚至還有一隻雞", "6把能力各異的彈弓", "連鎖反應讓賠償帳單越來越高", "每天免費轉一次幸運轉盤", "單指操作，適合零碎時間", "支援離線遊玩"],
 "三顆小球，你能弄得多亂？")
add("hi", "निशाना लगाओ। छोड़ो। उफ़!", "गुलेल,तोड़फोड़,भौतिकी,3d,निशाना,गेंद,मज़ेदार,ऑफलाइन,गेम,तनावमुक्त",
 "एक गुलेल, तीन गेंदें और नाज़ुक चीज़ों से भरा कमरा। खींचो, छोड़ो और चेन रिएक्शन देखो!",
 """खींचो। छोड़ो। उफ़!

दादी की रसोई, संग्रहालय, समुद्री डाकुओं का जहाज़, अंतरिक्ष स्टेशन… हर जगह ऐसी चीज़ों से भरी है जो टूटने का इंतज़ार कर रही हैं। आपके पास तीन गेंदें और एक गुलेल है। जितना हो सके उतना नुकसान करो!

छोड़ने से पहले सोचो: रस्सी काटो और झूमर मेज़ पर आ गिरेगा। सही शेल्फ पर मारो और सब कुछ नीचे आ जाएगा। एक सटीक निशाना तीन बेतुके निशानों से बेहतर है।""",
 ["32 जगहों में 320 लेवल, बेकरी से लेकर भूतिया घर तक", "असली 3D भौतिकी: काँच बिखरता है, शेल्फ गिरते हैं, मीनारें ढहती हैं", "9 तरह की गेंदें: उछलने वाली, तिहरी, भारी, बम, चुंबक, बिजली, बवंडर और एक मुर्गा भी", "अपनी-अपनी ताकत वाली 6 गुलेल", "चेन रिएक्शन जो बिल बढ़ाते जाते हैं", "हर दिन किस्मत के पहिये का एक मुफ़्त मौका", "एक उँगली से खेलें, छोटे ब्रेक के लिए बढ़िया", "बिना इंटरनेट खेलें"],
 "तीन गेंदों से आप कितनी तोड़फोड़ कर सकते हैं?")
add("ar-SA", "صوّب. أطلق. عفوًا!", "مقلاع,تحطيم,تدمير,فيزياء,3d,تصويب,كرة,استرخاء,بدون نت,فوضى,لعبة",
 "مقلاع واحد وثلاث كرات وغرفة مليئة بالأشياء الهشة. اسحب ثم اترك واستمتع بالتفاعل المتسلسل!",
 """اسحب. اترك. عفوًا!

مطبخ الجدة، متحف، سفينة قراصنة، محطة فضائية… كل مكان مليء بأشياء تنتظر من يحطمها. لديك ثلاث كرات ومقلاع واحد. أحدث أكبر قدر ممكن من الأضرار!

فكّر قبل أن تطلق: اقطع الحبل فتسقط الثريا على الطاولة. أصب الرف المناسب فيسقط كل ما عليه. رمية متقنة واحدة أفضل من ثلاث رميات عشوائية.""",
 ["320 مستوى في 32 مكانًا، من محل الحلويات إلى المنزل المسكون", "فيزياء ثلاثية الأبعاد حقيقية: الزجاج يتحطم والرفوف تنهار والأبراج تسقط", "9 أنواع من الكرات: نطاطة وثلاثية وثقيلة وقنبلة ومغناطيس وبرق وإعصار وحتى دجاجة", "6 مقاليع لكل منها قدرتها", "تفاعلات متسلسلة ترفع الفاتورة", "دورة مجانية لعجلة الحظ كل يوم", "تحكم بإصبع واحد، مثالية لاستراحة قصيرة", "العب دون إنترنت"],
 "ما حجم الفوضى التي ستصنعها بثلاث كرات؟")
if __name__ == "__main__":
    for l, t in T.items():
        for k, m in (("subtitle", 30), ("keywords", 100), ("promo", 170), ("desc", 4000)):
            if len(t[k]) > m: print("ZA DŁUGIE", l, k, len(t[k]))
    print(len(T), "języków")
