# Nginx

Compose передаёт трафик с loopback в Python через внутреннее DNS-имя `app`. Конфигурация проксирует запросы и добавляет `X-Request-ID`. Access log содержит статус, длительность и ID. Клиентские query strings и заголовки авторизации в этот журнал не пишутся.

Если приложение уже запущено в локальном Compose-проекте, проверьте синтаксис конфигурации внутри его сети.

```bash
docker compose -f compose/compose.yaml run --rm --no-deps --entrypoint nginx nginx -t
```
