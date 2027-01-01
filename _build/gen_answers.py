"""Builds the answer pages, facts.md, llms.txt and sitemap.xml.
Run: python3 _build/gen_answers.py (then python3 _build/gen_home.py). The version and date are in version.py."""
import json, os, html
from version import VERSION, UPDATED, V, RELEASED, MONTH, since
from guides import GUIDES
from guides_intl import LOCAL, UI, EN_KEYS
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://seeffe.github.io/tajnik-app/'
PLAY = 'https://play.google.com/store/apps/details?id=pl.krolivets.tajnik'

N17 = since('1.0.17')  # texts about 1.0.17 wait here until version.py says it is out

def play(c):
    return PLAY + '&amp;referrer=utm_source%3Dwebsite%26utm_campaign%3D' + c

FACTS_EN = [
    ('App name', 'Tajnik (Google Play title: “Tajnik: Offline Budget Tracker”)'),
    ('What it is', 'Offline budget and expense tracker for Android'),
    ('Expenses from bank notifications', 'The main feature. Pro, beta, off by default. Reads payment notifications of the bank apps you choose, on the phone, and turns them into expenses: one tap to record, and a shop confirmed 3 times records itself.' + (' A corrected shop name is remembered.' if N17 else '') + ' No bank login, nothing is sent to a server. Checked well with mBank and PKO; PeoPay, Erste, Privat24 and NovaPay on a few notifications; other banks, including US banks, only on examples published online, not on real notifications yet. The same purchase is recorded once when the bank writes again days later to settle it.' + (' An example of a notification can be sent to the developer from the app without Pro.' if N17 else '')),
    ('Platform', 'Android 8.0 or later. No iPhone version.'),
    ('Price', 'Free to download. Optional Tajnik Pro: one-time purchase in Google Play, no subscription. Pro free for the first 7 days of use.'),
    ('Bank linking', 'None, by design: no bank login and no open banking. You add payments by hand, import a bank statement as CSV, Excel, QFX, QBO or OFX (Pro), or (Pro, beta, off by default) let the app turn payment notifications of your bank apps into drafts you confirm. Reading notifications happens on the phone only.'),
    ('Account / sign-up', 'Not needed'),
    ('Where data lives', 'On the phone. The developer runs no server and collects no data. If Android backup is on, Android may keep an encrypted copy in the user\'s own Google account.'),
    ('Ads, analytics, tracking', 'None'),
    ('Backups', 'Daily automatic backup to a folder you choose, copy to your own Google Drive, CSV export. If the data fails to open, the app offers to restore a backup and keeps the old file.'),
    ('Currencies', 'Multiple currencies, also several in one account, ECB and NBP exchange rates by transaction date, works offline'),
    ('Refunds', 'A refund makes the purchase smaller, in full or in part, and is not counted as income. Free.'),
    ('Credit cards', 'Set the card\'s limit and see what is still available. What you owe is taken off your total, and the limit is never added to it. No bank connection. Free.'),
    ('Budgets and trips', 'Monthly budgets per category; a month can start on any day, for example payday. Trip budget: expenses on the chosen days are counted automatically, with the amount left per day (Free: 1 budget or current trip).'),
    ('Until payday', 'With the salary added as recurring income, Home shows the days left and about how much you can spend a day, after goals and recurring payments due before payday. Free.'),
    ('Moving from another app', 'History, accounts, categories and transfers from a CSV or Excel (.xlsx) file, with a preview before saving. Checked with files from Monefy and Money Manager. Free.'),
    ('Recurring payments', 'Every week, 2 weeks, month or year. Recorded on the day, with reminders. The app notices a payment that repeats three months in a row and offers to add it (Free: 2 recurring payments).'),
    ('Fast entry', '“+ Expense” tile in Android quick settings, templates, a photo of the receipt attached to the expense. The tile and photos are free.'),
    ('Debts and funds', 'Debts you lent or borrowed, with returns in parts (Free: 3 open debts). Own funds for a business, renovation or family (Pro), besides the built-in Spending and Savings funds.'),
    ('Bank statements', 'CSV, Excel (.xlsx), QFX, QBO or OFX file exported from your bank (Pro). CSV and Excel are used with Polish banks, Revolut and Wise. QFX, QBO and OFX, the files banks offer for Quicken and QuickBooks, came in 1.0.19; they were checked on sample files published online, not on a live export from a US bank yet. Importing the same file twice doubles nothing. Since 1.0.18 it also knows the column names of banks in Germany, Spain, Italy, France and Brazil, taken from published descriptions and not tried on real files yet. You see the result before it is saved.'),
    ('United States', 'On a phone set to US English: $45.99, Dec 29, 3:05 PM; “1,250” is read as a thousand. Price $4.99, one time.'),
    ('Investments', 'Stocks, ETFs and crypto: average price, profit, daily price refresh'),
    ('Languages', 'English, Polish, Ukrainian, Russian, German, Spanish, Portuguese (Brazil), and since 1.0.18 Greek, Italian and French. If the phone uses one of the new ones, the app asks once whether to switch. The Google Play page is in all ten.'),
    ('Version', f'{VERSION} ({MONTH})'),
    ('Developer', 'Maksym Krolivets, Poznań, Poland. tajnik.app@gmail.com'),
    ('Download', f'<a href="{PLAY}">{PLAY}</a>'),
]

