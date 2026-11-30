# ServiceApp Documentation Agent

Automated API documentation agent for ServiceApp.

## What it does
- Reads C# controller source from the private `ServiceAppmobi/ServiceApp-Backend` repository.
- Extracts controller/action names, HTTP verb and route attributes, method signatures, XML summaries and parameters.
- Generates `docs/api-reference.md` and `docs/controller-inventory.json`.
- Runs weekly and on manual dispatch; commits generated documentation only when changed.

## Setup
1. In this repository, open **Settings → Secrets and variables → Actions → New repository secret**.
2. Add `SERVICEAPP_BACKEND_REPO_TOKEN`, a GitHub token with **Contents: Read** access to `ServiceAppmobi/ServiceApp-Backend`.
3. Run **Actions → ServiceApp API Documentation → Run workflow** to test.

The workflow will fail early with a clear error if the secret is missing. Generated docs are committed here, not to the backend.

## Run locally
```bash
python3 scripts/generate_api_docs.py --source /path/to/ServiceApp-Backend --output docs
python3 -m unittest discover -s tests -v
```

Static analysis does not prove that routes are active or outputs match runtime behavior. Review generated docs before publishing them.
