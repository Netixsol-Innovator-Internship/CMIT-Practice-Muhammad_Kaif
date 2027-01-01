# Presentation

## Business Problem and Solution

**Problem:** Small business manually manage customer inquiries, appointments, inventory, marketing, payments and follow ups. This takes time and can cause delays as well as mistakes.

**Solution:** AI Automation handles repetitive tasks, respond to customers, manage bookings, support inventory tracking and assist with follow ups. This can save time and improve business efficiency.

## Model Comparison

| Metric                        | Qwen3.5-2B | Qwen3.5-4B |
| ----------------------------- | ---------: | ---------: |
| Total Score (/40)             |         26 |         31 |
| English Average (/2)          |       1.38 |       1.75 |
| Roman Urdu Average (/2)       |       1.33 |       1.67 |
| Urdu Average (/2)             |       1.17 |       1.17 |
| Average Answer Time (seconds) |      12.58 |      16.67 |
| Tokens Per Second             |      15.89 |      12.00 |
| Peak GPU Memory (GB)          |       4.25 |      12.71 |

## Two Model Failures

**Failure 1:** Marketing Content

- **Model:** Qwen3.5 2B
- **Question:** How can AI help businesses create marketing content?
- **Problem:** The answer mentioned headlines and content creation but did not explain how to reach the target audience
- **Impact:** The business might create content without efficiently attraction customers

**Failure 2:** Appointments

- **Model:** Qwen3.5 2B
- **Problem:** The answer relied on historical customer data without properly considering first time customers
- **Impact:** New customers might receive unstable appointment suggestions

## Good and Bad Answer

- **Good Answer:** AI can revolutionize how small businesses manage inventory by shifting them from reactive, manual tracking systems to proactive, data-driven operations. While large enterprises often have dedicated teams for supply chain management, AI tools can provide small businesses with accessible, cost-effective solutions that automate complex calculations and predict future trends.

Here are the key ways AI helps small businesses manage inventory:

### 1. Accurate Demand Forecasting

One of the biggest challenges for small businesses is predicting how much stock they will need. AI analyzes historical sales data, current trends, seasonality, and even external factors (like weather or local events) to predict future demand with remarkable accuracy.
**Benefit:** Businesses can order the right amount of stock, avoiding both **stockouts** (losing sales) and **overstocking** (tying up capital)

- **Bad Answer:** Businesses can protect customer information when using AI tools by implementing a multi-layered strategy that combines technical safeguards, strict governance, and cultural awareness. Here are the key steps to take:

### 1. **Conduct a Data Privacy Impact Assessment (DPIA)**

Before deploying any AI system, evaluate how it handles personal data. Identify what data is collected, how it's processed, where it's stored, and who has access. This helps determine if the AI use case is lawful under regulations like **GDPR** or **CCPA**.

### 2. **Minimize Data Collection**

Only collect data that is strictly necessary for the AI's purpose. Avoid over-collection, which increases risk and regulatory exposure. Store data in the smallest secure format possible.

## Answering 3 Questions

- **Qs-1:** Why did you choose Qwen3.5 4B instead of Qwen3.5 2B?
- **Answer:** I choose Qwen3.5 4B because it achieved a higher overall quality score and performed better in English and Roman Urdu. Although it requires more GPU memory and takes longer to generate answers, I preferred better answer quality for business automation tasks

- **Qs-2:** What is the biggest risk of using AI Automation in a mall business?
- **Answer:** One major risk is that AI can provide incorrect or misleading information. If a business uses those answers without human checking, it can create customer dissatisfaction, financial loss and damage to it's reputation

- **Qs-3:** If Qwen3.5 4B uses more GPU memory, why might a business still choose?
- **Answer:** A business might choose Qwen3.5 4B because better answer can be more important than low memory usage. If the model provides more accurate and useful responses, the additional computing cost may be worthwhile
