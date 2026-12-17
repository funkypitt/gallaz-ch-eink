#!/usr/bin/env python3
"""One-off (2026-12-17), kept for the record: turns the six pages of long cards with screenshots into
grids of big icons, one sentence per app, store badges at the top. Run once on the previous markup.
Languages are always in this order: en, fr, de, es, pt, ru."""
import re

PAGES = {"index.html": 0, "fr.html": 1, "de.html": 2, "es.html": 3, "pt.html": 4, "ru.html": 5}
CODES = ["en", "fr", "de", "es", "pt", "ru"]
PLAY_DEV = "https://play.google.com/store/apps/developer?id=Pierre+Gallaz"
APPLE_DEV = "https://apps.apple.com/developer/id1059249935"

# id of the card (its name when it has no id) -> one or two sentences
WHAT = {
"readers-launcher": [
 "A home screen made of words: your apps, the time, the weather, the next appointment.",
 "Un écran d'accueil en mots : vos applications, l'heure, la météo, le prochain rendez-vous.",
 "Ein Startbildschirm aus Wörtern: Ihre Apps, die Uhrzeit, das Wetter, der nächste Termin.",
 "Una pantalla de inicio hecha de palabras: tus apps, la hora, el tiempo, la próxima cita.",
 "Uma tela inicial feita de palavras: seus apps, a hora, o tempo, o próximo compromisso.",
 "Домашний экран из слов: ваши приложения, время, погода, ближайшая встреча."],
"readers-calendar": [
 "Your calendars in black and white: events are solid blocks, white is free time.",
 "Vos agendas en noir et blanc : les événements sont des blocs pleins, le blanc est du temps libre.",
 "Ihre Kalender in Schwarz-Weiß: Termine sind volle Blöcke, Weiß ist freie Zeit.",
 "Tus calendarios en blanco y negro: los eventos son bloques llenos, el blanco es tiempo libre.",
 "Suas agendas em preto e branco: os eventos são blocos cheios, o branco é tempo livre.",
 "Ваши календари в чёрно-белом виде: события — сплошные блоки, белое — свободное время."],
"readers-tasks-android": [
 "Your CalDAV task lists as plain text, in the order you give them.",
 "Vos listes de tâches CalDAV en texte simple, dans l'ordre que vous leur donnez.",
 "Ihre CalDAV-Aufgabenlisten als einfacher Text, in Ihrer Reihenfolge.",
 "Tus listas de tareas CalDAV en texto simple, en el orden que tú les das.",
 "Suas listas de tarefas CalDAV em texto simples, na ordem que você der.",
 "Ваши списки задач CalDAV простым текстом, в том порядке, который вы задали."],
"readers-notes": [
 "Plain-text notes, typed or dictated, synced with your own WebDAV folder if you like.",
 "Des notes en texte brut, tapées ou dictées, synchronisées si vous le voulez avec votre dossier WebDAV.",
 "Notizen als reiner Text, getippt oder diktiert, auf Wunsch mit Ihrem WebDAV-Ordner abgeglichen.",
 "Notas en texto sin formato, escritas o dictadas, sincronizadas si quieres con tu carpeta WebDAV.",
 "Notas em texto simples, digitadas ou ditadas, sincronizadas se você quiser com a sua pasta WebDAV.",
 "Заметки простым текстом, набранные или надиктованные; по желанию — синхронизация с вашей папкой WebDAV."],
"readers-books": [
 "An e-reader with real pages and no scrolling. EPUB, MOBI, FB2 and text.",
 "Une liseuse à vraies pages, sans défilement. EPUB, MOBI, FB2 et texte.",
 "Ein E-Reader mit echten Seiten, ohne Scrollen. EPUB, MOBI, FB2 und Text.",
 "Un lector de libros con páginas de verdad, sin desplazamiento. EPUB, MOBI, FB2 y texto.",
 "Um leitor de livros com páginas de verdade, sem rolagem. EPUB, MOBI, FB2 e texto.",
 "Читалка с настоящими страницами, без прокрутки. EPUB, MOBI, FB2 и текст."],
"readers-podcasts": [
 "Podcasts as text lists. An episode can be transcribed on the phone and read while you listen.",
 "Des podcasts en listes de texte. Un épisode se transcrit sur le téléphone et se lit pendant l'écoute.",
 "Podcasts als Textlisten. Eine Folge lässt sich auf dem Telefon transkribieren und beim Hören mitlesen.",
 "Podcasts en listas de texto. Un episodio se transcribe en el teléfono y se lee mientras lo escuchas.",
 "Podcasts em listas de texto. Um episódio pode ser transcrito no celular e lido durante a escuta.",
 "Подкасты в виде текстовых списков. Выпуск можно расшифровать на телефоне и читать во время прослушивания."],
"readers-scanner": [
 "Turns paper into clean, searchable PDFs; the text is read on the phone itself.",
 "Transforme le papier en PDF nets et cherchables ; le texte est lu sur le téléphone lui-même.",
 "Macht aus Papier saubere, durchsuchbare PDFs; der Text wird auf dem Telefon selbst erkannt.",
 "Convierte el papel en PDF limpios en los que se puede buscar; el texto se lee en el propio teléfono.",
 "Transforma papel em PDFs limpos e pesquisáveis; o texto é lido no próprio celular.",
 "Превращает бумагу в чистые PDF с поиском; текст распознаётся на самом телефоне."],
"readers-recorder": [
 "One tap records. The phone then writes the recording out as text, and nothing leaves it.",
 "Un toucher enregistre. Le téléphone met ensuite l'enregistrement par écrit, et rien ne le quitte.",
 "Ein Tippen nimmt auf. Danach schreibt das Telefon die Aufnahme als Text auf, und nichts verlässt es.",
 "Un toque graba. Después el teléfono pasa la grabación a texto, y nada sale de él.",
 "Um toque grava. Depois o celular passa a gravação para texto, e nada sai dele.",
 "Одно касание — и запись идёт. Затем телефон сам переводит её в текст, и ничто его не покидает."],
"readers-video-editor": [
 "Edit a video by highlighting its text: what you highlight is kept, or cut.",
 "Monter une vidéo en surlignant son texte : ce que vous surlignez est gardé, ou coupé.",
 "Ein Video schneiden, indem man seinen Text markiert: Markiertes bleibt, oder fällt weg.",
 "Edita un vídeo resaltando su texto: lo que resaltas se conserva, o se corta.",
 "Edite um vídeo destacando o texto: o que você destaca fica, ou é cortado.",
 "Монтаж видео по тексту: выделенное остаётся или вырезается."],
"readers-mindful": [
 "A bell that rings every few minutes, at the end of a sitting, or at set times of day.",
 "Un bol qui sonne toutes les quelques minutes, à la fin d'une assise ou à heures fixes.",
 "Eine Klangschale, die alle paar Minuten, am Ende einer Sitzung oder zu festen Zeiten erklingt.",
 "Un cuenco que suena cada pocos minutos, al final de una sentada o a horas fijas.",
 "Uma tigela que soa a cada poucos minutos, no fim de uma prática ou em horários fixos.",
 "Чаша, которая звучит каждые несколько минут, в конце медитации или в заданные часы."],
"readers-night": [
 "One switch makes the screen grey, warm and dim for the evening. Full effect needs a one-time step on a computer.",
 "Un interrupteur rend l'écran gris, chaud et sombre pour le soir. L'effet complet demande une étape, une seule fois, sur un ordinateur.",
 "Ein Schalter macht den Bildschirm abends grau, warm und dunkel. Die volle Wirkung braucht einen einmaligen Schritt am Computer.",
 "Un interruptor deja la pantalla gris, cálida y tenue para la noche. El efecto completo requiere un paso, una sola vez, en una computadora.",
 "Um botão deixa a tela cinza, quente e escura para a noite. O efeito completo exige um passo, uma única vez, em um computador.",
 "Один переключатель делает экран серым, тёплым и тусклым на вечер. Для полного эффекта нужен один шаг на компьютере, один раз."],
"readers-phone": [
 "A phone in large type: two big buttons for a call, and missed calls that stay in sight.",
 "Un téléphone en grands caractères : deux gros boutons pour un appel, et les appels manqués restent en vue.",
 "Telefonieren in großer Schrift: zwei große Knöpfe für einen Anruf, verpasste Anrufe bleiben sichtbar.",
 "Un teléfono en letra grande: dos botones grandes para una llamada, y las perdidas quedan a la vista.",
 "Um telefone em letras grandes: dois botões grandes para uma chamada, e as perdidas ficam à vista.",
 "Телефон крупным шрифтом: две большие кнопки при звонке, пропущенные вызовы остаются на виду."],
"les-meditations": [
 "Guided mindfulness meditations, in French: body scan, sitting, yoga, talks. Also works offline.",
 "Méditations guidées de pleine conscience : bodyscan, assises, yoga, causeries. Aussi hors ligne.",
 "Geführte Achtsamkeitsmeditationen auf Französisch: Bodyscan, Sitzen, Yoga, Vorträge. Auch offline.",
 "Meditaciones guiadas de atención plena, en francés: escaneo corporal, sentadas, yoga, charlas. También sin conexión.",
 "Meditações guiadas de atenção plena, em francês: escaneamento corporal, práticas sentadas, ioga, palestras. Também offline.",
 "Медитации осознанности с голосовым сопровождением, на французском: сканирование тела, сидячие практики, йога, беседы. Работает и офлайн."],
"javana": [
 "Brain training, sober and demanding: eight activities that adjust to you. Not open source; not available in the United States.",
 "Entraînement cérébral sobre et exigeant : huit activités qui s'ajustent à vous. Code non ouvert ; pas proposé aux États-Unis.",
 "Gehirntraining, schlicht und fordernd: acht Übungen, die sich Ihnen anpassen. Nicht quelloffen; nicht in den USA erhältlich.",
 "Entrenamiento cerebral sobrio y exigente: ocho actividades que se ajustan a ti. No es de código abierto; no disponible en Estados Unidos.",
 "Treino cerebral sóbrio e exigente: oito atividades que se ajustam a você. O código não é aberto; não disponível nos Estados Unidos.",
 "Тренировка мозга, строгая и требовательная: восемь упражнений, которые подстраиваются под вас. Код закрыт; недоступно в США."],
"box-breathing": [
 "Follow a dot around a shape for four minutes, and breathe with it.",
 "Suivez un point autour d'une forme pendant quatre minutes, et respirez avec lui.",
 "Folgen Sie vier Minuten lang einem Punkt um eine Form und atmen Sie mit ihm.",
 "Sigue un punto alrededor de una forma durante cuatro minutos y respira con él.",
 "Siga um ponto ao redor de uma forma por quatro minutos e respire com ele.",
 "Четыре минуты следите за точкой, которая движется по фигуре, и дышите вместе с ней."],
"local-2p-games": [
 "Sixteen games for two on one phone, each player with half the screen.",
 "Seize jeux pour deux sur un même téléphone, chacun sa moitié d'écran.",
 "Sechzehn Spiele zu zweit an einem Telefon, jeder mit seiner Hälfte des Bildschirms.",
 "Dieciséis juegos para dos en un mismo teléfono, cada uno con su mitad de la pantalla.",
 "Dezesseis jogos para dois no mesmo celular, cada um com a sua metade da tela.",
 "Шестнадцать игр для двоих на одном телефоне, у каждого своя половина экрана."],
"devine-moi": [
 "Two French word games, new every day: a word to guess, letters to unscramble.",
 "Deux jeux de lettres, nouveaux chaque jour : un mot à deviner, des lettres à remettre dans l'ordre.",
 "Zwei französische Wortspiele, jeden Tag neu: ein Wort erraten, Buchstaben ordnen.",
 "Dos juegos de letras en francés, nuevos cada día: una palabra que adivinar, letras que ordenar.",
 "Dois jogos de palavras em francês, novos a cada dia: uma palavra para adivinhar, letras para ordenar.",
 "Две игры со словами на французском, каждый день новые: угадать слово и собрать слово из букв."],
"littre-app": [
 "The complete Littré, the classic French dictionary, offline: 78,599 entries.",
 "Le Littré complet, hors ligne : 78 599 entrées, avec étymologie et citations.",
 "Der vollständige Littré, das klassische französische Wörterbuch, offline: 78 599 Einträge.",
 "El Littré completo, el diccionario clásico del francés, sin conexión: 78 599 entradas.",
 "O Littré completo, o dicionário clássico do francês, offline: 78 599 verbetes.",
 "Полный Литтре, классический словарь французского языка, офлайн: 78 599 статей."],
"9barista-timer": [
 "An espresso timer for the 9Barista, three taps per coffee.",
 "Un minuteur d'espresso pour la 9Barista, trois touchers par café.",
 "Ein Espresso-Timer für die 9Barista, dreimal tippen pro Kaffee.",
 "Un temporizador de espresso para la 9Barista, tres toques por café.",
 "Um timer de espresso para a 9Barista, três toques por café.",
 "Таймер эспрессо для 9Barista: три касания на чашку."],
"retreat-timer": [
 "Singing bowls at the times you choose, to keep a retreat on schedule.",
 "Des bols chantants aux heures que vous choisissez, pour tenir l'horaire d'une retraite.",
 "Klangschalen zu den Zeiten, die Sie wählen, damit ein Retreat seinen Zeitplan hält.",
 "Cuencos que suenan a las horas que eliges, para mantener el horario de un retiro.",
 "Tigelas que soam nos horários que você escolhe, para manter o horário de um retiro.",
 "Поющие чаши в выбранные вами часы, чтобы ретрит шёл по расписанию."],
"retreat-player": [
 "Plays talks, bells and chants during a retreat, and nothing interrupts it.",
 "Lit causeries, cloches et chants pendant une retraite, sans que rien ne l'interrompe.",
 "Spielt Vorträge, Glocken und Gesänge während eines Retreats, und nichts unterbricht es.",
 "Reproduce charlas, campanas y cantos durante un retiro, sin que nada lo interrumpa.",
 "Reproduz palestras, sinos e cantos durante um retiro, sem que nada o interrompa.",
 "Воспроизводит беседы, колокола и песнопения во время ретрита, и ничто его не прерывает."],
"swiss-bike-hike-map": [
 "Switzerland on foot, by bike and by public transport: official routes, guidance, and the whole map offline.",
 "La Suisse à pied, à vélo et en transports publics : itinéraires officiels, guidage et toute la carte hors ligne.",
 "Die Schweiz zu Fuß, mit dem Velo und dem öffentlichen Verkehr: offizielle Routen, Führung und die ganze Karte offline.",
 "Suiza a pie, en bicicleta y en transporte público: rutas oficiales, guía y todo el mapa sin conexión.",
 "A Suíça a pé, de bicicleta e em transporte público: rotas oficiais, orientação e o mapa inteiro offline.",
 "Швейцария пешком, на велосипеде и на общественном транспорте: официальные маршруты, навигация и вся карта офлайн."],
"clavier-plume": [
 "A French and English keyboard without Internet permission, with offline dictation.",
 "Un clavier français et anglais sans permission Internet, avec dictée hors ligne.",
 "Eine Tastatur für Französisch und Englisch ohne Internet-Berechtigung, mit Offline-Diktat.",
 "Un teclado para francés e inglés sin permiso de Internet, con dictado sin conexión.",
 "Um teclado para francês e inglês sem permissão de Internet, com ditado offline.",
 "Клавиатура для французского и английского без доступа к Интернету, с офлайн-диктовкой."],
"tchitchi": [
 "A home screen for an older person: large tiles, and a photo to tap to call someone close.",
 "Un écran d'accueil pour une personne âgée : de grandes tuiles, et une photo à toucher pour appeler un proche.",
 "Ein Startbildschirm für ältere Menschen: große Kacheln, und ein Foto antippen, um Angehörige anzurufen.",
 "Una pantalla de inicio para una persona mayor: mosaicos grandes y una foto que se toca para llamar a un ser querido.",
 "Uma tela inicial para uma pessoa idosa: blocos grandes e uma foto para tocar e ligar para alguém próximo.",
 "Домашний экран для пожилого человека: крупные плитки и фото, по касанию которого звонят близкому."],
"tchitchi-phone": [
 "Tchitchi's phone on its own: the caller's photo and name full screen, two big buttons.",
 "Le téléphone de Tchitchi, seul : la photo et le nom en plein écran, deux gros boutons.",
 "Nur das Telefon von Tchitchi: Foto und Name im Vollbild, zwei große Knöpfe.",
 "Solo el teléfono de Tchitchi: la foto y el nombre a pantalla completa, dos botones grandes.",
 "Só o telefone do Tchitchi: a foto e o nome em tela cheia, dois botões grandes.",
 "Только телефон из Tchitchi: фото и имя на весь экран, две большие кнопки."],
"retreat-walk": [
 "A bell every ten minutes, or the interval you choose, until you stop it.",
 "Un bol toutes les dix minutes, ou à l'intervalle de votre choix, jusqu'à ce que vous l'arrêtiez.",
 "Eine Klangschale alle zehn Minuten oder im Abstand Ihrer Wahl, bis Sie sie stoppen.",
 "Un cuenco cada diez minutos, o con el intervalo que elijas, hasta que lo pares.",
 "Uma tigela a cada dez minutos, ou no intervalo que você escolher, até você parar.",
 "Чаша каждые десять минут или с выбранным вами интервалом, пока вы её не остановите."],
"readers-bookshop": [
 "Finds free e-books in seven libraries with one search, and downloads them.",
 "Trouve des livres numériques gratuits dans sept bibliothèques en une recherche, et les télécharge.",
 "Findet mit einer Suche kostenlose E-Books in sieben Bibliotheken und lädt sie herunter.",
 "Encuentra libros electrónicos gratuitos en siete bibliotecas con una búsqueda, y los descarga.",
 "Encontra livros digitais gratuitos em sete bibliotecas com uma busca, e os baixa.",
 "Находит бесплатные электронные книги в семи библиотеках одним поиском и скачивает их."],
"readers-audio": [
 "An audio player that can write out what it plays, on the phone itself.",
 "Un lecteur audio qui sait mettre par écrit ce qu'il lit, sur le téléphone même.",
 "Ein Audioplayer, der das Gehörte auf dem Telefon selbst als Text aufschreiben kann.",
 "Un reproductor de audio que puede pasar a texto lo que suena, en el propio teléfono.",
 "Um player de áudio que sabe passar para texto o que toca, no próprio celular.",
 "Аудиоплеер, который умеет записать услышанное текстом прямо на телефоне."],
"readers-foodlog": [
 "A food diary made of photos. No calories, no typing.",
 "Un journal alimentaire fait de photos. Ni calories, ni saisie.",
 "Ein Ernährungstagebuch aus Fotos. Keine Kalorien, kein Tippen.",
 "Un diario de comidas hecho de fotos. Sin calorías, sin escribir.",
 "Um diário alimentar feito de fotos. Sem calorias, sem digitação.",
 "Дневник питания из фотографий. Без калорий и без набора текста."],
"socialblocker-detox": [
 "Blocks YouTube, Instagram, TikTok, Reddit, X and Substack outside the hours you allow.",
 "Bloque YouTube, Instagram, TikTok, Reddit, X et Substack hors des heures que vous permettez.",
 "Sperrt YouTube, Instagram, TikTok, Reddit, X und Substack außerhalb der Zeiten, die Sie erlauben.",
 "Bloquea YouTube, Instagram, TikTok, Reddit, X y Substack fuera de las horas que permites.",
 "Bloqueia YouTube, Instagram, TikTok, Reddit, X e Substack fora dos horários que você permite.",
 "Блокирует YouTube, Instagram, TikTok, Reddit, X и Substack вне разрешённых вами часов."],
"readers-files": [
 "A file manager that opens on a page of words: Downloads, Pictures, Documents…",
 "Un gestionnaire de fichiers qui s'ouvre sur une page de mots : Téléchargements, Images, Documents…",
 "Ein Dateimanager, der mit einer Seite voller Wörter beginnt: Downloads, Bilder, Dokumente …",
 "Un gestor de archivos que se abre en una página de palabras: Descargas, Imágenes, Documentos…",
 "Um gerenciador de arquivos que abre em uma página de palavras: Downloads, Imagens, Documentos…",
 "Файловый менеджер, который открывается страницей слов: Загрузки, Изображения, Документы…"],
"readers-attention": [
 "Counts the apps you open by reflex, and can ask “what for?” before they open.",
 "Compte les applications ouvertes par réflexe, et peut demander « pour quoi faire ? » avant de les ouvrir.",
 "Zählt die Apps, die Sie aus Reflex öffnen, und kann vorher fragen: „Wozu?“",
 "Cuenta las apps que abres por reflejo y puede preguntar «¿para qué?» antes de abrirlas.",
 "Conta os apps que você abre por reflexo e pode perguntar “para quê?” antes de abri-los.",
 "Считает приложения, открытые по привычке, и может спросить «зачем?» перед открытием."],
"readers-motivation": [
 "Counts the days held and the urges overcome, for a habit to stop or to keep. A slip costs one day, nothing more.",
 "Compte les jours tenus et les envies surmontées, pour une habitude à arrêter ou à garder. Un écart coûte un jour, rien d'autre.",
 "Zählt die geschafften Tage und das überwundene Verlangen, für eine Gewohnheit, die enden oder bleiben soll. Ein Ausrutscher kostet einen Tag, mehr nicht.",
 "Cuenta los días cumplidos y las ganas superadas, para un hábito que dejar o mantener. Un desliz cuesta un día, nada más.",
 "Conta os dias cumpridos e as vontades superadas, para um hábito a largar ou a manter. Um deslize custa um dia, nada mais.",
 "Считает выдержанные дни и преодолённые желания — для привычки, которую бросают или берегут. Срыв стоит одного дня, не больше."],
"rappels-geants": [
 "Reminders that fill the screen, ring like an alarm and come back until you say it's done. Designed for ADHD.",
 "Des rappels qui remplissent l'écran, sonnent comme un réveil et reviennent jusqu'à « C'est fait ». Pensés pour le TDAH.",
 "Erinnerungen, die den Bildschirm füllen, wie ein Wecker klingeln und wiederkommen, bis es erledigt ist. Für Menschen mit ADHS gedacht.",
 "Recordatorios que llenan la pantalla, suenan como un despertador y vuelven hasta que dices que está hecho. Pensados para el TDAH.",
 "Lembretes que enchem a tela, tocam como um despertador e voltam até você dizer que está feito. Pensados para o TDAH.",
 "Напоминания на весь экран: звонят как будильник и возвращаются, пока вы не отметите дело. Для людей с СДВГ."],
"mp4-remixer": [
 "Makes videos square, or brings them down to 1080p or 720p, in batches.",
 "Rend des vidéos carrées, ou les ramène en 1080p ou 720p, par lots.",
 "Macht Videos quadratisch oder verkleinert sie auf 1080p oder 720p, auch stapelweise.",
 "Hace vídeos cuadrados, o los reduce a 1080p o 720p, por lotes.",
 "Deixa vídeos quadrados, ou os reduz para 1080p ou 720p, em lotes.",
 "Делает видео квадратными или уменьшает их до 1080p или 720p, сразу по нескольку."],
"mp4-to-mp3": [
 "Choose videos, get MP3s.",
 "Choisissez des vidéos, recevez des MP3.",
 "Videos auswählen, MP3s erhalten.",
 "Elige vídeos y obtén archivos MP3.",
 "Escolha vídeos e receba arquivos MP3.",
 "Выберите видео — получите MP3."],
"tankwars-mobile": [
 "The 1992 DOS artillery game, remade for the touchscreen. Two on one phone, or online.",
 "Le jeu d'artillerie DOS de 1992, refait pour l'écran tactile. À deux sur un téléphone, ou en ligne.",
 "Das DOS-Artilleriespiel von 1992, neu gemacht für den Touchscreen. Zu zweit an einem Telefon oder online.",
 "El juego de artillería de DOS de 1992, rehecho para la pantalla táctil. Dos en un teléfono, o en línea.",
 "O jogo de artilharia do DOS de 1992, refeito para a tela sensível ao toque. Dois em um celular, ou online.",
 "Артиллерийская игра для DOS 1992 года, переделанная для сенсорного экрана. Вдвоём на одном телефоне или по сети."],
"readers-night-desktop": [
 "Turns the screen grey and amber, with no blue at all, on Linux and in Chrome and Brave. Windows and macOS are previews.",
 "Rend l'écran gris et ambré, sans aucun bleu, sous Linux et dans Chrome et Brave. Windows et macOS sont en avant-première.",
 "Macht den Bildschirm grau und bernsteinfarben, ganz ohne Blau, unter Linux und in Chrome und Brave. Windows und macOS sind Vorschauversionen.",
 "Deja la pantalla gris y ámbar, sin nada de azul, en Linux y en Chrome y Brave. Windows y macOS son versiones preliminares.",
 "Deixa a tela cinza e âmbar, sem nenhum azul, no Linux e no Chrome e Brave. Windows e macOS são versões prévias.",
 "Делает экран серо-янтарным, совсем без синего, в Linux, а также в Chrome и Brave. Версии для Windows и macOS — предварительные."],
"traduction-toolkit": [
 "Translates, subtitles and dubs videos with AI, on your own computer. Needs an NVIDIA GPU with about 12 GB; an AMD fork exists.",
 "Traduit, sous-titre et double des vidéos par IA, sur votre ordinateur. Il faut un GPU NVIDIA d'environ 12 Go ; un fork AMD existe.",
 "Übersetzt, untertitelt und synchronisiert Videos mit KI auf Ihrem Computer. Braucht eine NVIDIA-GPU mit rund 12 GB; ein AMD-Fork existiert.",
 "Traduce, subtitula y dobla vídeos con IA en tu computadora. Necesita una GPU NVIDIA de unos 12 GB; existe un fork para AMD.",
 "Traduz, legenda e dubla vídeos com IA no seu computador. Precisa de uma GPU NVIDIA de cerca de 12 GB; existe um fork para AMD.",
 "Переводит, субтитрирует и дублирует видео с помощью ИИ на вашем компьютере. Нужна видеокарта NVIDIA примерно с 12 ГБ; есть форк для AMD."],
"quai": [
 "A two-column side dock for the COSMIC desktop, in the style of Ubuntu's Unity.",
 "Un dock latéral à deux colonnes pour le bureau COSMIC, dans le style d'Unity d'Ubuntu.",
 "Ein zweispaltiges Seitendock für den COSMIC-Desktop, im Stil von Ubuntus Unity.",
 "Un dock lateral de dos columnas para el escritorio COSMIC, al estilo de Unity de Ubuntu.",
 "Um dock lateral de duas colunas para o desktop COSMIC, no estilo do Unity do Ubuntu.",
 "Боковая панель в две колонки для рабочего стола COSMIC, в стиле Unity из Ubuntu."],
"epub2md": [
 "Converts EPUB books to clean Markdown for AI tools.",
 "Convertit des livres EPUB en Markdown propre pour les outils d'IA.",
 "Wandelt EPUB-Bücher in sauberes Markdown für KI-Werkzeuge um.",
 "Convierte libros EPUB en Markdown limpio para herramientas de IA.",
 "Converte livros EPUB em Markdown limpo para ferramentas de IA.",
 "Преобразует книги EPUB в чистый Markdown для инструментов ИИ."],
"PageTurn": [
 "Reads web pages like a book: pages instead of scrolling, without the ads.",
 "Lit les pages web comme un livre : des pages au lieu du défilement, sans les publicités.",
 "Liest Webseiten wie ein Buch: Seiten statt Scrollen, ohne Werbung.",
 "Lee las páginas web como un libro: páginas en vez de desplazamiento, sin anuncios.",
 "Lê páginas da web como um livro: páginas em vez de rolagem, sem anúncios.",
 "Читает веб-страницы как книгу: страницы вместо прокрутки, без рекламы."],
"Social Media Blocker": [
 "Blocks social networks and video sites. Five sums to solve before you get through.",
 "Bloque les réseaux sociaux et les sites de vidéo. Cinq calculs à résoudre pour passer.",
 "Sperrt soziale Netzwerke und Videoseiten. Fünf Rechenaufgaben, bevor es weitergeht.",
 "Bloquea las redes sociales y los sitios de vídeo. Cinco cálculos que resolver para pasar.",
 "Bloqueia redes sociais e sites de vídeo. Cinco contas para resolver antes de passar.",
 "Блокирует соцсети и видеосайты. Чтобы пройти, нужно решить пять примеров."],
"Tinta4PlusU": [
 "Drives the colour e-ink screen of the ThinkBook Plus Gen 4 under Linux: switching, light, brightness.",
 "Pilote l'écran couleur à encre électronique du ThinkBook Plus Gen 4 sous Linux : bascule, éclairage, luminosité.",
 "Steuert das farbige E-Ink-Display des ThinkBook Plus Gen 4 unter Linux: Umschalten, Licht, Helligkeit.",
 "Controla la pantalla de tinta electrónica en color del ThinkBook Plus Gen 4 en Linux: cambio, luz, brillo.",
 "Controla a tela e-ink colorida do ThinkBook Plus Gen 4 no Linux: alternância, luz, brilho.",
 "Управляет цветным экраном E Ink ноутбука ThinkBook Plus Gen 4 в Linux: переключение, подсветка, яркость."],
"eInk Reader": [
 "An e-reader for that screen: pages only, and ghosting cleared after each one.",
 "Une liseuse pour cet écran : des pages seulement, et les images fantômes effacées après chacune.",
 "Ein E-Reader für dieses Display: nur Seiten, und nach jeder wird das Nachbild gelöscht.",
 "Un lector para esa pantalla: solo páginas, y sin imágenes fantasma después de cada una.",
 "Um leitor para essa tela: só páginas, e sem imagens fantasmas depois de cada uma.",
 "Читалка для этого экрана: только страницы, и после каждой убираются остаточные следы."],
}

