"""Longer pages: guides and comparisons. Same shape as PAGES in gen_answers.py, plus `sources`.
Prices and facts about other apps were read on their own sites on CHECKED.
In the guide about moving, name only apps whose real export files were tested. Check them again before changing the date.
A guide with `needs` stays out of the site until that feature is in RELEASED (version.py)."""

CHECKED = '22 December 2026'

GUIDES = [
 dict(slug='what-budget-apps-cost', camp='g_cost', guide=True,
  title='What budget apps really cost over five years',
  desc='YNAB, Monarch, EveryDollar and Goodbudget over five years, next to a one-time purchase. Prices from their own sites, December 2026, and what you get for them.',
  q='How much does a budget app cost if you keep using it?',
  answer='At today\'s yearly prices, five years cost about <strong>$545 for YNAB</strong>, <strong>$500 for Monarch Core</strong> and <strong>$400 for Goodbudget Premium or EveryDollar Premium</strong>. A one-time purchase stays what it was on day one: Tajnik Pro is $4.99 in the US. What the subscriptions add is mostly bank sync and access on several devices.',
  body=[('The numbers','<div class="tablewrap"><table class="cmp"><tr><th>App and plan</th><th>One year</th><th>Five years</th><th>Free version</th></tr>'
        '<tr><td>YNAB</td><td>$109</td><td>$545</td><td>No, 34-day trial</td></tr>'
        '<tr><td>Monarch Core</td><td>$99.99</td><td>$499.95</td><td>No free plan listed</td></tr>'
        '<tr><td>Goodbudget Premium</td><td>$80</td><td>$400</td><td>Yes: 20 envelopes, 1 account, 2 devices</td></tr>'
        '<tr><td>EveryDollar Premium</td><td>$79.99</td><td>$399.95</td><td>Yes, with manual entry</td></tr>'
        '<tr><td>Tajnik Pro</td><td>$4.99 once</td><td>$4.99</td><td>Yes: unlimited entries</td></tr></table></div>'
        f'<p class="note">US prices before tax, yearly plans, read on each app\'s own site on {CHECKED}. Paying monthly costs more: $14.99 a month for YNAB or Monarch, $17.99 for EveryDollar, $10 for Goodbudget. The five-year column assumes prices do not change.</p>'),
        ('What you pay a subscription for','<ul><li><strong>Bank sync.</strong> Connecting to banks is a running cost for the maker, so apps that do it tend to charge every month.</li><li><strong>Several devices.</strong> A web version and shared budgets need a server.</li><li><strong>A method and support.</strong> YNAB teaches its own way of budgeting. EveryDollar Premium includes coaching.</li></ul><p>If you use these, a subscription is a fair deal. If you type expenses in yourself on one phone, you are paying for things you do not touch.</p>'),
        ('Three questions before you subscribe','<ol><li>Would I still use this app if the bank connection broke for two weeks?</li><li>Do I open it on more than one device?</li><li>Can I take my history out as a file if I stop paying?</li></ol><p>EveryDollar, for example, lists CSV export under Premium. In Tajnik, export and backups are free.</p>'),
        ('Where Tajnik is on this list','<p>I make Tajnik, so read this page with that in mind. It is cheap because there is no server and no bank connection to pay for. The free version has unlimited entries, with limits on extras such as budgets (1) and currencies (3). Pro removes the limits, once.</p>')],
  notfor='If you want bank sync, a web version or a budget shared with your partner, Tajnik does not have them. One of the apps above will serve you better.',
  sources=[('YNAB pricing','https://www.ynab.com/pricing'),('Monarch pricing','https://www.monarch.com/pricing'),('Goodbudget plans','https://goodbudget.com/signup/'),('EveryDollar','https://www.ramseysolutions.com/money/everydollar')]),

 dict(slug='how-to-track-spending-by-hand', camp='g_hand', guide=True,
  title='How to track spending by hand and still be doing it in March',
  desc='A plan for the first month of tracking expenses by hand: what to write down, what to skip, and what to do after you miss a week.',
  q='How do I start tracking my spending without quitting after two weeks?',
  answer='Write each expense down when you pay, use a dozen categories at most, and do not set a budget in the first month. If you miss a few days, <strong>do not reconstruct them</strong>: enter one correcting sum and carry on. Any app, notebook or spreadsheet works for this.',
  body=[('Why people quit','<p>Mostly not from laziness. In a US Consumer Financial Protection Bureau study of budgeting, people without a budget named uncertain income or expenses as the main reason, and nearly one in five said it was too much of a hassle. The sample was small, so treat it as a hint, but it matches what most of us know: the system was too heavy.</p>'),
        ('Week 1: only write','<ul><li>Enter the amount and a category right at the till. Later means never.</li><li>Take the categories your app came with. Do not design your own yet.</li><li>Skip notes, tags and photos unless you will need the receipt.</li><li>Put the button where your thumb is: a widget, a quick-settings tile, the home screen.</li></ul>'),
        ('Week 2: let the regular payments go','<p>Rent, phone, subscriptions. They are the same every month, so set them up once as recurring payments. What is left to type is the part you can actually change: food, fun, transport.</p>'),
        ('Weeks 3 and 4: look, do not fix','<p>Once a week, open the chart for two minutes. You are looking for one surprise, not for a verdict. There is usually one category that costs more than you would have guessed.</p>'),
        ('Month 2: one budget','<p>Pick the category that surprised you and give it a limit a little below last month. One. Five budgets at once are five ways to fail by the 10th.</p>'),
        ('When you miss a week','<p>You will. Check how much money you really have in the bank and in your wallet, compare it with the app, and enter the difference as one line called “lost week”. The total is right again and you have lost two minutes. Trying to rebuild seven days from memory is the moment people quit.</p>'),
        ('Doing it in Tajnik','<p>I make Tajnik, an Android app built for this way of working, so here is how the steps map to it. The “+ Expense” tile in quick settings opens the form from anywhere. Recurring payments write themselves on their day. After a lost week, tap the account on the home screen and enter what is on it now: Tajnik records the difference. The free version is enough for the whole plan: unlimited entries, one budget and two recurring payments.</p>')],
  notfor='If you make dozens of card payments a week and do not want to touch any of them, manual tracking will annoy you. Choose an app with bank sync.',
  sources=[('CFPB: Consumer Insights on Managing Spending (2017)','https://files.consumerfinance.gov/f/documents/201702_cfpb_Consumer-Insights-on-Managing-Spending.pdf')]),

 dict(slug='android-budget-apps-without-bank-login', camp='g_compare', guide=True,
  title='Android budget apps that work without a bank login, compared',
  desc='Tajnik, Cashew, Goodbudget and YNAB without a bank connection: account, sync between devices, price, and which one fits you.',
  q='Which Android budget apps can I use without connecting my bank?',
  answer='<strong>Cashew</strong> and <strong>Tajnik</strong> keep your data on the phone and need no account to start. <strong>Goodbudget</strong> and <strong>YNAB</strong> also work with manual entry, but through an account with them. Choose Cashew if you want sync between devices, Goodbudget for envelopes shared at home, YNAB for its method, and Tajnik for several currencies and investments with no account at all.',
  body=[('Side by side','<div class="tablewrap"><table class="cmp"><tr><th></th><th>Tajnik</th><th>Cashew</th><th>Goodbudget</th><th>YNAB</th></tr>'
        '<tr><td>Account with the maker</td><td>No</td><td>No. Google sign-in for backup and sync</td><td>Yes</td><td>Yes</td></tr>'
        '<tr><td>Where the data is</td><td>On the phone</td><td>On the device, sync through your Google Drive</td><td>On their servers</td><td>On their servers</td></tr>'
        '<tr><td>Sync between devices</td><td>No</td><td>Yes</td><td>Yes, 2 devices free, 5 in Premium</td><td>Yes</td></tr>'
        '<tr><td>Bank sync if you change your mind</td><td>No</td><td>Not described in its FAQ</td><td>Premium, US banks</td><td>Yes</td></tr>'
        '<tr><td>Paid version</td><td>$4.99 once</td><td>Subscription or lifetime</td><td>$10 a month or $80 a year</td><td>$14.99 a month or $109 a year</td></tr></table></div>'
        f'<p class="note">Read on each app\'s own site on {CHECKED}. US prices before tax.</p>'),
        ('Pick by what you need','<ul><li><strong>Two phones, one budget:</strong> Goodbudget, or Cashew if you share a Google account. Not Tajnik.</li><li><strong>You want to be taught a method:</strong> YNAB.</li><li><strong>You live between currencies, or hold stocks and crypto:</strong> Tajnik converts each entry at the rate of its day and keeps investments next to the budget.</li><li><strong>You want no account and no company server:</strong> Tajnik, or Cashew without sign-in.</li></ul>'),
        ('Who wrote this','<p>I make Tajnik, so I am not neutral. That is why the table says plainly where the others are better. If something here is out of date, write to <a href="mailto:tajnik.app@gmail.com">tajnik.app@gmail.com</a> and I will fix it.</p>')],
  notfor='You need sync between devices, an iPhone version or a web version. Tajnik has none of these.',
  sources=[('Cashew FAQ','https://cashewapp.web.app/faq.html'),('Goodbudget plans','https://goodbudget.com/signup/'),('YNAB pricing','https://www.ynab.com/pricing')]),

 dict(slug='switch-budget-app-keep-history', camp='g_move', guide=True, needs='move',
  title='How to switch budget apps without losing your history',
  desc='Export a CSV or Excel file from your old budget app and import it into Tajnik with accounts, categories and transfers. Free, on the phone.',
  q='Can I move my expenses from another app to Tajnik?',
  answer='Yes. Export a <strong>CSV or Excel (.xlsx) file</strong> from your old app and open it in Tajnik: Settings → “Backups and data” → “Import from a bank or another app” → “Another money app”. Operations, accounts, categories and transfers come over, and you see everything before it is saved. It is free, and the file is read on your phone.',
  body=[('Step by step','<ol><li>In the old app, find “Export” in its settings and save a CSV or Excel file. A PDF or the app\'s own backup file will not work.</li><li>In Tajnik, open the import and choose the file.</li><li>Check what goes where: accounts, categories, and the money you have now. If a sum is different from your bank, type the real one. The history stays, the balance is corrected.</li><li>Press “Move”. If you do not like the result, Settings has “Undo the last change”.</li></ol>'),
        ('Which apps','<p>Tajnik recognises the columns, not the app. It has been checked with files from Monefy and Money Manager. From another app, any table with a date and an amount has a good chance. If the columns are read wrongly, you can set them by hand.</p>'),
        ('Good to know','<ul><li>The same file imported twice does not double anything.</li><li>Some apps charge for export, so check that first.</li><li>Dates like 03/04/2026 can mean March or April. Tajnik asks instead of guessing.</li><li>Do it before you cancel the old subscription, while the export still works.</li></ul>')],
  notfor='Budgets, goals and recurring payments are not in these files, so set them up again. It takes a few minutes.',
  sources=[]),
]
