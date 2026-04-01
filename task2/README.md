## Tokenizer

Скрипт для обработки HTML‑страниц из проекта `task1`: извлекает текст, токенизирует его, удаляет стоп‑слова и строит лемматизированные списки токенов.

### Требования

- **Python 3.12**
- Установленные зависимости из `requirements.txt`:

  ```bash
  pip install -r requirements.txt
  ```

### Запуск

1. Убедитесь, что в соседнем проекте `task1` уже скачаны страницы и есть папка `task1/downloaded_pages`.
2. Перейдите в папку `task2`:

   ```bash
   cd task2
   ```

3. (Рекомендуется) создать и активировать виртуальное окружение Python.
4. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

5. Запустите скрипт:

   ```bash
   python tokenizer.py
   ```

Во время первого запуска `nltk` автоматически скачает необходимые ресурсы (`punkt`, `stopwords`).

### Результат

После выполнения в папке `processed_tokens` появятся две подпапки:

- `processed_tokens/tokens` — файлы `tokens_имя_страницы.html.txt` с очищенными токенами;
- `processed_tokens/lemmatized` — файлы `lemmatized_имя_страницы.html.txt` с леммами и соответствующими им формами слов.

### Как реализовано

По заданию из сохранённых документов нужно получить список токенов без дубликатов стоп-слов, союзов, предлогов, чисел и «мусора», затем сгруппировать формы по леммам и сдать два txt в указанном формате.

В `tokenizer.py`: `extract_text_from_html` открывает файл и через `BeautifulSoup(..., 'html.parser').get_text()` снимает текст со страницы. `tokenize_and_filter` вызывает `wordpunct_tokenize` по строке в нижнем регистре, фильтрует токены регуляркой только на кириллицу и вычитает множество `stopwords.words('russian')`. `lemmatize_and_group` для каждого токена берёт `MorphAnalyzer().parse(token)[0].normal_form` и складывает словоформы в `defaultdict(set)` по лемме. `process_documents` обходит `downloaded_pages`, для каждого `.html` вызывает цепочку выше и пишет результаты: `write_tokens_to_file` — по одному токену на строку в `processed_tokens/tokens/`; `write_lemmatized_tokens_to_file` — строки `лемма форма1 форма2 ...` в `processed_tokens/lemmatized/`. В начале скрипта один раз качаются ресурсы NLTK (`punkt`, `stopwords`).