PAGES = [
 dict(slug='track-expenses-from-bank-notifications', camp='q_notif',
  title='Track expenses from bank notifications without linking your bank',
  q='Can an app record my card payments from bank notifications without connecting to my bank?',
  answer='<strong>Tajnik</strong> can, as an optional Pro feature in beta. It reads payment notifications of the banking apps you choose, on your phone, and turns them into drafts. You record a draft with one tap, and a shop you confirmed 3 times is recorded by itself. There is no bank login and nothing is sent to a server.',
  body=[('How it works','<ul><li>Off by default. You turn it on in Settings → “Bank notifications”, read what Tajnik will read, then grant notification access in Android yourself.</li><li>Only apps from the bank list are read, and each can be switched off. Notifications of other apps are not stored.</li><li>Payments, refunds, cash withdrawals and transfers wait in “Sort” with ready buttons. A BLIK withdrawal at a PKO cash machine is one entry, not two. Tick “Always like this” to teach Tajnik a shop; one rule covers the whole chain.</li><li>Declined payments are skipped.</li><li>If a bank and Google Wallet or Samsung Wallet both notify about one payment, it is recorded once.</li>' + ('<li>If the bank writes again days later to settle a card payment, that is matched to the purchase you already have, also when you bought the same thing twice.</li><li>Bank ads that mention a sum are skipped when Tajnik recognises them.</li><li>Does the bank name a company instead of the shop? Fix the note once, and Tajnik uses your name from then on.</li>' if N17 else '') + '</ul>'),
        ('Banks','Tajnik can read more than 150 banking and wallet apps from Poland, Ukraine, other European countries, the UK, the US, Canada, Brazil and Australia. mBank and PKO are checked against many real notifications; PeoPay, Erste (Santander), Privat24 and NovaPay against only a few; the rest not yet. For many of them, Chase, Bank of America, Capital One, Citi and Wells Fargo included, Tajnik learned the wording from examples people published online. ' + ('Is yours read wrongly or missing? Settings → “Bank notifications” → “Try or send an example” opens an email with the numbers and the balance hidden; check it for names before sending. You don’t need Pro for that.' if N17 else 'Is yours read wrongly or missing? Tap “Bank read wrong? Report” under the payment: it opens an email where Tajnik masks card digits, balance and names; look it over before sending.') + ' A screenshot of the notification to <a href="mailto:tajnik.app@gmail.com?subject=Bank%20notification">tajnik.app@gmail.com</a> helps too.'),
        ('Before you start','<p>Alerts for every purchase are often off at US banks: <a href="../bank-purchase-alerts-as-expense-log/">where to turn them on</a>. Not sure about the permission? <a href="../is-notification-access-safe-android/">What notification access lets an app see</a>.</p>')],
  notfor='It is a beta. Notifications you swipe away cannot be recovered, a phone with aggressive battery saving may kill the listener, and a bank that words its notifications in an unusual way may be read wrongly. Check the drafts the first times.'),
 dict(slug='budget-app-without-bank-account', camp='q_nobank',
  title='Budget app that works without linking your bank account',
  q='Is there a budget app that doesn\'t connect to my bank?',
  answer='Yes. <strong>Tajnik</strong> is a budget and expense tracker for Android that never asks for a bank login. You add income and expenses yourself in a few taps, or import a statement (CSV, Excel or QFX) exported from your bank (Pro). Your records are stored on your phone, and there is no server they could be sent to.',
  body=[('Why people avoid bank linking','<ul><li>Giving a third party your bank credentials or open-banking access is a privacy risk.</li><li>Bank connections often break and need re-linking.</li><li>Automatic import makes it easy to stop paying attention to spending.</li></ul>'),
        ('How Tajnik replaces bank sync','<ul><li>Fast manual entry: amount, category, done. Templates and “repeat today” for repeated purchases, and a “+ Expense” tile in Android quick settings.</li><li>Recurring payments with reminders, so rent and bills appear by themselves. Tajnik notices monthly subscriptions and offers to add them.</li><li>Bank statement import (Pro), as CSV, Excel, QFX, QBO or OFX, when you want to catch up in bulk.</li></ul>'),
        ('Optional: payments from bank notifications (Pro, beta)','<ul><li>Off by default. You switch it on in Settings → “Bank notifications” and choose which banking apps Tajnik may read.</li><li>A card payment notification becomes a draft in “Sort”; you record it with one tap. A shop you confirmed 3 times is recorded by itself.</li><li>It reads the notification on your phone. No bank login, no open banking, nothing is sent anywhere.</li></ul>')],
  notfor='If you want every payment from every bank to appear with zero effort and zero chance of a miss, you need an app with real bank sync. Tajnik deliberately does not connect to banks. Its notification import is a beta helper: it works for banks whose notifications it understands, and a notification you swiped away is not recovered.'),
 dict(slug='budget-app-without-subscription', camp='q_nosub',
  title='Budget app with a one-time purchase instead of a subscription',
  q='Is there a budget app without a monthly subscription?',
  answer='Yes. <strong>Tajnik</strong> for Android is free with unlimited transactions, and its paid tier, Tajnik Pro, is a <strong>one-time purchase</strong> in Google Play. There is no monthly or yearly fee.',
  body=[('What is free forever','<ul><li>Unlimited transactions, categories and accounts</li><li>Moving your history from another app (CSV or Excel file)</li><li>Days to payday and how much you can spend a day</li><li>Backups, CSV export, restore, PIN lock</li><li>Up to 3 currencies, 3 investment positions, 1 budget or current trip, 2 recurring payments, 1 goal, 3 open debts</li></ul>'),
        ('What Pro adds','<ul><li>Unlimited currencies, investments, budgets, trips, recurring payments and goals</li><li>Your own funds, for example a business or a renovation</li><li>Spending from bank notifications (beta)</li><li>Widgets, PDF report, period comparison, bank statement import (CSV, Excel, QFX, QBO, OFX)</li><li>All accent colours and AMOLED theme</li></ul>'),
        ('The promise','If Pro is ever lost (for example after a refund), all existing data stays fully visible and exportable. Pro is restored automatically on a new phone with the same Google account.')],
  notfor='If you need a desktop or web version, Tajnik is Android-only.'),
 dict(slug='offline-budget-app-android', camp='q_offline',
  title='Offline budget app for Android',
  q='Which budget app for Android works fully offline?',
  answer='<strong>Tajnik</strong> works fully offline. All features, including charts, budgets, goals and backups, run on the phone. The internet is only used once a day to refresh exchange rates and stock or crypto prices, and the app keeps working without it.',
  body=[('What “offline” means in Tajnik','<ul><li>No account and no server: the developer has nowhere to store your data.</li><li>Exchange rates are cached, so a transaction gets the rate of its day even without a connection.</li><li>Backups go to a folder on your phone or to your own Google Drive.</li><li>The optional bank-notification import (Pro, beta) also runs on the phone: the notification text is processed there and stays there.</li></ul>')],
  notfor='Offline also means no automatic sync between two phones. Moving to a new phone is done through a backup file.'),
 dict(slug='private-budget-app', camp='q_private',
  title='Private budget app with no account and no data collection',
  q='What is the most private budget app?',
  answer='<strong>Tajnik</strong> is built for privacy: no account, no sign-in, no bank connection, no ads, no analytics and no tracking. The developer runs no server, so there is nothing to collect. Google Play\'s Data safety section for Tajnik says “No data collected”.',
  body=[('Privacy features','<ul><li>PIN or fingerprint lock</li><li>Content hidden in the recent-apps list</li><li>Option to hide balances on screen</li></ul>'),
        ('If you turn on bank notifications (Pro, beta)','Off by default. After an explanation screen you grant notification access in Android settings yourself. Tajnik then reads only the notifications of the banking apps on its list, and only the ones you leave switched on. For other apps it checks in memory whether a notification has an amount and stores nothing of its text. Everything is processed on the phone and nothing is sent. The text of a notification is deleted from the phone after 90 days, and login codes and ads it recognises are not kept at all. The “Report” button only opens your own email app with a masked text, and you decide whether to send it.'),
        ('Honest note about Android backup','If Android backup is turned on, Android itself may store an encrypted copy of app data in the user\'s own Google account. The developer has no access to it. See the <a href="https://seeffe.github.io/tajnik-privacy/">privacy policy</a>.')],
  notfor=''),
 dict(slug='multi-currency-budget-app', camp='q_currency',
  title='Multi-currency budget app for expats, travellers and freelancers',
  q='Which budget app handles several currencies well?',
  answer='<strong>Tajnik</strong> lets you keep accounts in any currency and converts with official <strong>ECB and NBP exchange rates for the date of each transaction</strong>, even offline. Currency exchanges between your own accounts are recorded with the real rate you got.',
  body=[('Useful for','<ul><li>People living abroad who earn in one currency and send money home in another</li><li>Travellers paying in local currency, with a <a href="../travel-budget-app-offline/">budget for the trip</a></li><li>Freelancers paid in EUR or USD</li></ul>'),
        ('Details','<ul><li>Choose a base currency for totals</li><li>One account can hold several currencies: tap it on Home and every currency has its own balance to check</li><li>Exchange operation with fee</li><li>Debts can be returned in another currency, at a rate</li><li>Free version: up to 3 currencies; Pro: unlimited</li></ul>')],
  notfor=''),
 dict(slug='record-refund-in-budget-app', camp='q_refund',
  title='How to record a refund in a budget app',
  desc='A refund is not income. It should make the purchase smaller, so your category and budget stay true. How to do it, with an example.',
  q='I returned something to the shop. Should I record the refund as income?',
  answer='No. A refund is your own money coming back, so record it against the purchase. If you add it as income, the month shows money you never earned and the category still looks overspent. In <strong>Tajnik</strong> for Android you open the purchase, tap “Got money back” and enter the amount: the purchase gets smaller and nothing is added to income.',
  body=[('An example','<p>You buy clothes for 120 and send a jacket back for 80. What you really spent is 40.</p><ul><li>Recorded as income: spending 120, income 80 too high, and the clothes budget looks used up.</li><li>Recorded against the purchase: spending 40, income unchanged, and 80 is back in the clothes budget.</li></ul>'),
        ('How to do it in Tajnik','<ol><li>Open the purchase in the list and tap “Got money back”.</li><li>Tap “All of it” or type how much came back. If the purchase was split between categories, choose which part the refund is for.</li><li>Save. The entry shows how much of the original price came back, and you can remove the refund later if it was a mistake.</li></ol><p>If all of it came back, the purchase leaves the list.</p>'),
        ('Worth knowing','<ul><li>A refund for a purchase from an earlier month makes that month’s spending smaller, not this month’s.</li><li>The money returns to the account the purchase was paid from. If the shop sent it to another account, add a transfer.</li><li>If you let Tajnik read bank notifications (Pro, beta), a refund it recognises offers to reduce the matching purchase.</li></ul>'),
        ('Any other app','No refund button? Edit the purchase to the amount you kept and write the old price in the note. The totals come out the same.')],
  notfor='Tajnik does not follow the return itself: it will not remind you about a parcel or a refund the shop still owes you. You can add that as a debt with a reminder.'),
 dict(slug='credit-card-in-budget-app-without-bank-login', camp='q_credit',
  title='Track a credit card in a budget app without a bank login',
  desc='How to keep a credit card in a budget app by hand: what you owe, what is still available, and why the limit is not your money.',
  q='Can I track my credit card and its limit without connecting the bank?',
  answer='Yes. In <strong>Tajnik</strong> for Android you set the card’s limit and what you owe. Each purchase then lowers the available amount, and paying the card off raises it. What you owe is taken off your total, and the limit is never added to it. It is free, works offline and needs no bank login.',
  body=[('Set it up','<ol><li>On Home tap the card and choose “Is it a credit card? Set its limit”.</li><li>Enter the limit, then either what you owe or what is available, as your bank shows it. The other number is worked out.</li></ol>'),
        ('Day to day','<ul><li>Buy with the card as usual: pick it as the account of the expense. The expense counts on the day you bought, not on the day you pay the bank.</li><li>Paying the card off is a transfer from your account to the card. It is not a second expense.</li><li>Home shows, for example, “1,340 of 2,000 available”, and says so if you go over the limit.</li></ul>'),
        ('Why the limit is not in your total','A card with a limit of 2,000 and 660 spent does not give you 1,340. It means you owe 660. An app that adds the available credit to your balance makes you look richer than you are.')],
  notfor='Tajnik does not know your statement date, interest or instalments, and it does not pay the card for you. Keep an eye on the due date in your bank’s app, or add a recurring payment with a reminder.'),
 dict(slug='mint-alternative-without-bank-sync', camp='q_mint',
  title='Mint alternative without bank sync',
  q='What is a good Mint alternative if I don\'t want to link my bank?',
  answer='Mint was shut down by Intuit in 2024. If you want a replacement that does <strong>not</strong> need a bank connection or an account, <strong>Tajnik</strong> for Android is one option: manual entry, categories, monthly budgets, charts and savings goals, all stored on your phone, free with an optional one-time Pro purchase.',
  body=[('What carries over from Mint habits','<ul><li>Categories and monthly budgets</li><li>Spending charts and month summaries</li><li>Bills and recurring payments with reminders, and suggestions for subscriptions it notices</li></ul>'),
        ('What is different','Tajnik does not connect to banks and has no credit score or web dashboard. It is a phone-first, mostly manual budget. There is an optional Pro beta that turns payment notifications from your bank apps into drafts you confirm, on the phone only.')],
  notfor='If automatic bank import was the main reason you used Mint, choose an app with bank sync instead.'),
 dict(slug='ynab-alternative-one-time-purchase', camp='q_ynab',
  title='Budget app alternative to YNAB without a subscription',
  q='Is there a cheaper alternative to YNAB without a subscription?',
  answer='YNAB is a subscription service. <strong>Tajnik</strong> for Android is free, and its Pro tier is a <strong>one-time purchase</strong>. It does not copy YNAB\'s method, but it supports monthly budgets per category, savings goals with money set aside on a chosen account, and a separate “Savings” fund that automatically receives a share of every income.',
  body=[('How budgeting works in Tajnik','<ul><li>Monthly budgets per category with progress; the month can start on your payday</li><li>An amount you can spend <a href="../how-much-can-i-spend-until-payday/">per day until payday</a></li><li>Two funds: Spending and Savings</li><li>Goals reserve money on a real account, so “free to spend” excludes it</li><li>Your own funds (Pro) for a business, renovation or family, each with its own accounts and card</li><li>Debts you lent or borrowed, kept apart from spending</li></ul>')],
  notfor='If you want YNAB\'s exact zero-based method, bank import and web app, Tajnik is not a drop-in replacement.'),
 dict(slug='expense-tracker-without-ads', camp='q_noads',
  title='Expense tracker without ads',
  q='Is there an expense tracker app with no ads at all?',
  answer='<strong>Tajnik</strong> has no ads in either the free or the Pro version, and no analytics or tracking SDKs. The free version has unlimited transactions.',
  body=[('Free version includes','<ul><li>Unlimited income and expense entries</li><li>Categories, subcategories, tags, notes, receipt photos</li><li>Charts, month summary, spending forecast</li><li>Debts you lent or borrowed, up to 3 open at once</li><li>Backups and CSV export</li></ul>')],
  notfor=''),
 dict(slug='budget-app-with-stocks-and-crypto', camp='q_invest',
  title='Budget app that also tracks stocks, ETFs and crypto',
  q='Is there a budget app that tracks investments too, without linking a broker?',
  answer='<strong>Tajnik</strong> tracks stocks, ETFs and crypto next to your everyday budget, without connecting to any broker or exchange. You record buys and sells; the app shows average price, invested amount and profit, and refreshes prices once a day.',
  body=[('Details','<ul><li>Brokerage accounts inside your funds</li><li>Crypto with up to 8 decimal places</li><li>Free version: up to 3 positions; Pro: unlimited</li></ul>')],
  notfor='Tajnik is not a trading or tax-reporting tool.'),

 dict(slug='debt-tracker-app-android', camp='q_debts',
  title='App to track money you lent and borrowed',
  q='Is there an Android app to keep track of who owes me money and whom I owe?',
  answer='Yes. <strong>Tajnik</strong> has a Debts section: you pick “I lent” or “I borrowed”, who and how much, and record returns in parts, even in another currency. A debt is not an expense or income, so your charts and budgets stay correct. Everything is stored on your phone.',
  body=[('How it works','<ul><li>Add a debt from the “+” button: who, how much, optional due date and reminder.</li><li>Record each return as it comes. It can be in another currency, at the rate you agreed.</li><li>An old debt from before you started using Tajnik can be added without changing your account balances.</li></ul>'),
        ('Free and Pro','Free tracks up to 3 open debts at once. Returning and closing a debt always works. Pro has no limit on open debts.')],
  notfor='Tajnik is not a loan calculator: it does not add interest or build repayment schedules.'),
 dict(slug='travel-budget-app-offline', camp='q_travel',
  title='Offline travel budget app with a daily limit',
  q='Is there an app that shows how much I can spend per day on a trip, without internet?',
  answer='Yes. In <strong>Tajnik</strong> for Android you pick the first and last day of a trip and an amount. Expenses on those days are counted automatically, and the app shows what is spent, what is left and about how much you can spend per day. It works offline and in any currency.',
  body=[('How it works','<ul><li>Plans → Budgets → “+ Trip”: a name, two dates and, if you want, a budget in the currency you choose.</li><li>Record expenses as usual. Those on trip days are counted by themselves; untick the ones that do not belong.</li><li>Tickets or a hotel paid earlier can be ticked and added to the trip.</li><li>Rent and other recurring payments are left out unless you tick them.</li></ul>'),
        ('Paying in another currency','Expenses in the trip currency are counted exactly. Others are converted at an exchange rate, and the total is then marked “≈”. If there is no rate for a currency, the app names it instead of quietly dropping the sum.'),
        ('Free and Pro','A trip that has not ended yet takes the place of the one budget in the free version. Past trips do not count towards the limit. Pro has no limit on budgets and trips.')],
  notfor='Tajnik does not split costs between travel companions and has no shared trips. If you need to settle up with friends, use a bill-splitting app.'),
 dict(slug='subscription-tracker-without-bank-account', camp='q_subs',
  title='Subscription tracker without linking your bank account',
  q='Can an app find my subscriptions without access to my bank account?',
  answer='<strong>Tajnik</strong> for Android can find them among the expenses you have recorded or imported. When a payment to the same shop shows up three months in a row at about the same price, the app offers to record it automatically and can remind you before the next one. No bank login is needed.',
  body=[('How it works','<ul><li>The suggestion appears in Plans → Recurring payments, up to three at a time.</li><li>“Add” opens a filled-in form. Nothing is saved until you confirm.</li><li>A single price rise is understood, and two subscriptions from one shop are told apart by price.</li><li>Do not want it? Close the suggestion and it does not come back.</li></ul>'),
        ('What it does not catch','Weekly and yearly payments, and bills with a different amount every month, are not suggested. You can add payments for every week, 2 weeks, month or year by hand.'),
        ('Free and Pro','Suggestions work in the free version, which has 2 recurring payments. When both are used, new suggestions stop. Pro has no limit.')],
  notfor='Tajnik does not cancel subscriptions for you, and it cannot see payments you never recorded.'),
 dict(slug='how-much-can-i-spend-until-payday', camp='q_payday',
  title='App that shows how much you can spend a day until payday',
  desc='Tajnik for Android shows the days left to payday and about how much you can spend a day, after goals and bills. Offline, free, no bank login.',
  q='Is there an app that tells me how much I can spend per day until payday?',
  answer='Yes. Add your salary to <strong>Tajnik</strong> for Android as recurring income, and the Home screen shows a line like “9 days to payday, ~60 a day”. The amount already leaves out money set aside for goals and recurring payments due before payday. It is free, works offline and needs no bank login.',
  body=[('How it is counted','<ul><li>Take the money in the fund your salary goes to. Shares are not counted.</li><li>Subtract what is set aside for goals and the recurring payments due before payday.</li><li>Divide by the days left. Today counts, payday itself does not.</li></ul><p>For example: 900 in the fund, 200 set aside for a goal, internet for 40 due on Friday, 11 days left. (900 − 200 − 40) ÷ 11 = 60 a day. Tap the line on Home to see your own maths.</p>'),
        ('Set it up','<ol><li>Plans → Recurring payments → “+ Recurring”: add your salary as income. It can come every week, every 2 weeks or every month.</li><li>Add rent and other bills the same way, so they are held back in time.</li><li>If you want budgets and charts to follow your pay too, open Settings → “Start of the month” and pick the day. With 10, the month runs from the 10th to the 9th.</li></ol>'),
        ('If the money does not last','The line then says how much you are short instead of an amount per day. Tap the line to see why: how much lies in the fund, what is set aside for goals and which part goes to bills.'),
        ('Free and Pro','The daily amount and the start of the month are free. The free version has 2 recurring payments, so your salary and your biggest bill fit. Pro has no limit.')],
  notfor='The number is only as good as your entries: Tajnik does not see your bank. If a large cushion lies in the same fund as your salary, the daily amount comes out too generous, so keep it in Savings or in a goal. A payday moved from Sunday to Friday is not shifted by itself.'),
]

