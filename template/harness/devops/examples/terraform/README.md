# Terraform

Корни в `environments/dev`, `environments/stage` и `environments/prod` обслуживают независимые Kubernetes namespaces. Каждый корень требует явно задать `kubeconfig_path` и `kube_context` для связанного с ним кластера. Модуль не управляет Deployment и Helm-релизом.

Запустите в каждом корне `terraform init -backend=false -input=false -lockfile=readonly` и `terraform validate`. Первая команда загружает provider при пустом кэше. Проверки обходятся без kubeconfig. Перед планом для общей среды настройте независимый защищённый backend для каждого корня со шифрованием, блокировкой состояния и контролем доступа. Храните plan и state в закрытом хранилище. Сохранённый plan может содержать секреты.

Для согласованного удалённого плана проверьте backend, identity, kube-context и namespace. Потребуются доступ на чтение к backend и Kubernetes API. План запускают отдельно от локальных проверок. Удаление namespace может удалить все объекты приложения. `prevent_destroy` действует, пока объявление ресурса с lifecycle остаётся в конфигурации.

[Provider hashicorp/kubernetes](https://registry.terraform.io/providers/hashicorp/kubernetes/latest/docs)
