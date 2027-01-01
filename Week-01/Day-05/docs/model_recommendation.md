# Model Recommendation – Two-Model Comparison

## 1. Business and Problem

**Business Type:** AI Automation for Small Businesses

**Business Problem:** Small businesses still handle customer inquiries and responses, appointments and bookings, inventory, marketing, follow-ups, payments, and invoices manually. These activities consume a lot of time and can cause delays. AI automation can help automate many of these processes and execute tasks faster and more efficiently.

**Questions Tested:**

- AI marketing and content creation
- Inventory and stock management
- Appointment management
- Customer buying behaviour
- Invoice and payment processing

## 2. Model Recommendation

**Chosen Model:** Qwen3.5-4B

**Total Score:** 31/40

**Language Performance:**

- English: 1.75/2
- Roman Urdu: 1.67/2
- Urdu: 1.17/2

**Speed:** Average answer time is 16.67 seconds.

**GPU Memory:** Peak GPU memory usage is 12.71 GB.

**Reason:** I chose Qwen3.5-4B because its overall average score is slightly higher than that of Qwen3.5-2B. Considering the business of AI automation for small businesses, answer quality is important. The Qwen3.5-4B model also performed better in the language comparison, particularly in English and Roman Urdu.

## 3. Five Model Failures

### Failure 1

- **Model:** Qwen3.5-2B
- **Question:** How can AI help businesses create marketing content?
- **Wrong Answer:** The AI explained that it can generate headlines and create content, but it did not explain how businesses could reach their target audience or attract customers.
- **Cause:** The model did not provide enough practical examples or explain how businesses could reach their intended audience.
- **Possible Harm to the Business:** This could harm a business because its marketing content might be good, but it may not reach the right audience.

### Failure 2

- **Model:** Qwen3.5-2B
- **Question:** How can AI automation help businesses manage appointments?
- **Wrong Answer:** The model discussed using historical data to determine suitable appointment times, but it did not consider what happens when a customer is booking for the first time.
- **Cause:** The model focused directly on historical data instead of considering whether the customer was new or returning and which appointment method the customer preferred.
- **Possible Harm to the Business:** This could result in losing customers if the business schedules appointments at unsuitable times or through an inconvenient method.

### Failure 3

- **Model:** Qwen3.5-2B
- **Question:** How can small businesses use AI to process invoices and payments?
- **Wrong Answer:** The model discussed cash inflows and invoice processing, but it did not explain how to secure the system against potential exploitation.
- **Cause:** The model focused mainly on payment processing and did not adequately address security concerns.
- **Possible Harm to the Business:** This could cause significant financial losses if payment or invoice systems were compromised.

### Failure 4

- **Model:** Qwen3.5-2B
- **Question:** How can businesses protect customer information when using AI tools?
- **Wrong Answer:** The model discussed implementing security layers and minimising data usage, but it did not clearly explain that businesses should only collect the information they actually need.
- **Cause:** The model discussed defining how data would be used but did not sufficiently address the importance of collecting only necessary customer information.
- **Possible Harm to the Business:** This could put customer privacy at risk and increase the possibility of personal and private information being leaked.

### Failure 5

- **Model:** Qwen3.5-4B
- **Question:** What are the risks of using AI automation in a small business?
- **Wrong Answer:** The model provided an incomplete answer. It mentioned data breaches and privacy concerns but did not cover other risks, such as incorrect AI outputs, system failures, and a lack of human oversight.
- **Cause:** The model may have focused too heavily on data security and privacy instead of covering the different categories of risks associated with AI automation.
- **Possible Harm to the Business:** A small business might underestimate the risks of AI automation and implement systems without proper testing, monitoring, or human supervision. This could lead to incorrect customer information, poor business decisions, financial losses, customer dissatisfaction, and damage to the business's reputation.

## 4. Weakness of the Chosen Model

One major weakness of the chosen model, Qwen3.5-4B, is that it still produces incomplete and generic answers in some situations. However, Qwen3.5-2B received lower scores in overall quality and in the English and Roman Urdu categories. It sometimes provided incomplete or generic answers and misunderstood certain English and Roman Urdu questions. This is why its average performance was lower than that of Qwen3.5-4B.

## 5. What I Would Test Next

I would test the models further using more English and Roman Urdu questions to evaluate their understanding of these languages. I would also experiment with increasing the maximum token limit to see whether generating longer answers helps the models provide more complete and detailed responses.
