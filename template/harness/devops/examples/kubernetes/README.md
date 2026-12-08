# Kubernetes

`base/workload.yaml` содержит Deployment, Service и ConfigMap из Helm dev. `stage-example/workload.yaml` добавляет ресурсы Istio из stage values с демонстрационным digest. Генерируйте новый stage render с утверждённым digest по README.

Для одной среды выберите raw manifests или Helm. Имя namespace подготавливает оператор или модуль Terraform. Для локального кластера образ `devops-demo:local` должен быть доступен его узлам. В stage/prod укажите свой registry и настройте отдельную identity для pull.

```bash
kubectl kustomize kubernetes/base
helm template devops-demo helm/devops-demo -n demo-dev -f helm/devops-demo/values-dev.yaml
```

Обе команды работают с файлами проекта. Для server-side проверки понадобятся согласованный kube-context, namespace и RBAC.
