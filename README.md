# VPe05 — логи в Loki и Grafana

1. Запустите Loki и Grafana командой `docker compose up -d`.
2. Откройте Grafana по адресу `http://127.0.0.1:3000`. Источник Loki уже настроен.
3. Импортируйте `dashboard.json` через **Dashboards → New → Import**.
4. Отправьте тестовую запись командой `python app/send_test_log.py --level info "Проверка VPe05"`.
5. Выберите **Application → vpe05**. Запись появится в **Recent logs**, а уровень — в **Logs by level**.

Функция `send_log_to_loki` отправляет запись напрямую на `POST /loki/api/v1/push`.
Оба порта привязаны к loopback. При запуске на VPS интерфейс Grafana доступен через SSH-туннель.
