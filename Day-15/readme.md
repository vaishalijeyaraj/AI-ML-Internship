# Day 15 – Introduction to Large Language Models (LLMs)

## Hugging Face Model Comparison

### Objective
Explore and compare pretrained Hugging Face models for sentiment analysis, text summarization, and text generation to understand their capabilities, differences, and limitations.

### Experiments

- **Sentiment Analysis:** Compared CardiffNLP Twitter RoBERTa, Finance DistilRoBERTa, and FinBERT on 10 financial headlines.
- **Text Summarization:** Compared BART-large-CNN and DistilBART on two business news articles, checking summary quality, fact retention, and execution time.
- **Text Generation:** Tested GPT-2 using three prompts and three temperature settings to observe how generation changes.

### Key Learnings

- Models trained for specific tasks perform differently depending on the input.
- Finance-trained models do not always correctly handle neutral statements, negation, or sarcasm.
- Summarization models can omit important facts, especially numbers and details.
- GPT-2 generates text continuations but may not reliably follow instructions or produce factual content.
- Model confidence does not guarantee correctness.
- Model selection should depend on task requirements, accuracy, speed, and limitations—not popularity alone.

### Tools & Libraries
- Python
- Hugging Face Transformers
- Hugging Face Model Hub
- PyTorch
- Pandas

### Conclusion
This project demonstrates how different LLM-related models behave across practical NLP tasks and highlights the importance of evaluating model outputs instead of relying only on model popularity or confidence.
