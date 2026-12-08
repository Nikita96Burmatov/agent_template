# GitLab CI example
Dedicated disposable shell runner tagged devops-isolated, with Docker/Compose, Python, Terraform, Helm, kubectl, Ansible and OpenSpec already installed. Restrict runner to trusted code; do not run untrusted merge requests with host Docker access. Use a separate isolated executor for untrusted code. Prepare locked providers and allow dependency/image downloads by policy. Pipeline validates and builds locally, never publishes or deploys. Jenkins and GitLab are alternative CI entrypoints. Image ID is not registry digest. CI Lint on the actual GitLab instance remains required.

Default workflow runs only protected branch/tag pipelines; enable MR validation only on separately isolated runners without host Docker access.
