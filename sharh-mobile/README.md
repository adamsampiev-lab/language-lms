# Sharh (شَرْح)

Отдельное приложение, начатое 2027-01-01 как копия Yusr (папка `arabiyya-mobile`, коммит f6db7774).
Yusr живёт своей жизнью: правки туда и обратно сами не переносятся.

- Имя: `src/config.ts` (и `index.html`). Контакты и цены там же, пока пустые.
- База: `src/firebase-config.ts` пустой, поэтому приложение работает как демо в одном браузере. Нужен СВОЙ проект
  Firebase; настройки Yusr сюда не вставлять.
- Скрипты в `tools/` ждут номер проекта вместо `SET-PROJECT-ID`.


Лёгкое веб-приложение (React + Vite, без Flutter), ставится на телефон с сайта и работает офлайн.
Интерфейс: русский и арабский (RTL). Название меняется в `src/config.ts`.

## Запуск
```bash
npm install
npm run dev        # http://localhost:5173, контент собирается автоматически
npm run build      # готовый сайт в dist/ (можно выложить на любой хостинг)
```
Нужны Node 20+ и Python 3.

## Как устроено
- `content-src/b1/u01.py` — уроки юнита, написанные как данные Python. `python3 content-src/build.py`
  превращает их в `public/content/b1/b1u01.json` и обновляет `index.json` (все 64 юнита) и `words.json`.
- `content-src/catalog.py` — названия всех юнитов 4 книг и страницы сканов.
- `public/img/<уровень>/<юнит>/*.svg`: рисованные анимированные сцены (`tools/illustrate/build_svg.py`).
- `content-src/pages/`: исходные страницы для набора текста; в приложение и в сборку они не входят.
- Типы шагов урока: диалог, слова, выбор, сопоставление, порядок, речевой образец, таблица грамматики,
  звуки, «слушай и повторяй», ответ на вопрос, буквы, обводка пальцем, «найди лишнее», аудио/видео.

## Аудио
Файл `public/audio/<ключ>.mp3`, ключ считается из арабского текста (`src/audio.ts`, `audioKey`). Список ключей
`public/audio/manifest.json` собирает `python3 tools/tts/manifest.py`. Без записи кнопка показывает «Аудио скоро»;
синтетический голос устройства не используется.

## Доступ к урокам (owner, 2027-01-02)
Всё открыто только репетитору (`admins`). Ученику: алфавит и урок 1, дальше следующий урок после пройденного, плюс то,
что открыл репетитор (карточка ученика, домашнее задание, живой урок). Гостю только урок 1. Оплата уроков не открывает.
Правила в `src/access.ts`. Все уровни в списках видны сразу (`DRAFTS=1` в `npm run content`), закрытое с замком.
`VITE_LOCKS=0` = показ без замков (`tools/sample.mjs`).

## Выкладка
`tools/firebase.sh` в Cloud Shell: свой проект Firebase «Sharh App», вход по почте, база, сборка и сайт. Повторный
запуск = обновление. `firebase.sh admin ПОЧТА` делает зарегистрированный аккаунт
админом (Адам), `firebase.sh coadmin ПОЧТА` соадмином и репетитором (Осман): своих ролей он не раздаёт и готовые уроки не правит. Загрузка видеофайлов
выключена, пока в проекте нет платного плана (Storage); видео по ссылке работают.

## Проверки
- `npx tsc --noEmit -p .`: типы (не запускать `tsc -b`).
- `sh tools/rules-test/run.sh`: правила базы в эмуляторе Firebase (нужна Java).
- `VITE_DEMO=1 npx vite build`: сборка без сервера, аккаунты хранятся в этом браузере.

## Как назначить администратора (для владельца)
В приложении этой инструкции нет: роль админа назначается только из Cloud Shell проекта Firebase.
1. Войдите в приложение своим аккаунтом и узнайте UID (Firebase Console → Authentication → столбец User UID).
2. В Cloud Shell проекта выполните (подставьте UID):
```bash
UID_=ВАШ_UID
curl -s -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: SET-PROJECT-ID" \
  -H "Content-Type: application/json" -d '{"fields":{"since":{"stringValue":"owner"}}}' \
  "https://firestore.googleapis.com/v1/projects/SET-PROJECT-ID/databases/(default)/documents/admins/$UID_"
```
3. Откройте приложение заново. Коллекция `admins` из приложения закрыта на запись, поэтому только так.

## Проверка базы (только чтение)
`python3 tools/check/report.py` в Cloud Shell: показывает прогресс, похожий на скопированный между аккаунтами,
и все дополнительные файлы уроков. Ничего не меняет.

## Look and scope (owner, 2027-01-01)

- «Библиотека» (the client's choice, 2027-01-02): units are books. `src/components/Book.tsx` = cover and spines,
  `src/components/Fold.tsx` = lesson tabs as one piece of glass with the page, the rail is in `shell.tsx`. Text on the
  background is light, text on glass dark («two inks» in `src/look.css`).
- No eyes or mouths in pictures (`tools/faces.py`), «Аллагь» instead of «Аллах» (`tools/spelling.py`): both run by
  themselves after `tools/from-yusr.sh`; new pictures need `python3 tools/faces.py`.
- The approved look lives in `src/look.css` (glass, background, corners, home) over the colour tokens at the top of `src/styles.css`; the background pattern and the glass edge are in `src/components/Glass.tsx`. Corners stay small: 18px outside, 14 and 12px inside.
- Never put `backdrop-filter` on `.panel`: windows opened from inside a panel are `position: fixed` and would be caught in it.
- One copy = one tutor (the account listed in `admins`). There is no appointing of tutors, no co-admins and no commission. The database rules still know those collections; nothing writes to them.
- Interface: Russian and Arabic only. English stays in the lesson data and is not shown.

## Demo for a client (GitHub Pages)

`node tools/demo-site.mjs b1u01 ../docs/sharh` rebuilds the site in `docs/sharh` (demo data, unit 1 only, closed to search engines). GitHub: Settings → Pages → Deploy from a branch → this branch, folder `/docs`.