T = {
"lede": [
 "For Android, iPhone, the computer and the browser. No ads, no account, nothing that asks for your attention.",
 "Pour Android, iPhone, l'ordinateur et le navigateur. Sans pub, sans compte, rien qui réclame votre attention.",
 "Für Android, iPhone, den Computer und den Browser. Keine Werbung, kein Konto, nichts, das Ihre Aufmerksamkeit verlangt.",
 "Para Android, iPhone, la computadora y el navegador. Sin anuncios, sin cuentas, nada que reclame tu atención.",
 "Para Android, iPhone, computador e navegador. Sem anúncios, sem conta, nada que dispute a sua atenção.",
 "Для Android, iPhone, компьютера и браузера. Без рекламы, без учётных записей, ничто не борется за ваше внимание."],
"h1": ["Free apps, written with Claude Code", "Des applications gratuites, écrites avec Claude Code", "Kostenlose Apps, geschrieben mit Claude Code",
 "Apps gratuitas, escritas con Claude Code", "Apps gratuitos, escritos com Claude Code", "Бесплатные приложения, написанные с Claude Code"],
"play_alt": ["All my apps on Google Play", "Toutes mes applications sur Google Play", "Alle meine Apps bei Google Play",
 "Todas mis apps en Google Play", "Todos os meus apps no Google Play", "Все мои приложения в Google Play"],
"apple_alt": ["All my apps on the App Store", "Toutes mes applications sur l'App Store", "Alle meine Apps im App Store",
 "Todas mis apps en el App Store", "Todos os meus apps na App Store", "Все мои приложения в App Store"],
"readers": [
 "A phone that reads like a page: words only, white on black, in six languages. For any Android, and good on e-ink too.",
 "Un téléphone qui se lit comme une page : des mots seulement, en blanc sur noir, en six langues. Pour tout Android, et à l'aise sur l'encre électronique.",
 "Ein Telefon, das sich liest wie eine Seite: nur Wörter, Weiß auf Schwarz, in sechs Sprachen. Für jedes Android-Gerät, auch gut auf E-Ink.",
 "Un teléfono que se lee como una página: solo palabras, blanco sobre negro, en seis idiomas. Para cualquier Android, y también para la tinta electrónica.",
 "Um celular que se lê como uma página: só palavras, branco sobre preto, em seis idiomas. Para qualquer Android, e bom também em e-ink.",
 "Телефон, который читается как страница: только слова, белым по чёрному, на шести языках. Для любого Android, хорошо и на E Ink."],
"also": [
 "The apps that also exist for iPhone come first.", "Celles qui existent aussi pour iPhone viennent en premier.",
 "Die Apps, die es auch für das iPhone gibt, stehen zuerst.", "Las que también existen para iPhone van primero.",
 "Os que também existem para iPhone vêm primeiro.", "Сначала те, что есть и для iPhone."],
"android": [
 "These are not in the stores: they come from <a href=\"#fdroid\">F-Droid</a>, or as an APK file.",
 "Celles-ci ne sont pas dans les boutiques : elles viennent de <a href=\"#fdroid\">F-Droid</a>, ou en fichier APK.",
 "Diese Apps gibt es nicht in den Stores: Sie kommen über <a href=\"#fdroid\">F-Droid</a> oder als APK-Datei.",
 "Estas no están en las tiendas: se obtienen por <a href=\"#fdroid\">F-Droid</a> o como archivo APK.",
 "Estes não estão nas lojas: vêm pelo <a href=\"#fdroid\">F-Droid</a> ou como arquivo APK.",
 "Этих приложений нет в магазинах: они ставятся через <a href=\"#fdroid\">F-Droid</a> или файлом APK."],
"get": [
 "All three are free. The first two keep the apps up to date on their own. Google Play and F-Droid copies are signed differently: uninstall an app before changing from one to the other.",
 "Les trois voies sont gratuites. Les deux premières tiennent les applications à jour toutes seules. Les copies de Google Play et de F-Droid sont signées différemment : désinstallez une application avant de passer de l'une à l'autre.",
 "Alle drei Wege sind kostenlos. Die ersten beiden halten die Apps von selbst aktuell. Die Kopien von Google Play und F-Droid sind unterschiedlich signiert: Deinstallieren Sie eine App, bevor Sie wechseln.",
 "Las tres vías son gratuitas. Las dos primeras mantienen las apps al día solas. Las copias de Google Play y de F-Droid llevan firmas distintas: desinstala una app antes de pasar de una a otra.",
 "As três vias são gratuitas. As duas primeiras mantêm os apps atualizados sozinhas. As cópias do Google Play e do F-Droid têm assinaturas diferentes: desinstale um app antes de passar de uma para a outra.",
 "Все три способа бесплатны. Первые два сами обновляют приложения. Копии из Google Play и F-Droid подписаны по-разному: удалите приложение, прежде чем переходить с одного на другое."],
"stores_h": ["Google Play and App Store", "Google Play et App Store", "Google Play und App Store", "Google Play y App Store", "Google Play e App Store", "Google Play и App Store"],
"stores_p": [
 "The simplest way. All my apps are gathered on one page in each store.",
 "Le plus simple. Toutes mes applications sont réunies sur une page dans chaque boutique.",
 "Der einfachste Weg. In jedem Store stehen alle meine Apps auf einer Seite.",
 "Lo más sencillo. En cada tienda, todas mis apps están reunidas en una página.",
 "O mais simples. Em cada loja, todos os meus apps estão reunidos em uma página.",
 "Самый простой способ. В каждом магазине все мои приложения собраны на одной странице."],
"apk_p": [
 "Each Android card has an APK link. An app installed this way never updates itself: for a trial, or a device with neither Google Play nor F-Droid.",
 "Chaque fiche Android a un lien APK. Installée ainsi, une application ne se met jamais à jour : pour un essai, ou un appareil sans Google Play ni F-Droid.",
 "Jede Android-App hat hier einen APK-Link. So installiert, aktualisiert sie sich nie: für einen Versuch oder ein Gerät ohne Google Play und F-Droid.",
 "Cada app de Android tiene aquí un enlace APK. Instalada así, nunca se actualiza: para una prueba, o un aparato sin Google Play ni F-Droid.",
 "Cada app Android tem aqui um link APK. Instalado assim, ele nunca se atualiza: para um teste, ou um aparelho sem Google Play nem F-Droid.",
 "У каждого приложения для Android есть ссылка APK. Установленное так, оно не обновляется: для пробы или для устройства без Google Play и F-Droid."],
"footer": ["Free, no ads, no account", "Gratuit, sans pub, sans compte", "Kostenlos, ohne Werbung, ohne Konto", "Gratis, sin anuncios, sin cuentas", "Grátis, sem anúncios, sem conta", "Бесплатно, без рекламы, без учётных записей"],
"written": ["written with", "écrit avec", "geschrieben mit", "escrito con", "escrito com", "написано с"],
"source": ["Source", "Code source", "Quellcode", "Código fuente", "Código-fonte", "Исходный код"],
}

