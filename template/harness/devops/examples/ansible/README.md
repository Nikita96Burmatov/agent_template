# Ansible NGINX TLS — reference only (v6.1)
Роль для выделенного внешнего NGINX на Debian/Ubuntu с systemd и root master. Полностью управляет `/etc/nginx/nginx.conf` (не для shared NGINX); два HTTPS ingress Istio с общим hostname в сертификатах upstream. Не запускается bootstrap. Не содержит секретов. Не управляет DNS, firewall, SELinux, VIP/HA или выдачей сертификатов автоматически.

## Подготовка
1. Согласовать OpenSpec, версии ansible-core/nginx/OpenSSL, пакеты, IP/DNS, SAN, цепочку CA, SSH host keys, выделенные хосты, окна изменений и rollback. Заменить `.invalid`; скопировать пример в согласованный `ansible/`. При необходимости адаптировать для других ОС, репозиториев, service paths, mTLS. Не использовать эту роль поверх общего nginx.
2. Оператор получает fullchain, незашифрованный приватный ключ (root-only) и доверенную upstream CA из утверждённой PKI, например HashiCorp Vault PKI. Сохранить их вне Git на защищённом контроллере. Не выводить значения, не передавать в LLM. Ansible Vault — отдельный инструмент шифрования, не HashiCorp Vault. Vault auth, выдача и renewal требуют отдельного согласования. Не использовать root token; TTL и политика ротации определяются PKI.
3. В inventory/group_vars/nginx_edge.yml установить реальные hostname/peers и абсолютные пути; `nginx_edge_tls_release` — уникальный ID на комплект. `nginx_edge_dedicated: true` только после проверки владения конфигом. Оператор явно разрешает apply, не агент. Не передавать ключи через extra-vars.

## Локальная проверка
```bash
cd harness/devops/examples/ansible
ansible-playbook -i inventory/example.yml site.yml --syntax-check
ansible-lint site.yml
```
Использовать установленный совместимый ansible-core; `--check` обращается к целевым хостам, требует разрешения и проверяет только входы. Не считать это проверкой nginx. Для реального запуска сначала проверить в лаборатории.

## Операторское развёртывание (не запускать автоматически)
После отдельного согласования, с реальным инвентарём и валидными файлами:
```bash
ansible-playbook -i inventory/example.yml site.yml --limit edge-a.example.invalid -e nginx_edge_apply_approved=true
```
Заменить примерный `--limit` на реальный хост. Роль устанавливает пакеты с policy_rc_d=101, доставляет неизменяемый релиз, проверяет SHA-256, права, срок, hostname и пару ключ/сертификат, тестирует кандидат через `nginx -t -c`, затем устанавливает конфиг и запускает/перезагружает сервис. Проверить TLS полной цепочки с доверенного клиента, HTTP readiness, обе upstream TLS цепочки, SNI, распределение и отказ одного плеча. После успешных проверок повторить для следующего edge. `serial: 1` сам по себе не гарантирует доступность. Повтор с тем же комплектом и ID должен не менять файлы и не инициировать reload (проверить в lab). Проверки hostname/expiry не заменяют проверку доверия и revocation.

## Ротация и rollback
Подготовить новый комплект с новым release ID, повторить в canary, проверить TLS и здоровье upstream. Не удалять предыдущий релиз до подтверждения. Для rollback оператор выбирает предыдущие источники/ID и проверенный конфиг; при необходимости восстанавливает резервную копию nginx.conf после проверки `nginx -t -c /path/to/backup`, затем `nginx -t` и reload. Автоматического rollback нет; если reload не прошёл, остановить rollout и проверить фактическую конфигурацию. Старые ключи удалить по согласованной retention policy. Не хранить их в журнале Harness. Проверки каталога предполагают доверенный root и отсутствие конкурентного управления хостом.

Active-active uses equal weights by default; active-passive marks second peer as backup. NGINX OSS passive health, static DNS resolution on config load, common upstream SNI, no explicit retries of non-idempotent requests. Shared state, active health checks, dynamic DNS, upstream mTLS, frontend edge HA require separate design. Never disable proxy_ssl_verify.
