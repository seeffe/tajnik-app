"""What new app versions add to the home pages. 1.0.16: refunds, credit card limit, several currencies in one account.
1.0.17 (used only when version.py says it is out): remembered shop names, an example of a bank notification without Pro.
Button names are copied from the app's own translations: refund.do, wiz.tryBtn, notes.title."""
from version import since

EVERYDAY = {  # added to the first feature card
'en': ['Refunds: the purchase gets smaller, and nothing is added to your income', 'Credit card limit: see how much is still available; the bank’s money is never counted as yours'],
'pl': ['Zwroty: kwota zakupu się zmniejsza, a do przychodów nic nie trafia', 'Limit karty kredytowej: widać, ile jeszcze zostało, a pieniądze banku nie wliczają się do Twoich'],
'uk': ['Повернення: сума покупки зменшується, а в доходи нічого не потрапляє', 'Ліміт кредитки: видно, скільки ще доступно, а гроші банку не рахуються як твої'],
'ru': ['Возвраты: сумма покупки уменьшается, а в доходы ничего не попадает', 'Лимит кредитки: видно, сколько ещё доступно, а деньги банка не считаются твоими'],
'de': ['Erstattungen: Der Einkauf wird kleiner, und nichts zählt als Einnahme', 'Kreditkartenlimit: Du siehst, wie viel noch verfügbar ist; das Geld der Bank zählt nicht als deins'],
'es': ['Devoluciones: el importe de la compra baja y nada se suma a tus ingresos', 'Límite de la tarjeta de crédito: ves cuánto queda disponible; el dinero del banco no cuenta como tuyo'],
'pt-br': ['Reembolsos: o valor da compra diminui e nada entra nas suas receitas', 'Limite do cartão de crédito: veja quanto ainda está disponível; o dinheiro do banco não conta como seu'],
}
ACCOUNTS = {  # first line of the currencies card
'en': 'Accounts in any currency, or several currencies in one account', 'pl': 'Konta w dowolnej walucie, także kilka walut na jednym koncie',
'uk': 'Рахунки в будь-якій валюті, зокрема гривні, або кілька валют на одному рахунку', 'ru': 'Счета в любой валюте или несколько валют на одном счёте',
'de': 'Konten in jeder Währung, auch mehrere Währungen in einem Konto', 'es': 'Cuentas en cualquier moneda, o varias monedas en una misma cuenta',
'pt-br': 'Contas em qualquer moeda, ou várias moedas na mesma conta',
}
NAME17 = {  # added to step 3 of the notification block
'en': 'Fix a shop’s name once, and Tajnik remembers it.', 'pl': 'Popraw nazwę sklepu raz, a Tajnik ją zapamięta.',
'uk': 'Виправ назву магазину один раз, і Tajnik її запам’ятає.', 'ru': 'Исправь название магазина один раз, и Tajnik его запомнит.',
'de': 'Ändere den Namen eines Ladens einmal, und Tajnik merkt ihn sich.', 'es': 'Corrige el nombre de una tienda una vez y Tajnik lo recuerda.',
'pt-br': 'Corrija o nome da loja uma vez e o Tajnik lembra dele.',
}
ASK17 = {  # replaces the text under "Is your bank missing?"
'en': 'Banks don’t publish what their notifications look like, so I need real ones. In Tajnik open Settings → “Bank notifications” → “Try or send an example”; you don’t need Pro for that. Paste the text of a notification, and an email opens with the numbers and the balance hidden. Check it for names before you send it. Most phones won’t let you copy the text, so a screenshot is fine too: crop it, cover names, the balance and numbers, and tell me the bank and country.',
'pl': 'Banki nie publikują, jak wyglądają ich powiadomienia, więc potrzebuję prawdziwych. W Tajniku otwórz Ustawienia → „Powiadomienia banków” → „Sprawdź lub wyślij przykład”, Pro nie jest do tego potrzebne. Wklej tekst powiadomienia, a otworzy się mail z ukrytymi numerami i saldem. Przed wysłaniem sprawdź, czy nie zostały w nim imiona. Zwykle telefon nie pozwala skopiować tekstu, więc może być też zrzut ekranu: przytnij go, zamaż imiona, saldo i numery i dopisz nazwę banku.',
'uk': 'Банки не публікують, як виглядають їхні сповіщення, тому потрібні справжні. У Tajnik відкрий Налаштування → «Сповіщення банків» → «Перевірити або надіслати приклад», Pro для цього не потрібен. Встав текст сповіщення, і відкриється лист, де номери й залишок уже приховані. Перед відправкою перевір, чи не лишилося імен. Зазвичай телефон не дає скопіювати текст, тож підійде і скриншот: обріж його, зафарбуй імена, залишок і номери та напиши назву банку.',
'ru': 'Банки не публикуют, как выглядят их уведомления, поэтому нужны настоящие. В Tajnik открой Настройки → «Уведомления банков» → «Проверить или прислать пример», Pro для этого не нужен. Вставь текст уведомления, и откроется письмо, где номера и остаток уже скрыты. Перед отправкой проверь, не остались ли имена. Обычно телефон не даёт скопировать текст, тогда подойдёт скриншот: обрежь его, закрась имена, остаток и номера и напиши название банка и страну.',
'de': 'Banken veröffentlichen nicht, wie ihre Benachrichtigungen aussehen, deshalb brauche ich echte. Öffne in Tajnik Einstellungen → „Bankbenachrichtigungen“ → „Beispiel testen oder senden“, Pro ist dafür nicht nötig. Füge den Text einer Benachrichtigung ein, und es öffnet sich eine E-Mail, in der Nummern und Kontostand verdeckt sind. Prüfe vor dem Senden, ob noch Namen darin stehen. Meist lässt sich der Text nicht kopieren, dann geht auch ein Screenshot: zuschneiden, Namen, Kontostand und Nummern übermalen, Bank dazuschreiben.',
'es': 'Los bancos no publican cómo son sus notificaciones, así que necesito ejemplos reales. En Tajnik abre Ajustes → «Notificaciones del banco» → «Probar o enviar un ejemplo»; no hace falta Pro. Pega el texto de una notificación y se abre un correo con los números y el saldo ocultos. Antes de enviarlo, revisa que no queden nombres. Casi ningún móvil deja copiar ese texto, así que también vale una captura: recórtala, tapa los nombres, el saldo y los números, y dime el banco y el país.',
'pt-br': 'Os bancos não publicam como são suas notificações, então preciso de exemplos reais. No Tajnik, abra Ajustes → “Notificações do banco” → “Testar ou enviar um exemplo”; não precisa do Pro. Cole o texto de uma notificação e abre um e-mail com os números e o saldo ocultos. Antes de enviar, confira se não sobrou nenhum nome. Quase nenhum celular deixa copiar esse texto, então um print também serve: corte, cubra nomes, saldo e números e diga qual é o banco.',
}

def apply(T, NOTIF):
    """Call before notif.apply: it moves the feature cards."""
    for lang, t in T.items():
        h, items = t['feat'][0]
        t['feat'][0] = (h, items + EVERYDAY[lang])
        i = 2
        h, items = t['feat'][i]
        t['feat'][i] = (h, [ACCOUNTS[lang]] + items[1:])
        if since('1.0.17'):
            n = NOTIF[lang]
            a, b = n['steps'][2]
            n['steps'][2] = (a, b + ' ' + NAME17[lang])
            n['ask'] = ASK17[lang]