READERS = ["readers-launcher", "readers-calendar", "readers-tasks-android", "readers-notes", "readers-books", "readers-podcasts",
           "readers-scanner", "readers-recorder", "readers-phone", "readers-mindful", "readers-video-editor", "readers-night"]
ALSO = ["les-meditations", "javana", "box-breathing", "local-2p-games", "devine-moi", "littre-app", "9barista-timer",
        "retreat-timer", "retreat-player", "swiss-bike-hike-map", "clavier-plume"]
ICON = {"readers-night-desktop": "com.freedomfighter.readersnight", "PageTurn": "pageturn", "Social Media Blocker": "social-blocker"}
DROP = {"MIT", "GPL-3.0", "BSD-3-Clause"}

ART = re.compile(r'  <article class="app"[^>]*>.*?</article>\n', re.S)


def typo(s, i):
    """French typography: no-break spaces before double punctuation and inside guillemets."""
    if i != 1:
        return s
    return re.sub(r' ([:;?!»])', r'&nbsp;\1', s).replace('« ', '«&nbsp;')


def tr(key, i):
    return typo(T[key][i], i)


def card(block, i):
    m = re.search(r'<article class="app" id="([^"]+)"', block)
    name = re.search(r'<h2>(.*?)</h2>', block).group(1)
    key = m.group(1) if m else name
    meta = re.search(r'<p class="meta">(.*?)</p>', block, re.S).group(1)
    pkg = re.search(r'<code>([\w]+(?:\.[\w]+)+)</code>', meta)
    icon = ICON.get(key) or (pkg.group(1) if pkg else None)
    spans = [s for s in re.findall(r'<span>(.*?)</span>', meta) if s not in DROP]
    if key == "javana":
        spans = spans[:1]                                  # the sentence already says the source is closed
    links = re.findall(r'<(?:a|span) class="btn[^"]*"[^>]*>.*?</(?:a|span)>', block)
    links = [l for l in links if '/apt-repo/' not in l]    # the apt repository has its own block under #desktop
    out = []
    for l in links:
        l = l.replace('class="btn primary"', 'class="btn"')
        if key in READERS:
            l = re.sub(r' \([^<]*\)</a>', '</a>', l)
        if re.search(r'>(Source)</a>', l):
            l = l.replace('>Source<', f'>{T["source"][i]}<')
        out.append(l)
    h = ['  <article class="app"' + (f' id="{m.group(1)}"' if m else '') + (f' data-pkg="{pkg.group(1)}"' if pkg else '') + '>']
    if key == "les-meditations":
        h.append('    <a id="meditation"></a>')
    if icon:
        h.append(f'    <img class="icon" src="img/icons/{icon}.png" alt="" width="256" height="256" loading="lazy">')
    h += [f'    <h3>{name}</h3>', f'    <p class="what">{typo(WHAT[key][i], i)}</p>', '    <div class="links">']
    h += ['      ' + l for l in out]
    h += ['    </div>', '    <p class="meta">' + ''.join(f'<span>{s}</span>' for s in spans) + '</p>', '  </article>\n']
    return key, '\n'.join(h)


