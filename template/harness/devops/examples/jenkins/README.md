# Jenkins

Создайте Pipeline from SCM с корневым `Jenkinsfile`. Требуются Declarative Pipeline, Pipeline: SCM Step, Timestamper и агент `devops-isolated` с Git, Make, Python, Docker/Compose, kubectl, Helm, Ansible, Terraform, OpenSpec и установленным локальным OpenSpec и доступом к подписанному provider Terraform или подготовленному зеркалу. Команды и отчёт приведены в README.

Для PR используйте одноразовые агенты без production credentials, выделенный Docker Engine и изолированный network egress. Jenkinsfile из SCM выполняет код ветки. Защитите правила сборки и сделайте так, чтобы автор PR не мог получить привилегированный worker через изменение label. Docker socket даёт значительные права на хост.

Pipeline сохраняет ID локального образа и Git revision. Registry digest для promotion получают после публикации в защищённом процессе. Защищённый процесс сверяет fingerprint с просмотренными результатами и использует отдельный deploy identity. CI-шаблон выполняет build и smoke. Принятие заявки на деплой описано в `harness/policies/DEPLOY_RU.md`.
