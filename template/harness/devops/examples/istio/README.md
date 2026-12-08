# Istio

Helm генерирует Gateway, VirtualService, PeerAuthentication и DestinationRule. Готовый рендер в `kubernetes/` показывает базовый набор и вариант с mesh. Для сервиса без mesh используйте dev values.

- Для stage/prod нужны установленные Istio CRD, ingress gateway с подходящими labels, TLS Secret в namespace workload ingress gateway и DNS, указывающий на ingress.
- Если gateway выбирает workload из другого namespace, подтвердите поведение настройки `PILOT_SCOPE_GATEWAY_TO_NAMESPACE`. При namespace-scoped Gateway разместите ресурс в namespace ingress и пересмотрите ссылки и ограничения hosts по правилам вашей платформы.
- Перед включением STRICT настройте инъекцию managed sidecar или согласованную конфигурацию mesh. Этот пример рассчитан на sidecar ingress и sidecar у сервиса. Запуск probes проверьте с фактической настройкой Istio.
- `oidc.example.yaml` показывает опциональную JWT-проверку у sidecar сервиса для существующего Keycloak. Замените issuer, URI ключей и audience и настройте trust chain. Сервис Compose показывает отдельно доступность OIDC discovery. Реализация входа, exchange кода и выпуск audience находятся на стороне вашей интеграции Keycloak и приложения.

[Istio security](https://istio.io/latest/docs/concepts/security/) · [Gateway API](https://istio.io/latest/docs/reference/config/networking/gateway/)
