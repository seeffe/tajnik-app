"""The main feature, spending from bank notifications: the block under the hero and the opening texts of the home page.
Facts to keep in step with the app: Pro, beta, off by default; mBank and PKO checked on many real notifications,
PeoPay, Erste, Privat24 and NovaPay on a few, everything else not checked (1.0.18 reads many banks of the US, Germany, Spain, Brazil, Italy from examples published online). Update `banks` when that changes.
h1 / lead / desc / pill / why replace the texts of gen_home.py; German, Spanish and Brazilian pages keep their own h1
until a bank from those countries is checked."""

NOTIF = {
'en': dict(
 h1='Your bank pings you. <em>Tajnik writes it down.</em>',
 lead='Tajnik is an offline budget app for Android. It turns your bank app’s payment notifications into expenses, on your phone and without a bank login (Pro, beta). Or type them in yourself for free. No account, no ads, no subscription.',
 desc='Offline budget app for Android that records expenses from your bank’s notifications, with no bank login (Pro, beta). No account, no ads, no server. Free with unlimited transactions; Pro is a one-time purchase.',
 pill='Expenses from bank notifications',
 why=('You still see every expense', 'A payment from a new shop waits for your tap, so you notice where the money goes. Adding one by hand takes a few seconds.'),
 h='Expenses from bank notifications', tag='Pro · beta · free for your first 7 days of use',
 steps=[('You pay by card.', 'Your bank app shows its usual notification.'),
        ('Tajnik reads it on the phone.', 'It takes the amount and the shop and puts them in “Sort”. No bank login, nothing is sent anywhere.'),
        ('One tap and it’s recorded.', 'After 3 confirmations the same shop records itself. A declined payment is skipped, and the bank plus Google Wallet make one entry, not two.')],
 banks='Checked well so far: mBank and PKO, on many real notifications. Other banks may be read wrongly: US banks are read from examples published online, not checked on real notifications yet. It is off until you switch it on, and a notification you swipe away before Tajnik reads it is lost.',
 ask_h='Is your bank missing? Help me add it',
 ask='Banks don’t publish what their notifications look like, so I need real ones. Switch the feature on, pay as usual, and if something is read wrong, tap “Bank read wrong? Report” under that payment. It opens an email where Tajnik masks card digits, balance and names. Look it over before you send it and delete anything private that is left. A screenshot of the notification works too: cover the card number and names, and tell me the bank and country.',
 ask_btn='Send a bank notification', subject='Bank notification', more='How it works in detail',
 alt='A bank notification and the expense Tajnik made from it (the bank is made up)',
 faq_add=' Checked well with mBank and PKO so far; US banks are not checked on real notifications yet.'),
'pl': dict(
 h1='Bank wysyła powiadomienie. <em>Tajnik zapisuje wydatek.</em>',
 lead='Tajnik to budżet domowy na Androida. Zamienia powiadomienia banku o płatnościach w gotowe wydatki, w telefonie i bez logowania do banku (Pro, beta). Możesz też wpisywać je sam, za darmo. Bez konta, bez reklam, bez subskrypcji.',
 desc='Budżet domowy na Androida, który zapisuje wydatki z powiadomień banku, bez logowania do banku (Pro, beta). Bez konta, reklam i subskrypcji. Darmowy bez limitu operacji, Pro kupujesz raz.',
 pill='Wydatki z powiadomień banku',
 why=('Nadal widzisz każdy wydatek', 'Płatność w nowym sklepie czeka na Twoje dotknięcie, więc widzisz, gdzie uciekają pieniądze. Ręczne dodanie to kilka sekund.'),
 h='Wydatki z powiadomień banku', tag='Pro · beta · gratis przez pierwsze 7 dni korzystania',
 steps=[('Płacisz kartą lub BLIKIEM.', 'Aplikacja banku pokazuje zwykłe powiadomienie.'),
        ('Tajnik czyta je w telefonie.', 'Bierze kwotę i sklep i wkłada do „Przypisz”. Bez logowania do banku, nic nie jest wysyłane.'),
        ('Jedno dotknięcie i zapisane.', 'Po 3 potwierdzeniach ten sam sklep zapisuje się sam. Odrzucona płatność jest pomijana, a bank i Portfel Google dają jeden wpis, nie dwa.')],
 banks='Dobrze sprawdzone są mBank i PKO, na wielu prawdziwych powiadomieniach. PeoPay i Erste tylko na kilku, inne banki jeszcze nie, więc mogą być odczytane źle. Funkcja jest wyłączona, dopóki jej nie włączysz. Powiadomienia usuniętego, zanim Tajnik je przeczyta, nie da się odzyskać.',
 ask_h='Nie ma Twojego banku? Pomóż go dodać',
 ask='Banki nie publikują, jak wyglądają ich powiadomienia, więc potrzebuję prawdziwych. Włącz funkcję, płać jak zwykle, a gdy coś zostanie odczytane źle, dotknij „Bank odczytany źle? Zgłoś” pod tą płatnością. Otworzy się mail, w którym Tajnik zakrywa cyfry karty, saldo i nazwiska. Przejrzyj go przed wysłaniem i usuń, jeśli zostało coś prywatnego. Może być też zrzut samego powiadomienia: zakryj numer karty i nazwiska, dopisz nazwę banku.',
 ask_btn='Wyślij powiadomienie banku', subject='Powiadomienie banku', more='Jak to działa, dokładnie',
 alt='Powiadomienie banku i wydatek, który zrobił z niego Tajnik (bank jest zmyślony)',
 faq_add=' Dobrze sprawdzone są na razie mBank i PKO.'),
'uk': dict(
 h1='Банк надсилає сповіщення. <em>Tajnik записує витрату.</em>',
 lead='Tajnik — домашній бюджет для Android. Він перетворює сповіщення банку про оплати на готові витрати, у телефоні й без входу в банк (Pro, бета). Або вписуй їх сам, безкоштовно. Без акаунта, без реклами, без підписки.',
 desc='Домашній бюджет для Android, який записує витрати зі сповіщень банку без входу в банк (Pro, бета). Без акаунта, реклами й підписки. Безкоштовно без ліміту операцій, Pro купується один раз.',
 pill='Витрати зі сповіщень банку',
 why=('Ти однаково бачиш кожну витрату', 'Оплата в новому магазині чекає на твій дотик, тож видно, куди йдуть гроші. Додати витрату вручну — кілька секунд.'),
 h='Витрати зі сповіщень банку', tag='Pro · бета · безкоштовно перші 7 днів користування',
 steps=[('Платиш карткою.', 'Застосунок банку показує звичайне сповіщення.'),
        ('Tajnik читає його в телефоні.', 'Бере суму й магазин і кладе в «Розібрати». Без входу в банк, нічого не надсилається.'),
        ('Один дотик, і записано.', 'Після 3 підтверджень той самий магазин записується сам. Відхилена оплата пропускається, а банк і Google Гаманець дають один запис, а не два.')],
 banks='Добре перевірені польські mBank і PKO, на багатьох справжніх сповіщеннях. Приват24 і NovaPay лише на кількох, monobank та інші ще ні, тож можуть читатися неправильно. Функція вимкнена, доки ти її не ввімкнеш. Сповіщення, яке змахнули до того, як Tajnik його прочитав, відновити не можна.',
 ask_h='Немає твого банку? Допоможи його додати',
 ask='Банки не публікують, як виглядають їхні сповіщення, тому потрібні справжні. Увімкни функцію, плати як завжди, а якщо щось прочитано неправильно, натисни «Банк зрозуміло неправильно? Повідомити» під цією оплатою. Відкриється лист, де Tajnik приховує цифри картки, залишок та імена. Переглянь його перед відправкою і видали, якщо лишилося щось особисте. Можна й скріншот самого сповіщення: закрий номер картки та імена, напиши назву банку.',
 ask_btn='Надіслати сповіщення банку', subject='Сповіщення банку', more='Детально, як це працює (англійською)',
 alt='Сповіщення банку і витрата, яку зробив з нього Tajnik (банк вигаданий)',
 faq_add=' Добре перевірені поки що mBank і PKO.'),
'ru': dict(
 h1='Банк присылает уведомление. <em>Tajnik записывает трату.</em>',
 lead='Tajnik — домашний бюджет для Android. Он превращает уведомления банка об оплатах в готовые траты, в телефоне и без входа в банк (Pro, бета). Или вписывай их сам, бесплатно. Без аккаунта, без рекламы, без подписки.',
 desc='Домашний бюджет для Android, который записывает траты из уведомлений банка без входа в банк (Pro, бета). Без аккаунта, рекламы и подписки. Бесплатно без лимита операций, Pro покупается один раз.',
 pill='Траты из уведомлений банка',
 why=('Ты всё равно видишь каждую трату', 'Оплата в новом магазине ждёт твоего нажатия, поэтому видно, куда уходят деньги. Добавить трату вручную — пара секунд.'),
 h='Траты из уведомлений банка', tag='Pro · бета · бесплатно первые 7 дней пользования',
 steps=[('Платишь картой.', 'Приложение банка показывает обычное уведомление.'),
        ('Tajnik читает его в телефоне.', 'Берёт сумму и магазин и кладёт в «Разобрать». Без входа в банк, ничего не отправляется.'),
        ('Одно нажатие, и записано.', 'После 3 подтверждений тот же магазин записывается сам. Отклонённая оплата пропускается, а банк и Google Кошелёк дают одну запись, а не две.')],
 banks='Хорошо проверены польские mBank и PKO, на многих настоящих уведомлениях. Другие банки проверены на единичных или ещё не проверены и могут читаться неверно. Функция выключена, пока ты её не включишь. Уведомление, которое смахнули до того, как Tajnik его прочитал, вернуть нельзя.',
 ask_h='Нет твоего банка? Помоги его добавить',
 ask='Банки не публикуют, как выглядят их уведомления, поэтому нужны настоящие. Включи функцию, плати как обычно, а если что-то прочитано неверно, нажми «Банк понят неверно? Сообщить» под этой оплатой. Откроется письмо, где Tajnik скрывает цифры карты, остаток и имена. Просмотри его перед отправкой и удали, если осталось что-то личное. Подойдёт и скриншот самого уведомления: закрой номер карты и имена, напиши название банка и страну.',
 ask_btn='Прислать уведомление банка', subject='Уведомление банка', more='Подробно, как это работает (на английском)',
 alt='Уведомление банка и трата, которую сделал из него Tajnik (банк вымышленный)',
 faq_add=' Хорошо проверены пока mBank и PKO.'),
'de': dict(
 lead='Tajnik ist eine Offline-App für Budget und Ausgaben auf Android. Ohne Konto, ohne Bank-Login, ohne Werbung, ohne Abo. Neu in der Beta: Aus Benachrichtigungen deiner Banking-App werden Ausgaben, direkt auf dem Handy (Pro).',
 desc='Haushaltsbuch-App für Android ohne Bank-Login: Ausgaben selbst eintragen oder aus Bankbenachrichtigungen übernehmen (Pro, Beta). Ohne Konto, Werbung und Server. Pro kaufst du einmal.',
 pill='Ausgaben aus Bankbenachrichtigungen',
 why=('Du siehst trotzdem jede Ausgabe', 'Eine Zahlung in einem neuen Laden wartet auf deinen Tipp, so merkst du, wohin das Geld geht. Von Hand eintragen dauert ein paar Sekunden.'),
 h='Ausgaben aus Bank&shy;benachrichtigungen', tag='Pro · Beta · in den ersten 7 Tagen der Nutzung kostenlos',
 steps=[('Du zahlst mit Karte.', 'Deine Banking-App zeigt ihre normale Benachrichtigung.'),
        ('Tajnik liest sie auf dem Handy.', 'Betrag und Laden landen unter „Sortieren“. Ohne Bank-Login, nichts wird gesendet.'),
        ('Ein Tipp und sie ist gebucht.', 'Nach 3 Bestätigungen wird derselbe Laden von selbst erfasst. Abgelehnte Zahlungen werden übersprungen.')],
 banks='Ehrlich gesagt: Gut geprüft sind bisher nur zwei polnische Banken, mBank und PKO. Deutsche Banken liest Tajnik nach Beispielen aus dem Netz, an echten Benachrichtigungen ist das noch nicht geprüft: Betrag oder Laden können falsch gelesen werden. Die Funktion ist aus, bis du sie einschaltest. Eine Benachrichtigung, die du vorher wegwischst, ist verloren.',
 ask_h='Hilf mir, deine Bank hinzuzufügen',
 ask='Banken veröffentlichen nicht, wie ihre Benachrichtigungen aussehen, deshalb brauche ich echte. Schalte die Funktion ein, zahle wie immer, und wenn etwas falsch gelesen wird, tippe unter der Zahlung auf „Bank falsch gelesen? Melden“. Es öffnet sich eine E-Mail, in der Tajnik Kartenziffern, Kontostand und Namen verdeckt. Lies sie vor dem Senden durch und lösche, was noch privat ist. Ein Screenshot der Benachrichtigung geht auch: Kartennummer und Namen abdecken, Bank dazuschreiben.',
 ask_btn='Bankbenachrichtigung schicken', subject='Bankbenachrichtigung', more='Genauer erklärt (auf Englisch)',
 alt='Eine Bankbenachrichtigung und die Ausgabe, die Tajnik daraus macht (die Bank ist erfunden)', faq_add=''),
'es': dict(
 lead='Tajnik es una app de presupuesto y gastos para Android que funciona sin conexión. Sin cuenta, sin acceso a tu banco, sin anuncios y sin suscripción. Novedad en beta: convierte las notificaciones de tu app bancaria en gastos, en el propio móvil (Pro).',
 desc='Control de gastos para Android sin conectar el banco: apunta tú o deja que lea las notificaciones de pago de tu banco (Pro, beta). Sin cuenta, anuncios ni servidor. Pro se paga una sola vez.',
 pill='Gastos desde las notificaciones del banco',
 why=('Sigues viendo cada gasto', 'Un pago en una tienda nueva espera tu toque, así ves a dónde va el dinero. Apuntarlo a mano lleva unos segundos.'),
 h='Gastos desde las notificaciones del banco', tag='Pro · beta · gratis tus primeros 7 días de uso',
 steps=[('Pagas con tarjeta.', 'La app de tu banco muestra su notificación de siempre.'),
        ('Tajnik la lee en el móvil.', 'Toma el importe y la tienda y los deja en «Revisar». Sin claves del banco, no se envía nada.'),
        ('Un toque y queda apuntado.', 'Tras 3 confirmaciones, la misma tienda se registra sola. Los pagos rechazados se omiten.')],
 banks='Con sinceridad: por ahora solo están bien comprobados dos bancos polacos, mBank y PKO. Los de España los lee a partir de ejemplos publicados en internet, aún sin comprobar con notificaciones reales, y los de Latinoamérica apenas, así que el importe o la tienda pueden leerse mal. La función está apagada hasta que la actives. Una notificación que borres antes de que Tajnik la lea se pierde.',
 ask_h='Ayúdame a añadir tu banco',
 ask='Los bancos no publican cómo son sus notificaciones, así que necesito ejemplos reales. Activa la función, paga como siempre y, si algo se lee mal, toca «¿El banco se leyó mal? Informar» debajo de ese pago. Se abre un correo en el que Tajnik oculta los dígitos de la tarjeta, el saldo y los nombres. Revísalo antes de enviarlo y borra lo privado que quede. También vale una captura de la notificación: tapa el número de tarjeta y los nombres, y dime el banco y el país.',
 ask_btn='Enviar una notificación del banco', subject='Notificación del banco', more='Cómo funciona en detalle (en inglés)',
 alt='Una notificación del banco y el gasto que Tajnik crea con ella (el banco es inventado)', faq_add=''),
'pt-br': dict(
 lead='Tajnik é um app de orçamento e gastos para Android que funciona offline. Sem cadastro, sem senha do banco, sem anúncios e sem assinatura. Novidade em beta: transforma as notificações do app do seu banco em gastos, no próprio celular (Pro).',
 desc='Controle de gastos para Android sem conectar o banco: anote você mesmo ou use as notificações de pagamento do banco (Pro, beta). Sem conta, anúncios ou servidor. O Pro é pago uma vez só.',
 pill='Gastos pelas notificações do banco',
 why=('Você continua vendo cada gasto', 'Um pagamento em loja nova espera o seu toque, então você vê para onde o dinheiro vai. Anotar à mão leva poucos segundos.'),
 h='Gastos pelas notificações do banco', tag='Pro · beta · grátis nos seus primeiros 7 dias de uso',
 steps=[('Você paga com o cartão.', 'O app do banco mostra a notificação de sempre.'),
        ('O Tajnik lê no celular.', 'Pega o valor e a loja e coloca em “Organizar”. Sem senha do banco, nada é enviado.'),
        ('Um toque e está lançado.', 'Depois de 3 confirmações, a mesma loja é lançada sozinha. Pagamentos recusados são ignorados.')],
 banks='Sendo honesto: por enquanto só dois bancos poloneses, mBank e PKO, estão bem testados. Os brasileiros ele lê com base em exemplos publicados na internet, ainda sem teste com notificações reais, então o valor ou a loja podem ser lidos errado. A função fica desligada até você ativar. Uma notificação apagada antes de o Tajnik ler se perde.',
 ask_h='Me ajude a incluir o seu banco',
 ask='Os bancos não publicam como são suas notificações, então preciso de exemplos reais. Ative a função, pague como sempre e, se algo for lido errado, toque em “O banco leu errado? Reportar” embaixo do pagamento. Abre um e-mail em que o Tajnik esconde os dígitos do cartão, o saldo e os nomes. Confira antes de enviar e apague o que ainda for pessoal. Um print da notificação também serve: cubra o número do cartão e os nomes e diga qual é o banco.',
 ask_btn='Enviar uma notificação do banco', subject='Notificação do banco', more='Como funciona em detalhes (em inglês)',
 alt='Uma notificação do banco e o gasto que o Tajnik cria a partir dela (o banco é inventado)', faq_add=''),
}