def section(t, sid):
    m = re.search(rf'<section class="platform[^"]*" id="{sid}">.*?\n</section>\n', t, re.S)
    return m.group(0)


def main():
    for page, i in PAGES.items():
        t = open(page, encoding="utf-8").read()
        cards = dict(card(b, i) for b in ART.findall(t))
        assert set(cards) == set(WHAT), set(cards) ^ set(WHAT)
        S = {s: section(t, s) for s in ("get", "readers", "also", "seniors", "android", "desktop", "tools", "extensions", "thinkbook", "more")}
        h2 = {s: re.search(r'<h2>(.*?)</h2>', b).group(1) for s, b in S.items()}

        def grid(keys, cls=""):
            return f'  <div class="apps{cls}">\n' + '\n'.join(cards[k] for k in keys) + '  </div>\n'

        def simple(sid, lede, keys):
            return f'<section class="platform" id="{sid}">\n  <h2>{h2[sid]}</h2>\n  <p class="lede">{lede}</p>\n\n{grid(keys)}</section>\n'

        def keep(sid, cls=""):
            """Same section, its cards gathered in one grid, its instructions folded."""
            b = S[sid]
            keys = [card(x, i)[0] for x in ART.findall(b)]
            b = ART.sub('', b)
            b = re.sub(r'  <section class="install">\n    <h3>(.*?)</h3>\n(.*?)  </section>\n',
                       r'  <details class="install">\n    <summary>\1</summary>\n\2  </details>\n', b, flags=re.S)
            b = re.sub(r'(  <p class="lede">.*?</p>\n)\n*', lambda m: m.group(1) + '\n' + grid(keys, cls) + '\n', b, count=1, flags=re.S)
            return re.sub(r'\n{3,}', '\n\n', b)

        android = [card(x, i)[0] for x in ART.findall(S["android"])]
        android = [k for k in android if k not in READERS]
        assert not set(android) & set(ALSO)
        fdroid = re.search(r'  <section class="way" id="fdroid">.*?  </section>\n', S["get"], re.S).group(0)
        fdroid = fdroid.replace('class="btn primary"', 'class="btn"')
        fdroid = re.sub(r' <small>\([^<]*\)</small></h3>', '</h3>', fdroid)
        apk_h = re.sub(r' <small>.*?</small>', '', re.search(r'id="apk">\s*<h3>(.*?)</h3>', S["get"], re.S).group(1))
        c = CODES[i]
        badges = (f'<p class="badges"><a href="{PLAY_DEV}&amp;hl={c}"><img src="img/badges/google-play-{c}.png" alt="{tr("play_alt", i)}" height="56"></a>'
                  f'<a href="{APPLE_DEV}"><img src="img/badges/app-store-{c}.svg" alt="{tr("apple_alt", i)}" height="56"></a></p>')
        get = (f'<section class="platform get" id="get">\n  <h2>{h2["get"]}</h2>\n  <p class="lede">{tr("get", i)}</p>\n\n  <div class="ways">\n'
               f'  <section class="way" id="play">\n    <h3>{T["stores_h"][i]}</h3>\n    <p>{tr("stores_p", i)}</p>\n'
               f'    <p class="stores"><a class="btn" href="{PLAY_DEV}&amp;hl={c}">Google Play</a> <a class="btn" href="{APPLE_DEV}">App Store</a></p>\n  </section>\n\n'
               f'{fdroid}\n  <section class="way" id="apk">\n    <h3>{apk_h}</h3>\n    <p>{tr("apk_p", i)}</p>\n  </section>\n  </div>\n</section>\n')

        manual = re.search(r'    <p class="manual">.*?</p>\n', t).group(0)
        phones = re.search(r'  <p class="phones">.*?</p>\n', t).group(0)
        rail = dict(re.findall(r'<li><a href="#(\w+)">(.*?)</a></li>', t))
        order = ["readers", "also", "seniors", "android", "get", "desktop", "tools", "extensions", "thinkbook", "more"]
        nav = f'<nav class="sections" aria-label="{re.search(chr(34)+"rail"+chr(34)+" aria-label="+chr(34)+"([^"+chr(34)+"]*)", t).group(1)}">\n' + \
              ''.join(f'  <a href="#{s}">{rail[s]}</a>\n' for s in order) + '</nav>\n'
        head = t[:t.index('<section class="hero">')]
        head = re.sub(r'    <a href="#\w+">[^<]*</a>\n', '', head)
        hero = (f'<section class="hero">\n  <div>\n    <h1>{T["h1"][i]}</h1>\n    <p class="lede">{tr("lede", i)}</p>\n'
                f'    {badges}\n{manual}  </div>\n{phones}</section>\n')
        body = [hero, nav,
                simple("readers", tr("readers", i), READERS),
                '<a id="others"></a>\n' + simple("also", tr("also", i), ALSO),
                keep("seniors"), simple("android", tr("android", i), android), get,
                keep("desktop"), keep("tools", " plain"), keep("extensions"), keep("thinkbook", " plain"), S["more"]]
        foot = (f'<footer class="site">\n  <p>{T["footer"][i]} · {T["written"][i]} <a href="https://claude.com/claude-code">Claude Code</a> · '
                f'<a href="https://github.com/funkypitt">github.com/funkypitt</a></p>\n</footer>\n</main>\n</body>\n</html>\n')
        open(page, "w", encoding="utf-8").write(head + '\n'.join(body) + '\n' + foot)
        print(page, len(cards), "cards")


if __name__ == "__main__":
    main()
