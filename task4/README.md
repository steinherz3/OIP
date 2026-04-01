## TfIdfCalculator

Калькулятор TF-IDF для токенов и лемм. Вычисляет веса терминов на основе частоты в документе и обратной частоты документа в коллекции.

### Требования

- **Java 21**
- **Maven**
- Данные из **task2**: папки `processed_tokens/tokens` и `processed_tokens/lemmatized`

### Запуск

```bash
cd task4
mvn compile
mvn exec:java "-Dexec.mainClass=main.java.TfIdfCalculator"
```

### Результат

После выполнения в папке `tf-idf-output/tokens/` будут сохранены файлы с TF-IDF для токенов, в `tf-idf-output/lemmas/` — для лемм. Каждая строка содержит: `термин IDF TF-IDF`.

---

### Как реализовано

По заданию для каждой выкачки из задания 1 нужно посчитать TF и IDF для терминов и для лемм из задания 2, и сохранить отдельные txt-файлы с весами.

В `TfIdfCalculator.java` в `main` зашиты пути `../task2/processed_tokens/tokens` и `.../lemmatized`. Сначала по всем `tokens_*.txt` собираются списки токенов документа и по уникальным терминам наращивается document frequency (`docFrequencies`). Параллельно для файла с тем же именем читается `lemmatized_*` (имя подбирается заменой префикса `tokens_` на `lemmatized_`), строки парсятся в `lemma -> список словоформ`, считается DF лемм (`lemmaDocFrequencies`). Затем для каждого документа: для токенов считается частота в тексте (`groupingBy`), `idf = ln(N/df)`, в выходной файл строка `термин idf tf*idf` (здесь в формуле участвует сырой счётчик вхождений термина). Для лемм: TF суммируется по словоформам через `Collections.frequency(tokens, token)`, нормализуется на `totalTokens`, умножается на `idf`, печать в `tf-idf-output/lemmas/` с именем `lemmas_...`.
