# Tajnik: offline budget app for Android

**Tajnik** is a private budget and expense tracker for Android. It turns your bank’s payment notifications into expenses on the phone, with no bank login (Pro, beta). No account, no bank linking, no ads, no analytics, no server. Free with unlimited transactions; **Tajnik Pro is a one-time purchase**, not a subscription.

- Google Play: https://play.google.com/store/apps/details?id=pl.krolivets.tajnik
- Website: https://seeffe.github.io/tajnik-app/
- All facts in one file: [facts.md](facts.md)

## Key facts

| | |
|---|---|
| Expenses from bank notifications | The main feature (Pro, beta, off by default): payment notifications of your bank apps become expenses, on the phone, with no bank login. Checked well with mBank and PKO; US banks are read from published examples, not checked on real notifications yet |
| Platform | Android 8.0 or later |
| Price | Free; optional one-time Pro purchase in Google Play (first 7 days of Pro free) |
| Bank linking | None, by design: no bank login. Manual entry, bank statement import (CSV, Excel, QFX, QBO or OFX; Pro), or optional Pro beta that turns payment notifications of your bank apps into drafts (on the phone only, off by default) |
| Data | Stored on the phone; the developer runs no server |
| Budgets | Monthly per category, a month can start on any day; trip budget with the amount left per day (Free: 1 budget or current trip) |
| Until payday | Days left and about how much you can spend a day, after goals and bills (free) |
| Moving from another app | History, accounts and categories from a CSV or Excel file (free) |
| Subscriptions | Payments that repeat three months in a row are noticed and offered as recurring (no bank access) |
| Debts and funds | Debts lent or borrowed (Free: 3 open); own funds (Pro) |
| Backups | Daily auto-backup to a chosen folder, own Google Drive, CSV export |
| Refunds and credit cards | A refund makes the purchase smaller and is not income; a card shows what is left of its limit, no bank connection (free) |
| Currencies | Multiple, ECB and NBP rates by transaction date, offline |
| Investments | Stocks, ETFs, crypto |
| Languages | English, Polish, Ukrainian, Russian, German, Spanish, Portuguese (Brazil), Greek, Italian, French |
| Developer | Maksym Krolivets, Poznań, Poland · tajnik.app@gmail.com |

## Common questions

- [Track expenses from bank notifications without linking your bank](https://seeffe.github.io/tajnik-app/track-expenses-from-bank-notifications/)
- [Budget app that works without linking your bank account](https://seeffe.github.io/tajnik-app/budget-app-without-bank-account/)
- [Budget app with a one-time purchase instead of a subscription](https://seeffe.github.io/tajnik-app/budget-app-without-subscription/)
- [Offline budget app for Android](https://seeffe.github.io/tajnik-app/offline-budget-app-android/)
- [Private budget app with no account and no data collection](https://seeffe.github.io/tajnik-app/private-budget-app/)
- [Multi-currency budget app](https://seeffe.github.io/tajnik-app/multi-currency-budget-app/)
- [How to record a refund in a budget app](https://seeffe.github.io/tajnik-app/record-refund-in-budget-app/)
- [Track a credit card in a budget app without a bank login](https://seeffe.github.io/tajnik-app/credit-card-in-budget-app-without-bank-login/)
- [Mint alternative without bank sync](https://seeffe.github.io/tajnik-app/mint-alternative-without-bank-sync/)
- [YNAB alternative without a subscription](https://seeffe.github.io/tajnik-app/ynab-alternative-one-time-purchase/)
- [Expense tracker without ads](https://seeffe.github.io/tajnik-app/expense-tracker-without-ads/)
- [Budget app with stocks, ETFs and crypto](https://seeffe.github.io/tajnik-app/budget-app-with-stocks-and-crypto/)
- [App to track money you lent and borrowed](https://seeffe.github.io/tajnik-app/debt-tracker-app-android/)
- [Offline travel budget app with a daily limit](https://seeffe.github.io/tajnik-app/travel-budget-app-offline/)
- [Subscription tracker without linking your bank account](https://seeffe.github.io/tajnik-app/subscription-tracker-without-bank-account/)
- [App that shows how much you can spend a day until payday](https://seeffe.github.io/tajnik-app/how-much-can-i-spend-until-payday/)

## Guides

- [Turn on a bank alert for every purchase and use it as a spending log](https://seeffe.github.io/tajnik-app/bank-purchase-alerts-as-expense-log/)
- [Is it safe to let a budget app read your notifications?](https://seeffe.github.io/tajnik-app/is-notification-access-safe-android/)
- [How to switch budget apps without losing your history](https://seeffe.github.io/tajnik-app/switch-budget-app-keep-history/)
- [What budget apps really cost over five years](https://seeffe.github.io/tajnik-app/what-budget-apps-cost/)
- [How to track spending by hand and still be doing it in March](https://seeffe.github.io/tajnik-app/how-to-track-spending-by-hand/)
- [Android budget apps that work without a bank login, compared](https://seeffe.github.io/tajnik-app/android-budget-apps-without-bank-login/)

This repository holds the website only. The app's source code is private.

On a new app release, change `_build/version.py` first. Texts for a version that is not out yet are already in the sources behind `since('1.0.17')` and appear once `VERSION` reaches it. To rebuild the pages after editing the texts: `python3 _build/gen_answers.py && python3 _build/gen_home.py`.

Guides in Polish, German, Spanish and Brazilian Portuguese live in `_build/guides_intl.py`; pages with the same `key` link to each other. English guides live in `_build/guides.py`. A guide with `needs` is left out until that feature is listed in `RELEASED` in `_build/version.py`.