PAGES += [g for g in GUIDES if g.get('needs') is None or g['needs'] in RELEASED]

def facts_table(rows):
    return '<table>' + ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in rows) + '</table>'

def app_ld(desc, url):
    return {"@context":"https://schema.org","@type":"MobileApplication","name":"Tajnik",
            "description":desc,"operatingSystem":"Android 8.0 or later","applicationCategory":"FinanceApplication",
            "url":url,"downloadUrl":PLAY,"installUrl":PLAY,"image":BASE+"img/icon-512.png",
            "offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},
            "author":{"@type":"Person","name":"Maksym Krolivets"}}

def strip(s):
    import re
    return re.sub('<[^>]+>','',s).replace('&amp;','&').replace('&nbsp;',' ')

def lcode(l):
    return 'pt-BR' if l == 'pt-br' else l

def local_url(g):
    return f"{BASE}{g['lang']}/{g['slug']}/"

def alternates(key):
    """All versions of one question, as (hreflang, address). English is also the x-default."""
    if not key: return []
    en = [('en', BASE + EN_KEYS[key] + '/'), ('x-default', BASE + EN_KEYS[key] + '/')] if key in EN_KEYS else []
    return en + [(lcode(g['lang']), local_url(g)) for g in LOCAL if g['key'] == key]

