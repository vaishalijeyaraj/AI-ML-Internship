# Day 13 - NLP Fundamentals

## Objective
Learn the basics of Natural Language Processing and apply simple text preprocessing and TF-IDF vectorization to a small text dataset.

## Dataset
SMS Spam Collection (Kaggle / UCI), 5,572 messages labeled `spam` or `ham`.
After removing 403 duplicates, 5,169 messages remained. A stratified sample of 500 messages (437 ham, 63 spam) was used.

Source: Almeida, Gómez Hidalgo, Yamakami (2011). Download `spam.csv` from Kaggle (uciml/sms-spam-collection-dataset).

## Workflow
1. Load the data, keep the `label` and `text` columns, remove duplicates
2. Take a stratified sample of 500 messages
3. Lowercasing
4. Keep letters only (removes digits, punctuation and damaged characters)
5. Tokenization (NLTK `word_tokenize`)
6. Stopword removal (NLTK list plus a small custom list for texting slang)
7. TF-IDF vectorization (top 50 words, scikit-learn `TfidfVectorizer`)
8. Compare the top TF-IDF words for spam and ham

## Results
- Average message length dropped from 15.3 to 8.1 words after preprocessing.
- 1 message became empty after cleaning and was removed (499 messages kept).
- TF-IDF matrix: 499 messages x 50 words.
- Top spam words: call, free, stop, prize, txt, reply.
- Top ham words: ok, like, go, got, time, get.

## Files
- `day13_nlp_preprocessing_tfidf.ipynb` - NLP practice notebook
- `tfidf_output.csv` - TF-IDF output

## Libraries
pandas, numpy, matplotlib, nltk, scikit-learn

## Limitations
- Only the top 50 words are kept, so a few messages have no scored words.
- Numbers (such as phone numbers) were removed, although they can signal spam.
- Some texting slang is still in the vocabulary.