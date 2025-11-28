# 📘 Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation (RAG) is an AI technique that enhances a Large Language Model (LLM) by combining it with external knowledge sources. Instead of relying only on what the model learned during training, RAG retrieves relevant information at runtime and uses it to generate more accurate, current, and context-specific responses.


## 📑 Table of Contents
- [What is RAG?](#🚀-what-is-rag)
- [How RAG Works](#🔧-how-rag-works)
  - [1. Retrieval Phase](#1-retrieval-phase)
  - [2. Augmentation Phase](#2-augmentation-phase)
  - [3. Generation Phase](#3-generation-phase)


<br/>

## 🚀 What is RAG?

RAG allows an LLM to look up information from an external knowledge base—such as documents, databases, or APIs—and use that data to generate better responses. This makes AI systems:

- more accurate
- more reliable
- capable of using up-to-date information
- adaptable to private or domain-specific data
<br/>

## 🔧 How RAG Works

RAG follows a simple three-step pipeline:

### 1. Retrieval Phase

When a user asks a question, the system searches an external knowledge base (PDFs, vector stores, databases, etc.) to find relevant documents.
<br/>

### 2. Augmentation Phase

The retrieved text is combined with the user’s original query.
This creates an augmented prompt that contains context + question.
<br/>

### 3. Generation Phase

The LLM receives the augmented prompt and generates a grounded, accurate response using both the retrieved context and its own internal knowledge.