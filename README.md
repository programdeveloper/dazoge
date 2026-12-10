## Dazoge

dazoge.org — ენერგოეფექტური ღუმელების თანადაფინანსების საიტი (Frappe v15 აპი).

### რა არის შიგნით

| რა | სად |
|---|---|
| მწარმოებლები, მოდელები, ფასები, მახასიათებლები, ფოტოები | DocType-ები: `Dazoge Manufacturer`, `Dazoge Stove Model` (+ ცხრილები `Dazoge Stove Photo`, `Dazoge Stove Spec`) — იცვლება Frappe-ის ადმინიდან |
| განაცხადები საიტიდან | DocType `Dazoge Application` (სტატუსი: ახალი / დაკავშირებულია / დამტკიცებულია / უარყოფილია). წვდომა მხოლოდ System Manager-ს |
| გვერდები | `dazoge/www/`: `index` (მთავარი), `manufacturer`, `stove`, `cofinance`, `apply` |
| საერთო ჰედერი/ფუტერი | `dazoge/templates/dazoge_base.html` (ცვლის Frappe-ის სტანდარტულ navbar/footer-ს) |
| მისამართები | `/` · `/manufacturers/<slug>` · `/manufacturers/<slug>/<model>` · `/cofinance` · `/apply` (`hooks.py → website_route_rules`) |
| სტილი / სკრიპტი | `public/css/dazoge.css`, `public/js/dazoge.js` (ფონტი Noto Sans Georgian ჩაშენებულია `public/fonts`) |
| საწყისი მონაცემები | `public/catalog/catalog.json` + სურათები. იტვირთება `bench migrate`-ის დროს, **მხოლოდ თუ მწარმოებლების ცხრილი ცარიელია** (`dazoge/setup/seed.py`) |

### გაშვება

```bash
bench get-app /path/to/dazoge        # ან git url
bench --site <site> install-app dazoge
bench --site <site> migrate          # ქმნის ცხრილებს და ტვირთავს 7 მწარმოებელს / 48 მოდელს
bench build --app dazoge
```

### გასათვალისწინებელი

- კოდი დაწერილია Frappe v15-ზე, მაგრამ **ნამდვილ bench-ზე ჯერ არ გაშვებულა**: შაბლონები და ლოგიკა ლოკალურ სიმულაციაში გავტესტე. პირველ `migrate`-ზე შეიძლება DocType JSON-ში წვრილმანი შესწორება დასჭირდეს.
- `dazoge_base.html` აკეთებს override-ს `{% block content %}`-ზე `templates/web.html`-ში. თუ თქვენს ვერსიაში ბლოკის სახელი განსხვავდება, აქ უნდა შეიცვალოს.
- განაცხადის ფორმა: `dazoge.api.submit_application` (guest, rate limit 8/საათი IP-ზე, honeypot ველი). პირადი ნომერი ინახება ღია ტექსტად — საჭიროების მიხედვით დაამატეთ დაშიფვრა/წვდომის შეზღუდვა და ელფოსტით შეტყობინება (Notification).
- დიზაინის display ფონტი (Futura 100 GEO) ლიცენზირებული ფაილის გარეშე არ ჩანს: ახლა Noto Sans Georgian 900 დგას. ფაილის მიღებისას `--dz-display` ცვლადი `dazoge.css`-ში.
- ცარიელი მახასიათებლები (წონა, გათბობის ფართი, საწვავის ტიპი...) საიტზე არ ჩანს, ადმინში შეივსება და გამოჩნდება.
- ძველი ფაილები (`public/images/*.svg|png|jpg`) დარჩა; ახალი გვერდები იყენებენ `01.jpg`, `dazoge.svg` და ახლად დამატებულ `logo-stove.svg`, `facebook.svg`, `cof-step-*.svg`.

#### License

mit
