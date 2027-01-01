"""Builds the 4 home pages (en at root, pl/uk/ru in subfolders) from one template.
Run: python3 _build/gen_home.py  (from repo root)"""
import json, os, html, re
from home_intl import T_INTL
from version import VERSION, V, RELEASED
from guides import GUIDES
from guides_intl import LOCAL
import notif, news

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://seeffe.github.io/tajnik-app/'
PLAY = 'https://play.google.com/store/apps/details?id=pl.krolivets.tajnik'
LANGS = ['en', 'pl', 'uk', 'ru', 'de', 'es', 'pt-br']
HREFLANG = {l: 'pt-BR' if l == 'pt-br' else l for l in LANGS}
# Own screenshots and share image exist only for these; the others use the English ones until theirs are made.
SHOTS = {l for l in LANGS if l == 'en' or os.path.isdir(os.path.join(ROOT, 'img', l))}
GUIDES_H = {'pl': 'Poradniki', 'de': 'Ratgeber', 'es': 'Guías', 'pt-br': 'Guias'}  # languages with own guides (guides_intl.py)
LANG_LABEL = {'en': 'EN', 'pl': 'PL', 'uk': 'UA', 'ru': 'RU', 'de': 'DE', 'es': 'ES', 'pt-br': 'PT'}
OG_LOCALE = {'en': 'en_US', 'pl': 'pl_PL', 'uk': 'uk_UA', 'ru': 'ru_RU', 'de': 'de_DE', 'es': 'es_ES', 'pt-br': 'pt_BR'}
ANSWERS = [
    ('track-expenses-from-bank-notifications', 'Track expenses from bank notifications without linking your bank'),
    ('budget-app-without-bank-account', 'Budget app that works without linking your bank account'),
    ('budget-app-without-subscription', 'Budget app with a one-time purchase instead of a subscription'),
    ('offline-budget-app-android', 'Offline budget app for Android'),
    ('private-budget-app', 'Private budget app with no account and no data collection'),
    ('multi-currency-budget-app', 'Multi-currency budget app for expats, travellers and freelancers'),
    ('record-refund-in-budget-app', 'How to record a refund in a budget app'),
    ('credit-card-in-budget-app-without-bank-login', 'Track a credit card in a budget app without a bank login'),
    ('mint-alternative-without-bank-sync', 'Mint alternative without bank sync'),
    ('ynab-alternative-one-time-purchase', 'Budget app alternative to YNAB without a subscription'),
    ('expense-tracker-without-ads', 'Expense tracker without ads'),
    ('budget-app-with-stocks-and-crypto', 'Budget app that also tracks stocks, ETFs and crypto'),
    ('debt-tracker-app-android', 'App to track money you lent and borrowed'),
    ('travel-budget-app-offline', 'Offline travel budget app with a daily limit'),
    ('subscription-tracker-without-bank-account', 'Subscription tracker without linking your bank account'),
    ('how-much-can-i-spend-until-payday', 'App that shows how much you can spend a day until payday'),
] + [(g['slug'], g['title']) for g in GUIDES if g.get('needs') is None or g['needs'] in RELEASED]

