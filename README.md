# Как запустить

В корне репозитория вызвать:

```
docker compose up
```

# Как настроить

Настройку будем проводить в веб-интерфейсе Moira

1. Создаем триггер. Идём в на главную страницу мойры (`localhost:8080/`) и тыкаем Add trigger:
    ![screenshot_add_trigger](create-trigger-button.png)
    - В формочке как название триггера пишем что угодно, как и в описание триггера.
    - В качестве Data Source выбираем Prometheus Remote
    - В таргет впишите метрику `user_requests_total` (или любую другую метрику, которую вы можете увидеть в `localhost:8000/metrics`)
    - Выбирайте `Watch for value rising`
    - Для метрики, которую я вписал выше подходят значения: WARN - 5; ERROR - 10;
    - В tags впиши "test" `Add tag test`
    - Тыкай Add Trigger
    ![screenshot_trigger_form](create-trigger-window.png)
2. Нужно создать канал доставки алертов.
    - Идём в раздел Notifications и жмём кнопку Add Channel.
    ![screenshot_channel_button](create-channel-button.png)
    - В модалке выбираем тип контакта - webhook, в качестве значения нужно вставить урл до контейнера alert-receiver, например такой: `http://alert-receiver:8080/moira/alert` (путь может быть любой, а не только /moira/alert). Contact Name выбери любое
    - Жми `Add and test`. В логах docker compose ты должен увидеть сообщение о входящем запросе из контейнера `alert-receiver-1`
    ![screenshot_channel](create-channel.png)

3. Создаём подписку. Подписки связывают триггеры с контактами.
    - В разделе Notifications жми на кнопку `Add Subscription`.
    ![screenshot_sub_button](create-sub-button.png)
    - Заполни модалку как на скриншоте
    - Жми `Add and test`
    - Теперь ты должен увидеть ещё одно сообщение от контейнера `alert-receiver-1`
    ![screenshot_sub_window](create-sub-window.png)

4. Теперь в зависимости от значения указанной в триггере метрики (актуальные значения можно смотреть в `localhost:8000/metrics`). Чтобы увеличить значение метрики `user_requests_total`, просто перейди на `localhost:8000`