def apply(T):
    """Puts the feature first everywhere on the home pages: opening texts, feature cards, prices, questions."""
    for lang, n in NOTIF.items():
        t = T[lang]
        for k in ('h1', 'lead', 'desc'):
            t[k] = n.get(k, t[k])
        t['pills'] = [n['pill']] + t['pills']
        t['why'] = t['why'][:2] + [n['why']]
        t['feat'] = [t['feat'][-1]] + t['feat'][:-1]
        i = next(i for i, r in enumerate(t['price_rows']) if n['_row'] in r[0])
        t['price_rows'].insert(1, t['price_rows'].pop(i))
        q, a = t['faq'].pop(1)
        t['faq'].insert(0, (q, a + n['faq_add']))

for _l, _w in {'en': 'notifications', 'pl': 'powiadomień', 'uk': 'сповіщень', 'ru': 'уведомлений', 'de': 'benachrichtigungen', 'es': 'notificaciones', 'pt-br': 'notificações'}.items():
    NOTIF[_l]['_row'] = _w

def section(lang, img, more_url, v):
    n = NOTIF[lang]
    steps = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in n['steps'])
    mail = 'mailto:tajnik.app@gmail.com?subject=' + n['subject'].replace(' ', '%20')
    return f'''<section id="notifications" class="notif"><div>
      <h2>{n['h']}</h2><p class="tag">{n['tag']}</p>
      <ol>{steps}</ol>
      <p class="banks">{n['banks']}</p>
      <h3>{n['ask_h']}</h3><p>{n['ask']}</p>
      <p><a class="ask" href="{mail}">{n['ask_btn']}</a> <a href="{more_url}">{n['more']}</a></p></div>
      <img class="phone" src="{img}6-notifications.webp?v={v}" width="540" height="990" loading="lazy" alt="{n['alt']}"></section>
    '''