T = {
'en': dict(
 title='Tajnik: offline budget app for Android with no bank linking',
 desc='Tajnik is a private budget and expense tracker for Android. No account, no bank connection, no ads, no server. Free with unlimited transactions; Pro is a one-time purchase, not a subscription.',
 h1='A budget app that keeps your money <em>to yourself</em>',
 lead='Tajnik is an offline budget and expense tracker for Android. No account, no bank login, no ads, no subscription. Your records are stored on your phone, and there is no server to send them to.',
 pills=['No bank linking', 'No sign-up', 'No server', 'Pay once for Pro'],
 cta='Get it on Google Play', note='Free · Android 8.0+ · English, Deutsch, Español, Français and 6 more languages',
 why_h='Why no bank sync?',
 why=[('Your data stays yours', 'No account and no server. Nothing to leak, nothing to sell, nothing that breaks when a bank connector stops working.'),
      ('A purchase you keep', 'Pro is bought once in Google Play. No monthly fee. If Pro ever goes away, every record you made stays visible and exportable.'),
      ('You actually notice spending', 'Adding an expense takes a few seconds. Typing it yourself is what makes you see where the money goes.')],
 feat_h='What it does',
 feat=[('Everyday budget', ['Income and expenses with categories, tags, notes and a photo of the receipt', 'Monthly budgets and savings goals', 'Payday to payday: Home shows how many days are left and about how much you can spend a day; a month can start on any day', 'Trip budget: pick the dates, see what is spent and how much is left per day', 'Recurring payments every week, 2 weeks, month or year, with reminders; Tajnik spots monthly subscriptions and offers to add them', 'Templates, split purchases, calculator in the amount field', 'Debts: who owes you and whom you owe, with partial returns']),
       ('Savings and investing', ['Two funds, Spending and Savings: a share of every income is set aside automatically', 'Stocks, ETFs and crypto: average price and profit', 'Savings calculator with inflation and tax', 'Your own funds for a business, renovation or family (Pro)']),
       ('Many currencies', ['Accounts in any currency', 'ECB and NBP exchange rates on the day of the transaction', 'Works offline; rates refresh once a day']),
       ('Safety', ['Daily automatic backup to a folder you choose', 'Copy to your own Google Drive, CSV export, restore from file', 'If the data fails to open, the app offers to restore a backup and keeps the old file', 'PIN or fingerprint lock']),
       ('Insight and comfort', ['Charts and period comparison', 'Spending forecast for the month, month summary, PDF report', '“+ Expense” tile in the phone\'s quick settings, home screen widgets', 'Light, dark and AMOLED themes', 'Bank statement import (Pro): CSV or Excel from mBank, PKO, ING, Millennium, Revolut and others, or the QFX, QBO and OFX files banks offer for Quicken and QuickBooks', 'Move from another app: history, accounts and categories from a CSV or Excel file']),
       ('Payments from bank notifications (Pro, beta)', ['Off until you switch it on in Settings → “Bank notifications”', 'Reads payment notifications of the bank apps you choose, on the phone only', 'A payment waits in “Sort”: one tap to record; a known shop records itself after 3 confirmations', 'No bank login, nothing is sent anywhere'])],
 shots_h='Screens', shots_alt=['Home screen with balances', 'Adding an expense', 'List of transactions', 'Budgets, goals and recurring payments', 'Spending charts'],
 price_h='Free and Pro', price_cols=['', 'Free, forever', 'Pro, one-time purchase'],
 price_rows=[('Transactions, categories, accounts', 'Unlimited', 'Unlimited'), ('Backups, CSV export, restore, PIN', 'Yes', 'Yes'), ('Moving from another app, daily amount until payday', 'Yes', 'Yes'),
             ('Currencies', '3', 'Unlimited'), ('Stocks, ETFs, crypto positions', '3', 'Unlimited'),
             ('Budgets and trips / recurring payments / goals', '1 / 2 / 1', 'Unlimited'), ('Open debts', '3', 'Unlimited'),
             ('Own funds', 'No', 'Yes'), ('Spending from bank notifications (beta)', 'No', 'Yes'),
             ('Widgets, PDF report, period comparison, bank statement import', 'No', 'Yes'), ('Accent colours and AMOLED theme', 'Default', 'All')],
 price_note='Pro is free for your first 7 days of use. The price is shown in Google Play in your currency. No ads, no analytics, no tracking in either version.',
 faq_h='Questions',
 faq=[('Is there a budget app that works without linking a bank account?', 'Yes, that is exactly what Tajnik is. You add transactions yourself in a few taps, or import a statement (CSV, Excel or QFX) from your bank (Pro). No bank login is ever asked for.'),
      ('Does Tajnik read my bank notifications?', 'Only if you switch on the optional Pro feature “Bank notifications” (beta), which is off by default. It reads payment notifications of the banking apps you choose and turns them into drafts that you confirm. It all happens on your phone and nothing is sent anywhere. It is not a bank connection.'),
      ('Can I track money I lent or borrowed?', 'Yes. Add a debt, pick who and how much, and record returns in parts, even in another currency. A debt is not an expense, so charts and budgets stay the same. Free has up to 3 open debts.'),
      ('Can I set a budget for a trip?', 'Yes. Pick the first and last day and, if you want, an amount. Expenses on those days are counted automatically, you untick what does not belong and add tickets bought earlier. Tajnik shows how much you can spend per day. In Free, a current or planned trip takes the place of the one free budget.'),
      ('Can Tajnik find my subscriptions?', 'Yes, among the expenses you have recorded. When the same payment shows up three months in a row, Tajnik offers to record it automatically from then on. Nothing is added until you confirm. It does not look into your bank and does not cancel subscriptions.'),
      ('How much can I spend a day until payday?', 'Add your salary to Plans → “Recurring payments” as income, and Home shows the days left and an amount per day. It takes the money in the fund your salary goes to and subtracts goals and recurring payments due before payday; tap the line to see the maths. If you are paid on the 10th, set Settings → “Start of the month” to 10, and budgets and charts run from payday to payday. All of this is free.'),
      ('Can I import a QFX, QBO or OFX file from my bank?', 'Yes, with Pro, which is free for your first 7 days of use. Download the file from your bank’s website (it may be labelled Quicken or QuickBooks), then in Tajnik open Settings → “Backups and data” → “Import from a bank or another app” → “Bank statement” and pick it. You check the result before it is saved, and importing the same file twice doubles nothing. To be honest about testing: this was checked on sample files published online, not yet on a fresh export from a US bank. If yours is read wrong, write to me.'),
      ('Can I bring my history from another budget app?', 'Yes, for free. Export a CSV or Excel (.xlsx) file from the old app, then in Tajnik open Settings → “Backups and data” → “Import from a bank or another app”. Operations, accounts, categories and transfers come over, and you see everything before it is saved. Checked with files from Monefy and Money Manager. <a href="switch-budget-app-keep-history/">Step by step</a>'),
      ('Does Tajnik have a subscription?', 'No. The free version is complete and stays free. Tajnik Pro is a one-time purchase through Google Play and is restored automatically on a new phone with the same Google account.'),
      ('Where is my data stored?', 'On your phone. I have no server and collect no data. You choose where backups go: a folder on the phone or your own Google Drive. If Android backup is turned on, Android may keep an encrypted copy in your own Google account; I have no access to it.'),
      ('Does it work offline?', 'Yes. The internet is only used to refresh exchange rates and prices once a day.'),
      ('Is it an alternative to Mint, YNAB or other subscription budget apps?', 'If you want a simple manual budget without a bank connection and without a monthly fee, yes. If you need automatic bank sync, Tajnik is not that app, on purpose; the optional notification import is a helper that saves drafts for you to confirm.'),
      ('In which countries is Tajnik available?', 'Worldwide on Google Play. The app is in English, Polish, Ukrainian, Russian, German, Spanish and Portuguese (Brazil) and works with any currency.'),
      ('Is there an iPhone version?', 'Not yet. Tajnik runs on Android 8.0 and later.'),
      ('Who makes it?', 'I\'m Maksym, a maintenance mechanic and automation student in Poznań, Poland. I build Tajnik in my free time. Write to me at tajnik.app@gmail.com, I read everything.')],
 ans_h='Looking for something specific?', ans_note='', facts_link='All facts about Tajnik in one file',
 try_h='Try it', privacy='Privacy policy', lang_nav='Language'),
'pl': dict(
 title='Tajnik: aplikacja do budżetu domowego bez łączenia z bankiem',
 desc='Tajnik to budżet domowy na Androida, który działa w całości na telefonie. Bez konta, bez logowania do banku, bez reklam i bez subskrypcji. Pro kupujesz raz.',
 h1='Budżet domowy, który <em>zostaje u Ciebie</em>',
 lead='Tajnik to prosta aplikacja do budżetu domowego na Androida. Bez konta, bez logowania do banku, bez reklam, bez subskrypcji. Wpisy są zapisane w telefonie, a serwera po prostu nie ma.',
 pills=['Bez łączenia z bankiem', 'Bez rejestracji', 'Bez serwera', 'Pro kupujesz raz'],
 cta='Pobierz z Google Play', note='Za darmo · Android 8.0+ · polski, English, Deutsch i 7 innych języków',
 why_h='Dlaczego bez łączenia z bankiem?',
 why=[('Twoje dane zostają u Ciebie', 'Nie ma konta ani serwera. Nie ma czego wykraść ani sprzedać, nic się nie psuje, gdy bank zmieni API.'),
      ('Zakup, który zostaje', 'Pro kupujesz raz w Google Play, bez opłat co miesiąc. Jeśli kiedyś stracisz Pro, wszystkie dane zostają widoczne i do eksportu.'),
      ('Naprawdę widzisz wydatki', 'Dodanie wydatku to kilka sekund. Właśnie to, że wpisujesz go sam, pokazuje, gdzie uciekają pieniądze.')],
 feat_h='Co potrafi',
 feat=[('Budżet na co dzień', ['Przychody i wydatki z kategoriami, tagami, notatkami i zdjęciem paragonu', 'Budżety na miesiąc i cele oszczędnościowe', 'Od wypłaty do wypłaty: ekran główny pokazuje, ile dni zostało i ile mniej więcej możesz wydawać dziennie; miesiąc może zaczynać się dowolnego dnia', 'Budżet na wyjazd: wybierasz daty i widzisz, ile już wydano i ile zostaje na dzień', 'Płatności cykliczne co tydzień, 2 tygodnie, miesiąc lub rok, z przypomnieniem; Tajnik zauważa comiesięczne subskrypcje i proponuje je dodać', 'Szablony, podział zakupu, kalkulator w polu kwoty', 'Długi: kto jest Ci winien i komu Ty, zwroty w częściach']),
       ('Oszczędzanie i inwestycje', ['Dwa fundusze, „Fundusz bieżący” i „Odłożone”: część każdego przychodu odkładasz automatycznie', 'Akcje, ETF-y i krypto: średnia cena i zysk', 'Kalkulator oszczędności z inflacją i podatkiem', 'Własne fundusze na firmę, remont czy rodzinę (Pro)']),
       ('Wiele walut', ['Konta w dowolnej walucie', 'Kursy NBP i EBC z dnia operacji', 'Działa offline, kursy odświeżają się raz dziennie']),
       ('Bezpieczeństwo', ['Codzienna automatyczna kopia do wybranego folderu', 'Kopia na własny Dysk Google, eksport CSV, przywracanie z pliku', 'Gdy dane się nie otworzą, aplikacja proponuje przywrócenie z kopii i nie usuwa starego pliku', 'PIN lub odcisk palca']),
       ('Analiza i wygoda', ['Wykresy i porównanie okresów', 'Prognoza wydatków na miesiąc, podsumowanie miesiąca, raport PDF', 'Kafelek „+ Wydatek” w górnym panelu telefonu, widżety', 'Motyw jasny, ciemny i AMOLED', 'Import wyciągu (Pro): CSV lub Excel z mBanku, PKO, ING, Millennium, Revoluta i innych, a także pliki QFX, QBO i OFX', 'Przenosiny z innej aplikacji: historia, konta i kategorie z pliku CSV lub Excel']),
       ('Płatności z powiadomień banku (Pro, beta)', ['Wyłączone, dopóki nie włączysz w Ustawienia → „Powiadomienia banków”', 'Czyta powiadomienia o płatnościach z wybranych aplikacji banków, tylko w telefonie', 'Płatność czeka w „Przypisz”: jedno dotknięcie i zapisana; znany sklep zapisuje się sam po 3 potwierdzeniach', 'Bez logowania do banku, nic nie jest wysyłane'])],
 shots_h='Ekrany', shots_alt=['Ekran główny z saldami', 'Dodawanie wydatku', 'Lista operacji', 'Budżety, cele i płatności cykliczne', 'Wykresy wydatków'],
 price_h='Darmowe i Pro', price_cols=['', 'Za darmo, na zawsze', 'Pro, jednorazowy zakup'],
 price_rows=[('Operacje, kategorie, konta', 'Bez limitu', 'Bez limitu'), ('Kopie, eksport CSV, przywracanie, PIN', 'Tak', 'Tak'), ('Przenosiny z innej aplikacji, kwota na dzień do wypłaty', 'Tak', 'Tak'),
             ('Waluty', '3', 'Bez limitu'), ('Akcje, ETF-y, krypto', '3', 'Bez limitu'),
             ('Budżety i wyjazdy / płatności cykliczne / cele', '1 / 2 / 1', 'Bez limitu'), ('Otwarte długi', '3', 'Bez limitu'),
             ('Własne fundusze', 'Nie', 'Tak'), ('Wydatki z powiadomień banku (beta)', 'Nie', 'Tak'),
             ('Widżety, raport PDF, porównanie okresów, import z banku', 'Nie', 'Tak'), ('Kolory akcentu i motyw AMOLED', 'Domyślny', 'Wszystkie')],
 price_note='Przez pierwsze 7 dni korzystania Pro jest gratis. Cenę zobaczysz w Google Play w swojej walucie. Bez reklam, analityki i śledzenia w obu wersjach.',
 faq_h='Pytania',
 faq=[('Czy jest aplikacja do budżetu domowego, która nie łączy się z bankiem?', 'Tak, właśnie taki jest Tajnik. Wydatki dodajesz sam w kilka sekund albo importujesz wyciąg: CSV, Excel lub QFX (Pro). Aplikacja nigdy nie pyta o login do banku.'),
      ('Czy Tajnik czyta powiadomienia z banku?', 'Tylko jeśli sam włączysz opcjonalną funkcję Pro „Powiadomienia banków” (beta), domyślnie wyłączoną. Czyta powiadomienia o płatnościach z wybranych aplikacji banków i robi z nich szkice, które potwierdzasz. Wszystko dzieje się w telefonie, nic nie jest wysyłane. To nie jest połączenie z bankiem.'),
      ('Czy mogę zapisać pożyczone pieniądze?', 'Tak. Dodajesz dług, wybierasz kto i ile, a zwroty zapisujesz w częściach, także w innej walucie. Dług nie jest wydatkiem, więc wykresy i budżety się nie zmieniają. Wersja darmowa ma do 3 otwartych długów.'),
      ('Czy mogę ustawić budżet na wyjazd?', 'Tak. Wybierasz pierwszy i ostatni dzień i, jeśli chcesz, kwotę. Wydatki z tych dni liczą się same, zbędne odznaczasz, a bilety kupione wcześniej dodajesz. Tajnik pokazuje, ile możesz wydawać dziennie. W wersji darmowej trwający lub planowany wyjazd zajmuje miejsce jednego darmowego budżetu.'),
      ('Czy Tajnik znajdzie moje subskrypcje?', 'Tak, wśród wydatków, które masz zapisane. Gdy ta sama płatność pojawia się trzeci miesiąc z rzędu, Tajnik proponuje zapisywać ją automatycznie. Nic się nie doda, dopóki nie potwierdzisz. Do banku nie zagląda i subskrypcji nie anuluje.'),
      ('Ile mogę wydawać dziennie do wypłaty?', 'Dodaj wypłatę w Plany → „Płatności cykliczne” jako przychód, a ekran główny pokaże, ile dni zostało i ile wychodzi na dzień. Liczą się pieniądze funduszu, na który przychodzi wypłata, minus cele i płatności cykliczne przed nią; dotknij wiersza, żeby zobaczyć obliczenie. Wypłata 10-go? Ustaw 10 w Ustawienia → „Początek miesiąca”, a budżety i wykresy będą liczyć od wypłaty do wypłaty. Wszystko za darmo.'),
      ('Czy mogę przenieść historię z innej aplikacji?', 'Tak, za darmo. Zapisz w starej aplikacji plik CSV lub Excel (.xlsx), a w Tajniku otwórz Ustawienia → „Kopie i dane” → „Import z banku lub innej aplikacji”. Przechodzą operacje, konta, kategorie i przelewy, a przed zapisaniem widzisz wszystko. Sprawdzone na plikach z Monefy i Money Manager.'),
      ('Czy Tajnik ma subskrypcję?', 'Nie. Wersja darmowa jest pełna i zostaje darmowa. Tajnik Pro to jednorazowy zakup w Google Play, na nowym telefonie wraca sam po zalogowaniu na to samo konto Google.'),
      ('Gdzie są moje dane?', 'W telefonie. Nie mam serwera i nie zbieram danych. Kopie zapisujesz do folderu w telefonie albo na swój Dysk Google. Jeśli masz włączoną kopię zapasową Androida, Android może trzymać zaszyfrowaną kopię na Twoim koncie Google; ja nie mam do niej dostępu.'),
      ('Czy działa bez internetu?', 'Tak. Internet służy tylko do odświeżenia kursów walut i cen raz dziennie.'),
      ('Czy Tajnik liczy po kursach NBP?', 'Tak. Waluty przelicza po kursach NBP i EBC z dnia operacji, także offline.'),
      ('Czy jest wersja na iPhone?', 'Jeszcze nie. Tajnik działa na Androidzie 8.0 i nowszym.'),
      ('Kto to robi?', 'Jestem Maksym, mechanik utrzymania ruchu i student automatyki z Poznania. Tajnika robię po godzinach. Pisz śmiało: tajnik.app@gmail.com.')],
 ans_h='Szczegółowe odpowiedzi (po angielsku)', ans_note='', facts_link='Wszystkie fakty o Tajniku w jednym pliku (EN)',
 try_h='Wypróbuj', privacy='Polityka prywatności', lang_nav='Język'),
'uk': dict(
 title='Tajnik: застосунок для домашнього бюджету без підключення банку',
 desc='Tajnik — облік витрат і домашній бюджет для Android. Без акаунта, без підключення банку, без реклами, без сервера. Безкоштовно без ліміту операцій; Pro купується один раз.',
 h1='Домашній бюджет, який <em>залишається у тебе</em>',
 lead='Tajnik — офлайн-облік бюджету й витрат для Android. Без акаунта, без входу в банк, без реклами, без підписки. Записи зберігаються в телефоні, а сервера просто немає.',
 pills=['Без підключення банку', 'Без реєстрації', 'Без сервера', 'Pro один раз і назавжди'],
 cta='Завантажити з Google Play', note='Безкоштовно · Android 8.0+ · українська, English, polski та ще 7 мов',
 why_h='Чому без підключення банку?',
 why=[('Твої дані залишаються в тебе', 'Немає акаунта й сервера. Нічого не вкрадуть і не продадуть, нічого не зламається, коли банк змінить API.'),
      ('Покупка, яка залишається', 'Pro купується один раз у Google Play, без щомісячної оплати. Якщо Pro колись зникне, усі записи залишаться видимими й доступними для експорту.'),
      ('Ти справді бачиш витрати', 'Додати витрату — кілька секунд. Саме те, що вписуєш її сам, показує, куди йдуть гроші.')],
 feat_h='Що вміє',
 feat=[('Бюджет на щодень', ['Доходи й витрати з категоріями, мітками, нотатками та фото чека', 'Бюджети на місяць і цілі заощаджень', 'Від зарплати до зарплати: на Головній видно, скільки днів лишилося й скільки приблизно можна витрачати на день; місяць може починатися з будь-якого числа', 'Бюджет на поїздку: вибираєш дати й бачиш, скільки витрачено і скільки лишається на день', 'Регулярні платежі раз на тиждень, 2 тижні, місяць або рік, з нагадуванням; Tajnik помічає щомісячні підписки й пропонує їх додати', 'Шаблони, розподіл покупки, калькулятор у полі суми', 'Борги: хто винен тобі і кому винен ти, повернення частинами']),
       ('Заощадження та інвестиції', ['Два фонди, «Загальний» і «Відкладені»: частина кожного доходу відкладається автоматично', 'Акції, ETF і крипта: середня ціна й прибуток', 'Калькулятор заощаджень з інфляцією та податком', 'Власні фонди на бізнес, ремонт чи сім’ю (Pro)']),
       ('Багато валют', ['Рахунки в будь-якій валюті, зокрема гривні', 'Курси ЄЦБ і НБП на день операції', 'Працює офлайн, курси оновлюються раз на день']),
       ('Безпека', ['Щоденна автоматична копія в обрану папку', 'Копія на свій Google Диск, експорт CSV, відновлення з файлу', 'Якщо дані не відкрилися, застосунок пропонує відновити їх з копії, а старий файл не видаляє', 'PIN-код або відбиток пальця']),
       ('Аналітика і зручність', ['Графіки й порівняння періодів', 'Прогноз витрат на місяць, підсумок місяця, PDF-звіт', 'Плитка «+ Витрата» у шторці телефона, віджети', 'Світла, темна й AMOLED теми', 'Імпорт виписки (Pro): CSV або Excel з mBank, PKO, ING, Millennium, Revolut та інших, а також файли QFX, QBO й OFX', 'Переїзд з іншого застосунку: історія, рахунки й категорії з файлу CSV або Excel']),
       ('Оплати зі сповіщень банку (Pro, бета)', ['Вимкнено, доки не ввімкнеш у Налаштування → «Сповіщення банків»', 'Читає сповіщення про оплати з обраних застосунків банків, лише в телефоні', 'Оплата чекає в «Розібрати»: один натиск і записано; знайомий магазин записується сам після 3 підтверджень', 'Без входу в банк, нічого не надсилається'])],
 shots_h='Екрани', shots_alt=['Головний екран із залишками', 'Додавання витрати', 'Список операцій', 'Бюджети, цілі й регулярні платежі', 'Графіки витрат'],
 price_h='Безкоштовно і Pro', price_cols=['', 'Безкоштовно, назавжди', 'Pro, одноразова покупка'],
 price_rows=[('Операції, категорії, рахунки', 'Без ліміту', 'Без ліміту'), ('Копії, експорт CSV, відновлення, PIN', 'Так', 'Так'), ('Переїзд з іншого застосунку, сума на день до зарплати', 'Так', 'Так'),
             ('Валюти', '3', 'Без ліміту'), ('Акції, ETF, крипта', '3', 'Без ліміту'),
             ('Бюджети й поїздки / регулярні платежі / цілі', '1 / 2 / 1', 'Без ліміту'), ('Відкриті борги', '3', 'Без ліміту'),
             ('Власні фонди', 'Ні', 'Так'), ('Витрати зі сповіщень банку (бета)', 'Ні', 'Так'),
             ('Віджети, PDF-звіт, порівняння періодів, імпорт з банку', 'Ні', 'Так'), ('Кольори акценту й тема AMOLED', 'Стандартний', 'Усі')],
 price_note='Перші 7 днів користування Pro безкоштовний. Ціну видно в Google Play у твоїй валюті. Без реклами, аналітики й стеження в обох версіях.',
 faq_h='Питання',
 faq=[('Чи є застосунок для бюджету, який не підключається до банку?', 'Так, саме такий Tajnik. Витрати додаєш сам за кілька секунд або імпортуєш виписку: CSV, Excel чи QFX (Pro). Логін від банку застосунок ніколи не просить.'),
      ('Чи читає Tajnik сповіщення банку?', 'Лише якщо ти сам увімкнеш необов’язкову функцію Pro «Сповіщення банків» (бета), вона вимкнена за замовчуванням. Вона читає сповіщення про оплати з обраних застосунків банків і робить із них чернетки, які ти підтверджуєш. Усе відбувається в телефоні, нічого не надсилається. Це не підключення до банку.'),
      ('Чи можу я записати борги?', 'Так. Додаєш борг, обираєш, хто і скільки, а повернення записуєш частинами, навіть в іншій валюті. Борг не є витратою, тож графіки й бюджети не змінюються. У безкоштовній версії до 3 відкритих боргів.'),
      ('Чи можна задати бюджет на поїздку?', 'Так. Вибираєш перший і останній день і, якщо хочеш, суму. Витрати за ці дні рахуються самі, із зайвого знімаєш галочку, а квитки, куплені раніше, додаєш. Tajnik показує, скільки можна витрачати на день. У безкоштовній версії поточна чи запланована поїздка займає місце одного безкоштовного бюджету.'),
      ('Чи знайде Tajnik мої підписки?', 'Так, серед витрат, які в тебе записані. Коли той самий платіж повторюється третій місяць поспіль, Tajnik пропонує записувати його автоматично. Нічого не додається, доки ти не підтвердиш. У банк він не заглядає і підписки не скасовує.'),
      ('Скільки можна витрачати на день до зарплати?', 'Додай зарплату в Плани → «Регулярні платежі» як дохід, і Головна покаже, скільки днів лишилося й скільки виходить на день. Рахуються гроші фонду, куди приходить зарплата, мінус цілі та регулярні платежі до неї; натисни на рядок, щоб побачити розрахунок. Зарплата 10-го? Постав 10 у Налаштування → «Початок місяця», і бюджети з графіками рахуватимуть від зарплати до зарплати. Усе це безкоштовно.'),
      ('Чи можна перенести історію з іншого застосунку?', 'Так, безкоштовно. Збережи у старому застосунку файл CSV або Excel (.xlsx), а в Tajnik відкрий Налаштування → «Копії й дані» → «Імпорт з банку або іншого застосунку». Переходять операції, рахунки, категорії та перекази, і до збереження видно все. Перевірено на файлах Monefy і Money Manager.'),
      ('Чи є в Tajnik підписка?', 'Ні. Безкоштовна версія повноцінна й залишається безкоштовною. Tajnik Pro — одноразова покупка в Google Play, на новому телефоні відновлюється сама з тим самим акаунтом Google.'),
      ('Де зберігаються мої дані?', 'У телефоні. У мене немає сервера, я не збираю дані. Копії зберігаєш у папку на телефоні або на свій Google Диск. Якщо ввімкнена резервна копія Android, Android може зберігати зашифровану копію у твоєму акаунті Google; доступу до неї я не маю.'),
      ('Чи працює без інтернету?', 'Так. Інтернет потрібен лише, щоб раз на день оновити курси валют і ціни.'),
      ('Чи підходить для українців за кордоном?', 'Так. Можна вести рахунки у гривні та в місцевій валюті одночасно, курси НБП і ЄЦБ підтягуються самі, інтерфейс українською.'),
      ('Чи є версія для iPhone?', 'Поки що ні. Tajnik працює на Android 8.0 і новіших.'),
      ('Хто його робить?', 'Я Максим, механік з обслуговування обладнання та студент автоматики в Познані. Роблю Tajnik у вільний час. Пиши: tajnik.app@gmail.com.')],
 ans_h='Детальні відповіді (англійською)', ans_note='', facts_link='Усі факти про Tajnik в одному файлі (EN)',
 try_h='Спробуй', privacy='Політика конфіденційності', lang_nav='Мова'),
'ru': dict(
 title='Tajnik: приложение для домашнего бюджета без подключения банка',
 desc='Tajnik — учёт расходов и домашний бюджет для Android. Без аккаунта, без подключения банка, без рекламы, без сервера. Бесплатно без лимита операций; Pro покупается один раз.',
 h1='Домашний бюджет, который <em>остаётся у тебя</em>',
 lead='Tajnik — офлайн-учёт бюджета и расходов для Android. Без аккаунта, без входа в банк, без рекламы, без подписки. Записи хранятся в телефоне, а сервера просто нет.',
 pills=['Без подключения банка', 'Без регистрации', 'Без сервера', 'Pro один раз и навсегда'],
 cta='Скачать в Google Play', note='Бесплатно · Android 8.0+ · русский, English, polski и ещё 7 языков',
 why_h='Почему без подключения банка?',
 why=[('Твои данные остаются у тебя', 'Нет аккаунта и сервера. Нечего украсть и продать, ничего не ломается, когда банк меняет API.'),
      ('Покупка, которая остаётся', 'Pro покупается один раз в Google Play, без ежемесячной оплаты. Если Pro когда-нибудь пропадёт, все записи останутся видны и доступны для экспорта.'),
      ('Ты правда видишь расходы', 'Добавить расход — пара секунд. Именно то, что вписываешь его сам, показывает, куда уходят деньги.')],
 feat_h='Что умеет',
 feat=[('Бюджет на каждый день', ['Доходы и расходы с категориями, метками, заметками и фото чека', 'Бюджеты на месяц и цели накоплений', 'От зарплаты до зарплаты: на Главной видно, сколько дней осталось и сколько примерно можно тратить в день; месяц может начинаться с любого числа', 'Бюджет на поездку: выбираешь даты и видишь, сколько потрачено и сколько остаётся на день', 'Регулярные платежи раз в неделю, 2 недели, месяц или год, с напоминанием; Tajnik замечает ежемесячные подписки и предлагает их добавить', 'Шаблоны, разделение покупки, калькулятор в поле суммы', 'Долги: кто должен тебе и кому должен ты, возвраты частями']),
       ('Накопления и инвестиции', ['Два фонда, «Общий» и «Отложенные»: часть каждого дохода откладывается автоматически', 'Акции, ETF и крипта: средняя цена и прибыль', 'Калькулятор накоплений с инфляцией и налогом', 'Свои фонды на бизнес, ремонт или семью (Pro)']),
       ('Много валют', ['Счета в любой валюте: рубли, тенге, доллары, евро и другие', 'Курсы ЕЦБ и NBP на день операции', 'Работает офлайн, курсы обновляются раз в день']),
       ('Безопасность', ['Ежедневная автоматическая копия в выбранную папку', 'Копия на свой Google Диск, экспорт CSV, восстановление из файла', 'Если данные не открылись, приложение предлагает вернуть их из копии, а старый файл не удаляет', 'PIN-код или отпечаток пальца']),
       ('Аналитика и удобство', ['Графики и сравнение периодов', 'Прогноз расходов на месяц, итоги месяца, PDF-отчёт', 'Плитка «+ Расход» в шторке телефона, виджеты', 'Светлая, тёмная и AMOLED темы', 'Импорт выписки (Pro): CSV или Excel из mBank, PKO, ING, Millennium, Revolut и других, а также файлы QFX, QBO и OFX', 'Переезд из другого приложения: история, счета и категории из файла CSV или Excel']),
       ('Оплаты из уведомлений банка (Pro, бета)', ['Выключено, пока не включишь в Настройки → «Уведомления банков»', 'Читает уведомления об оплатах из выбранных приложений банков, только в телефоне', 'Оплата ждёт в «Разобрать»: одно нажатие и записано; знакомый магазин пишется сам после 3 подтверждений', 'Без входа в банк, ничего не отправляется'])],
 shots_h='Экраны', shots_alt=['Главный экран с остатками', 'Добавление расхода', 'Список операций', 'Бюджеты, цели и регулярные платежи', 'Графики расходов'],
 price_h='Бесплатно и Pro', price_cols=['', 'Бесплатно, навсегда', 'Pro, разовая покупка'],
 price_rows=[('Операции, категории, счета', 'Без лимита', 'Без лимита'), ('Копии, экспорт CSV, восстановление, PIN', 'Да', 'Да'), ('Переезд из другого приложения, сумма в день до зарплаты', 'Да', 'Да'),
             ('Валюты', '3', 'Без лимита'), ('Акции, ETF, крипта', '3', 'Без лимита'),
             ('Бюджеты и поездки / регулярные платежи / цели', '1 / 2 / 1', 'Без лимита'), ('Открытые долги', '3', 'Без лимита'),
             ('Свои фонды', 'Нет', 'Да'), ('Траты из уведомлений банка (бета)', 'Нет', 'Да'),
             ('Виджеты, PDF-отчёт, сравнение периодов, импорт из банка', 'Нет', 'Да'), ('Цвета акцента и тема AMOLED', 'Стандартный', 'Все')],
 price_note='Первые 7 дней пользования Pro бесплатен. Цену видно в Google Play в твоей валюте. Без рекламы, аналитики и слежки в обеих версиях.',
 faq_h='Вопросы',
 faq=[('Есть ли приложение для бюджета, которое не подключается к банку?', 'Да, именно такое Tajnik. Расходы добавляешь сам за пару секунд или импортируешь выписку: CSV, Excel или QFX (Pro). Логин от банка приложение никогда не спрашивает.'),
      ('Читает ли Tajnik уведомления банка?', 'Только если ты сам включишь необязательную функцию Pro «Уведомления банков» (бета), по умолчанию она выключена. Она читает уведомления об оплатах из выбранных приложений банков и делает из них черновики, которые ты подтверждаешь. Всё происходит в телефоне, ничего не отправляется. Это не подключение к банку.'),
      ('Можно ли записывать долги?', 'Да. Добавляешь долг, выбираешь, кто и сколько, а возвраты пишешь частями, даже в другой валюте. Долг не расход, поэтому графики и бюджеты не меняются. В бесплатной версии до 3 открытых долгов.'),
      ('Можно ли задать бюджет на поездку?', 'Да. Выбираешь первый и последний день и, если хочешь, сумму. Траты за эти дни считаются сами, с лишнего снимаешь галочку, а билеты, купленные раньше, добавляешь. Tajnik показывает, сколько можно тратить в день. В бесплатной версии текущая или будущая поездка занимает место одного бесплатного бюджета.'),
      ('Найдёт ли Tajnik мои подписки?', 'Да, среди трат, которые у тебя записаны. Когда один и тот же платёж повторяется третий месяц подряд, Tajnik предлагает записывать его автоматически. Ничего не добавится, пока ты не подтвердишь. В банк он не заглядывает и подписки не отменяет.'),
      ('Сколько можно тратить в день до зарплаты?', 'Добавь зарплату в Планы → «Регулярные платежи» как доход, и Главная покажет, сколько дней осталось и сколько выходит в день. Считаются деньги фонда, куда приходит зарплата, минус цели и регулярные платежи до неё; нажми на строку, чтобы увидеть расчёт. Зарплата 10-го? Поставь 10 в Настройки → «Начало месяца», и бюджеты с графиками будут считать от зарплаты до зарплаты. Всё это бесплатно.'),
      ('Можно ли перенести историю из другого приложения?', 'Да, бесплатно. Сохрани в старом приложении файл CSV или Excel (.xlsx), а в Tajnik открой Настройки → «Копии и данные» → «Импорт из банка или другого приложения». Переходят операции, счета, категории и переводы, и до сохранения видно всё. Проверено на файлах Monefy и Money Manager.'),
      ('Есть ли в Tajnik подписка?', 'Нет. Бесплатная версия полноценная и остаётся бесплатной. Tajnik Pro — разовая покупка в Google Play, на новом телефоне восстанавливается сама с тем же аккаунтом Google.'),
      ('Где хранятся мои данные?', 'В телефоне. У меня нет сервера, я не собираю данные. Копии сохраняешь в папку на телефоне или на свой Google Диск. Если включена резервная копия Android, Android может хранить зашифрованную копию в твоём аккаунте Google; доступа к ней у меня нет.'),
      ('Работает ли без интернета?', 'Да. Интернет нужен только, чтобы раз в день обновить курсы валют и цены.'),
      ('Подходит ли для Казахстана, Беларуси и других стран?', 'Да. Приложение работает с любой валютой, включая тенге и белорусский рубль, интерфейс на русском. Скачивание бесплатное во всех странах, где работает Google Play.'),
      ('Есть ли версия для iPhone?', 'Пока нет. Tajnik работает на Android 8.0 и новее.'),
      ('Кто его делает?', 'Я Максим, механик по обслуживанию оборудования и студент автоматики из Познани. Делаю Tajnik в свободное время. Пиши: tajnik.app@gmail.com.')],
 ans_h='Подробные ответы (на английском)', ans_note='', facts_link='Все факты о Tajnik в одном файле (EN)',
 try_h='Попробуй', privacy='Политика конфиденциальности', lang_nav='Язык'),
}

