# Yusr (يُسر) — арабский по «Al-Arabiyya Bayna Yadaik» (мобильная PWA)

Лёгкое веб-приложение (React + Vite, без Flutter), ставится на телефон с сайта и работает офлайн.
Интерфейс: арабский (RTL), английский, русский. Название меняется в `src/config.ts`.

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
- `public/img/<книга>/<юнит>/` — фото, вырезанные из сканов (`tools/detect.py`, `tools/crops.py`).
- `public/pages/b1a/NNN.webp` — страницы учебника (кнопка «Страница учебника» в каждом уроке).
- Типы шагов урока: диалог, слова, выбор, сопоставление, порядок, речевой образец, таблица грамматики,
  звуки, «слушай и повторяй», ответ на вопрос, буквы, обводка пальцем, «найди лишнее», аудио/видео.

## Аудио и видео (пока заглушки)
Файл `public/audio/<ключ>.mp3`, ключ считается из арабского текста (`src/audio.ts → audioKey`), и список
ключей в `public/audio/manifest.json`. Пока файла нет, играет синтез речи телефона (если есть арабский голос),
иначе кнопка «Аудио скоро». Для видео шаг `media` с полем `src`.

## Как назначить администратора (для владельца)
В приложении этой инструкции нет: роль админа назначается только из Cloud Shell проекта Firebase.
1. Войдите в приложение своим аккаунтом и узнайте UID (Firebase Console → Authentication → столбец User UID).
2. В Cloud Shell проекта выполните (подставьте UID):
```bash
UID_=ВАШ_UID
curl -s -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: yusr-arabic" \
  -H "Content-Type: application/json" -d '{"fields":{"since":{"stringValue":"owner"}}}' \
  "https://firestore.googleapis.com/v1/projects/yusr-arabic/databases/(default)/documents/admins/$UID_"
```
3. Откройте приложение заново. Коллекция `admins` из приложения закрыта на запись, поэтому только так.

## Проверка базы (только чтение)
`python3 tools/check/report.py` в Cloud Shell: показывает прогресс, похожий на скопированный между аккаунтами,
и все дополнительные файлы уроков. Ничего не меняет.