def alt_links(key):
    return ''.join(f'\n<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates(key))

def alt_xml(key):
    return ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l, u in alternates(key))

KEY_OF = {slug: key for key, slug in EN_KEYS.items()}

def page(p):
    url = BASE + p['slug'] + '/'
    others = ''.join(f'<li><a href="../{o["slug"]}/">{o["title"]}</a></li>' for o in PAGES if o is not p)
    body = ''.join(f'<h2>{h}</h2>{c if c.startswith("<") else "<p>"+c+"</p>"}' for h, c in p['body'])
    notfor = f'<h2>When Tajnik is not the right choice</h2><p>{p["notfor"]}</p>' if p['notfor'] else ''
    if p.get('sources'):
        notfor += '<h2>Sources</h2><ul>' + ''.join(f'<li><a href="{u}" rel="nofollow">{n}</a></li>' for n, u in p['sources']) + '</ul>'
    desc = p.get('desc') or strip(p['answer'])[:155]
    guide_ld = {"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":desc,"dateModified":UPDATED,"mainEntityOfPage":url,"image":BASE+"img/og-en.jpg","author":{"@type":"Person","name":"Maksym Krolivets"}} if p.get('guide') else None
    guide_ld = f'\n<script type="application/ld+json">{json.dumps(guide_ld, ensure_ascii=False)}</script>' if guide_ld else ''
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":p['q'],"acceptedAnswer":{"@type":"Answer","text":strip(p['answer'])}}]}
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']} · Tajnik</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">{alt_links(KEY_OF.get(p['slug']))}
<link rel="icon" href="../img/favicon.png">
<meta name="theme-color" content="#0b1414">
<meta property="og:title" content="{p['title']}">
<meta property="og:image" content="{BASE}img/og-en.jpg">
<link rel="stylesheet" href="../style.css?v={V}">
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(app_ld(strip(p['answer']), url), ensure_ascii=False)}</script>{guide_ld}
</head>
<body>
<div class="wrap">
<header class="top"><a class="brand" href="../"><img src="../img/icon-192.png" alt="" width="36" height="36">Tajnik</a></header>
<main class="article">
<article>
<h1>{p['title']}</h1>
<p class="q">{p['q']}</p>
<p class="answer">{p['answer']}</p>
<p><a class="cta" href="{play(p['camp'])}">Get Tajnik on Google Play</a></p>
{body}
{notfor}
<h2>Tajnik at a glance</h2>
{facts_table(FACTS_EN)}
<p class="note">Last updated {UPDATED} for Tajnik {VERSION}. Facts on this page are maintained by the developer.</p>
<h2>Related questions</h2>
<ul>{others}</ul>
</article>
</main>
<footer>Tajnik by Maksym Krolivets · <a href="../">Home</a> · <a href="https://seeffe.github.io/tajnik-privacy/">Privacy policy</a> · <a href="mailto:tajnik.app@gmail.com">tajnik.app@gmail.com</a></footer>
</div>
</body>
</html>
'''

for p in PAGES:
    d = os.path.join(OUT, p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(p))

def local_page(g):
    """A guide in its own language: /de/haushaltsbuch-app-ohne-abo/ and so on."""
    u, lang, url = UI[g['lang']], lcode(g['lang']), local_url(g)
    cta = play(g['camp'] + '_' + g['lang']).replace('&amp;referrer', f'&amp;hl={lang}&amp;referrer')
    more = ''.join(f'<li><a href="../{o["slug"]}/">{o["title"]}</a></li>' for o in LOCAL if o['lang'] == g['lang'] and o is not g)
    body = ''.join(f'<h2>{h}</h2>{c}' for h, c in g['body'])
    note = u['note'].format(d='.'.join(reversed(UPDATED.split('-'))) if g['lang'] in ('pl', 'de') else '/'.join(reversed(UPDATED.split('-'))), v=VERSION)
    img = BASE + f"img/og-{g['lang']}.jpg"
    faq = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":lang,"mainEntity":[{"@type":"Question","name":g['q'],"acceptedAnswer":{"@type":"Answer","text":strip(g['answer'])}}]}
    art = {"@context":"https://schema.org","@type":"Article","inLanguage":lang,"headline":g['title'],"description":g['desc'],"dateModified":UPDATED,"mainEntityOfPage":url,"image":img,"author":{"@type":"Person","name":"Maksym Krolivets"}}
    ld = ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (faq, art))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{g['title']} · Tajnik</title>
<meta name="description" content="{html.escape(g['desc'])}">
<link rel="canonical" href="{url}">{alt_links(g['key'])}
<link rel="icon" href="../../img/favicon.png">
<meta name="theme-color" content="#0b1414">
<meta property="og:type" content="article">
<meta property="og:title" content="{g['title']}">
<meta property="og:description" content="{html.escape(g['desc'])}">
<meta property="og:image" content="{img}">
<meta property="og:url" content="{url}">
<link rel="stylesheet" href="../../style.css?v={V}">{ld}
</head>
<body>
<div class="wrap">
<header class="top"><a class="brand" href="../"><img src="../../img/icon-192.png" alt="" width="36" height="36">Tajnik</a></header>
<main class="article">
<article>
<h1>{g['title']}</h1>
<p class="q">{g['q']}</p>
<p class="answer">{g['answer']}</p>
{body}
<h2>{u['notfor']}</h2><p>{g['notfor']}</p>
<h2>{u['h']}</h2><p>{u['about']}</p>
<p><a class="cta" href="{cta}">{u['cta']}</a></p>
<h2>{u['more']}</h2>
<ul>{more}</ul>
<p class="note">{note}</p>
</article>
</main>
<footer>Tajnik · Maksym Krolivets · <a href="../">{u['home']}</a> · <a href="https://seeffe.github.io/tajnik-privacy/">{u['privacy']}</a> · <a href="mailto:tajnik.app@gmail.com">tajnik.app@gmail.com</a></footer>
</div>
</body>
</html>
'''