T.update(T_INTL)
news.apply(T, notif.NOTIF)
notif.apply(T)

def url(lang):
    return BASE if lang == 'en' else BASE + lang + '/'

def build(lang):
    t = T[lang]
    up = '' if lang == 'en' else '../'
    shot_dir = lang + '/' if lang != 'en' and lang in SHOTS else ''
    img = up + 'img/' + shot_dir
    ogimg = BASE + 'img/og-' + lang + '.jpg'
    assert os.path.exists(os.path.join(ROOT, 'img', 'og-' + lang + '.jpg')), 'no share image for ' + lang
    play = lambda c: PLAY + '&amp;hl=' + HREFLANG[lang] + '&amp;referrer=utm_source%3Dwebsite%26utm_campaign%3D' + c + '_' + lang
    alts = ''.join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(l)}">\n' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}">\n'
    ogalt = ''.join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">\n' for l in LANGS if l != lang)
    nav = ''.join(f'<a href="{up}{"" if l=="en" else l+"/"}" hreflang="{HREFLANG[l]}"' + (' aria-current="page"' if l == lang else '') + f'>{LANG_LABEL[l]}</a>' for l in LANGS)
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Tajnik",
           "alternateName": ["Tajnik: Budget & Savings", "Tajnik — budżet i oszczędności", "Tajnik — бюджет і заощадження", "Tajnik — бюджет и накопления", "Тайник", "Tajnik – Budget & Sparen", "Tajnik: presupuesto y ahorro", "Tajnik: orçamento e poupança"],
           "description": html.unescape(t['desc']), "inLanguage": HREFLANG[lang],
           "availableLanguage": [HREFLANG[l] for l in LANGS],
           "countriesSupported": "Worldwide, wherever Google Play is available",
           "operatingSystem": "Android 8.0 or later", "applicationCategory": "FinanceApplication",
           "applicationSubCategory": "Budget planner, expense tracker, personal finance",
           "keywords": "budget app, expense tracker, expenses from bank notifications, offline budget, no bank linking, no subscription, one-time purchase, private, multi-currency, budżet domowy, бюджет, учёт расходов, облік витрат",
           "url": url(lang), "downloadUrl": PLAY, "installUrl": PLAY, "image": BASE + "img/icon-512.png",
           "screenshot": [BASE + 'img/' + shot_dir + n + '.webp' for n in ['1-home', '6-notifications', '5-expense', '2-operations', '3-plans', '4-charts']],
           "softwareVersion": VERSION,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download; optional one-time Pro purchase"},
           "author": {"@type": "Person", "name": "Maksym Krolivets", "address": {"@type": "PostalAddress", "addressLocality": "Poznań", "addressCountry": "PL"}},
           "publisher": {"@type": "Person", "name": "Maksym Krolivets", "email": "tajnik.app@gmail.com"},
           "sameAs": ["https://github.com/seeffe/tajnik-app", PLAY]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HREFLANG[lang],
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in t['faq']]}
    why = ''.join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t['why'])
    feat = ''.join(f'<div class="card"><h3>{h}</h3><ul>' + ''.join(f'<li>{li}</li>' for li in items) + '</ul></div>' for h, items in t['feat'])
    order = ['1-home', '5-expense', '2-operations', '3-plans', '4-charts']
    alt_by = dict(zip(['1-home', '5-expense', '2-operations', '3-plans', '4-charts'], t['shots_alt']))
    shots = ''.join(f'<img src="{img}{n}.webp?v={V}" width="540" height="1080" loading="lazy" alt="{alt_by[n]}">' for n in order)
    own = next((g['slug'] for g in LOCAL if g['lang'] == lang and g['key'] == 'notif'), None)
    more = own + '/' if own else up + 'track-expenses-from-bank-notifications/'
    cols = t['price_cols']
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td class="yes">{c}</td></tr>' for a, b, c in t['price_rows'])
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a.replace("tajnik.app@gmail.com", "<a href=\"mailto:tajnik.app@gmail.com\">tajnik.app@gmail.com</a>")}</p></details>' for i, (q, a) in enumerate(t['faq']))
    ans = ''.join(f'<li><a href="{up}{s}/" hreflang="en">{title}</a></li>' for s, title in ANSWERS)
    local = ''.join(f'<li><a href="{g["slug"]}/">{g["title"]}</a></li>' for g in LOCAL if g['lang'] == lang)
    local = f'<section id="guides"><h2>{GUIDES_H[lang]}</h2><ul>{local}</ul></section>\n    ' if local else ''
    return f'''<!doctype html>
<html lang="{HREFLANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url(lang)}">
{alts}<link rel="icon" href="{up}img/favicon.png">
<link rel="apple-touch-icon" href="{up}img/icon-192.png">
<meta name="theme-color" content="#0b1414">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tajnik">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{ogalt}<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{ogimg}">
<meta property="og:url" content="{url(lang)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-play-app" content="app-id=pl.krolivets.tajnik">
<link rel="stylesheet" href="{up}style.css?v={V}">
<script type="application/ld+json">{json.dumps(app, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
  <header class="top">
    <a class="brand" href="{up or './'}"><img src="{up}img/icon-192.png" alt="" width="36" height="36">Tajnik</a>
    <nav class="lang" aria-label="{t['lang_nav']}">{nav}</nav>
  </header>
  <main>
    <div class="hero">
      <div>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <ul class="pills">{''.join(f'<li>{p}</li>' for p in t['pills'])}</ul>
        <a class="cta" href="{play('landing')}">{t['cta']}</a>
        <p class="note">{t['note']}</p>
      </div>
      <img class="phone" src="{img}1-home.webp?v={V}" width="540" height="1080" alt="{t['shots_alt'][0]}">
    </div>
    {notif.section(lang, img, more, V)}<section id="why"><h2>{t['why_h']}</h2><div class="grid">{why}</div></section>
    <section id="features"><h2>{t['feat_h']}</h2><div class="grid">{feat}</div></section>
    <section id="screens"><h2>{t['shots_h']}</h2><div class="shots">{shots}</div></section>
    <section id="pricing"><h2>{t['price_h']}</h2>
      <div class="tablewrap"><table><tr><th>{cols[0]}</th><th>{cols[1]}</th><th>{cols[2]}</th></tr>{rows}</table></div>
      <p class="note">{t['price_note']}</p></section>
    <section id="faq"><h2>{t['faq_h']}</h2>{faq}</section>
    {local}<section id="answers"><h2>{t['ans_h']}</h2><ul>{ans}<li><a href="{up}facts.md">{t['facts_link']}</a></li></ul></section>
    <section id="get"><h2>{t['try_h']}</h2><a class="cta" href="{play('landing_bottom')}">{t['cta']}</a></section>
  </main>
  <footer>Tajnik · Maksym Krolivets · <a href="https://seeffe.github.io/tajnik-privacy/">{t['privacy']}</a> · <a href="mailto:tajnik.app@gmail.com">tajnik.app@gmail.com</a><br>Google Play is a trademark of Google LLC.</footer>
</div>
</body>
</html>
'''

for lang in LANGS:
    d = ROOT if lang == 'en' else os.path.join(ROOT, lang)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(build(lang))
print('built', LANGS)
