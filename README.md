# Azure ML/Data Platform PoC

This Proof of Concept (PoC) demonstrates setting up a basic scalable Machine Learning and Data platform on Azure.  It showcases:

*   **Infrastructure as Code (IaC):** Terraform is used to provision the necessary Azure resources.
*   **Containerization:** Using Docker and Kubernetes (AKS) for deployment and scaling of ML models and data processing pipelines.
*   **Continuous Integration/Continuous Deployment (CI/CD):**  Simulated Azure DevOps pipelines are integrated to automate build, test, and deployment processes (actual Azure DevOps yaml file is NOT included, but structure is implied).
*   **MLOps Principles :** Initial steps towards automating ML model deployment, monitoring, and retraining.
*   **Testing:** Pytest framework use to validate the application logic.

**Requirements**
1.  Azure Account
2.  Terraform installed and configured.
3.  Python 3.8 or higher
4.  pip installed to manage Python packages.

**File Structure:**

```
├── README.md
├── Makefile              # Contains commands for testing and deployment
├── terraform/           # Infrastructure as Code using Terraform
│   └── main.tf          # Terraform configuration for Azure resources
├── src/
│   └── main.py          # Python script containing core logic with AWS mocks
└── tests/
    └── test_main.py      # Pytest tests for main.py
```

**Usage:**

1.  **Terraform:** Initialize and apply the Terraform configuration:
    ```bash
    cd terraform
    terraform init
    terraform apply -auto-approve
    ```
2.  **Run Tests:** Execute pytest using the Makefile:
    ```bash
    make test
    ```
3.  **Deploy (Simulation):** The src/main.py and deployment process are mocked. For a real deployment, the actual deployment process to AKS would be implemented in CI/CD pipeline which can be triggered through git webhook or Azure CLI.

**Notes:**

*   This is a simplified PoC to demonstrate core concepts.
*   For a production environment, security, monitoring, logging, and more robust error handling are crucial.
*   Azure DevOps pipelines would need to be configured separately using suitable YAML files.