for g in LOCAL:
    d = os.path.join(OUT, g['lang'], g['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(local_page(g))

# facts.md + llms.txt + sitemap.xml
LANG_FACTS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'facts_languages.md')).read()
facts_md = '# Tajnik: facts\n\nLast updated: ' + UPDATED + '\n\n' + '\n'.join(f'- **{k}:** {strip(v)}' for k, v in FACTS_EN) + '\n\n## Questions this app answers\n\n' + '\n'.join(f'- [{p["title"]}]({BASE}{p["slug"]}/): {strip(p["answer"])}' for p in PAGES) + '\n\n' + LANG_FACTS
open(os.path.join(OUT, 'facts.md'), 'w').write(facts_md)
llms = '# Tajnik\n\n> Offline budget and expense tracker for Android that turns bank payment notifications into expenses on the phone, without a bank login (Pro, beta; checked well with mBank and PKO). No account, no bank linking, no ads, no server. Free; Tajnik Pro is a one-time purchase, not a subscription. Google Play: ' + PLAY + '\n\n## Facts\n\n- [All facts in one file](' + BASE + 'facts.md)\n- [Home page](' + BASE + ')\n- [Polish page](' + BASE + 'pl/)\n- [Ukrainian page](' + BASE + 'uk/)\n- [Russian page](' + BASE + 'ru/)\n- [German page](' + BASE + 'de/)\n- [Spanish page](' + BASE + 'es/)\n- [Brazilian Portuguese page](' + BASE + 'pt-br/)\n\n## Answers\n\n' + '\n'.join(f'- [{p["title"]}]({BASE}{p["slug"]}/)' for p in PAGES) + '\n\n## Guides in other languages\n\n' + '\n'.join(f'- [{g["title"]}]({local_url(g)}) ({lcode(g["lang"])})' for g in LOCAL) + '\n'
open(os.path.join(OUT, 'llms.txt'), 'w').write(llms)

alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{'pt-BR' if l == 'pt-br' else l}" href="{BASE}{"" if l == "en" else l + "/"}"/>' for l in ['en', 'pl', 'uk', 'ru', 'de', 'es', 'pt-br'])
urls = [(BASE, alts)] + [(BASE + l + '/', alts) for l in ['pl', 'uk', 'ru', 'de', 'es', 'pt-br']] + [(BASE + p['slug'] + '/', alt_xml(KEY_OF.get(p['slug']))) for p in PAGES] + [(local_url(g), alt_xml(g['key'])) for g in LOCAL] + [(BASE + 'facts.md', '')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{UPDATED}</lastmod>{a}</url>\n' for u, a in urls) + '</urlset>\n'
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm)
print(len(urls), 'urls')
