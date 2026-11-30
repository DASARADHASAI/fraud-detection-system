
---
## 📚 Viva‑style Questions (Conceptual & Theory)

**1. What is supervised learning?**
- A machine‑learning paradigm where the model is trained on a labeled dataset: each training example includes an input **and** the correct output (label). The algorithm learns a mapping from inputs to outputs and can later predict labels for new, unseen inputs.

**2. How does supervised learning differ from unsupervised learning?**
- Supervised learning uses labeled data to learn a direct prediction function. Unsupervised learning works with unlabeled data, aiming to discover hidden structure (e.g., clustering, dimensionality reduction) without explicit target values.

**3. What are common evaluation metrics for a binary fraud‑detection model?**
- **Accuracy** (overall correct predictions), **Precision** (true positives / predicted positives), **Recall / Sensitivity** (true positives / actual positives), **F1‑score** (harmonic mean of precision & recall), **ROC‑AUC** (area under the receiver‑operating‑characteristic curve), and **Confusion matrix**.

**4. Why might you prefer Recall over Precision in fraud detection?**
- Missing a fraudulent transaction (false negative) can be far more costly than flagging a legitimate one (false positive). High recall ensures most fraud cases are caught, even if it produces more false alerts.

**5. What is a decision tree and how can it be used for fraud detection?**
- A tree‑structured model that splits the data on feature thresholds, creating leaf nodes with class predictions. It is interpretable, fast at inference, and can capture non‑linear relationships, making it suitable for rule‑based fraud scoring.

**6. Explain the role of feature engineering in a fraud‑detection pipeline.**
- Transform raw transaction data into informative variables (e.g., transaction amount relative to account balance, time since last transaction, device fingerprint). Good features improve model performance and help the model capture fraud patterns.

**7. What is FastAPI and why might you choose it over Spring Boot for an API service?**
- FastAPI is a modern, high‑performance Python web framework built on Starlette and Pydantic. It provides automatic OpenAPI documentation, async support, and type‑checked request validation. You might choose it when you want rapid development, Python‑centric ML integration, or a lighter footprint than the JVM‑based Spring Boot.

**8. In the current project, which framework is used for the REST API and why?**
- The project uses **Spring Boot** (Java) because the existing fraud‑detection engine, ledger, and services are written in Java, leveraging Spring’s dependency injection, robust tooling, and easy integration with JPA/Hibernate for the database.

**9. What is an OTP (One‑Time Password) and how is it used in the demo?**
- An OTP is a short‑lived code sent to a user to verify identity. In the demo, the API may return an `otp` object when a transaction is deemed risky; the client must confirm the OTP (simulated via a `confirmed` flag) before the payment is finalized.

**10. What is the purpose of the `explanation` field in the API response?**
- It provides a human‑readable rationale for the model’s decision, enabling transparency and aiding investigators who need to understand why a transaction was approved or denied.

**11. How does the system ensure data consistency between the ledger and incoming transactions?**
- The controller calls `applyLedgerBalances()` which overwrites the balances supplied by the client with the authoritative balances from the `LedgerService`. This prevents attackers from forging balance information.

**12. What is a microservice architecture and does this project follow that pattern?**
- A design approach where the application is split into small, independently deployable services communicating over APIs. This project contains separate services (a Java Spring Boot fraud engine and a Python ML service) that communicate via HTTP, illustrating a lightweight microservice style.

**13. Describe the typical lifecycle of a payment request in this system.**
1. Client sends `POST /api/transactions` with basic transaction data.
2. Backend validates input, pulls real balances from the ledger.
3. `RoutingService` runs the ML model and rule engine to produce a `RoutingOutcome`.
4. If the outcome is `APPROVE`, the ledger records the payment; otherwise, an OTP may be generated.
5. API returns a response containing decision, fraud score, explanation, and optional OTP.
6. If OTP is required, the client calls `POST /api/transactions/{id}/otp` with the confirmation result.
7. Final decision is persisted and reflected on the dashboard.

**14. What are the advantages of storing model files under `ml-service/models/`?**
- Decouples model artifacts from code, making it easy to swap or update models without recompiling the Java service. It also allows version control of model binaries.

**15. How would you scale this system for high transaction volume?**
- Deploy the API behind a load balancer, run multiple instances of the Spring Boot service, use a distributed message queue (e.g., Kafka) to buffer incoming transactions, shard the ledger database, and optionally serve the ML model via a dedicated inference server (e.g., TensorFlow Serving) to handle parallel scoring.

---