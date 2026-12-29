# Agentic AI and Gen AI

Course notes and practice material, starting with Python fundamentals. Every notebook opens directly in Google Colab, so you need no setup: click a badge, then **File → Save a copy in Drive** to run and edit your own copy.

## Python Basics: Lectures 1-4

Introduction to Python, variables, data types, `input()` and typecasting, and operators.

| Notebook | What's inside | Open |
|---|---|---|
| [Lecture_01-04_Python_Basics.ipynb](Lecture_01-04_Python_Basics.ipynb) | Lecture notes: `print`, data types and `type()`, variables and naming rules, `input()` and typecasting, arithmetic / exponent / floor division / modulus / comparison / assignment operators | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Lecture_01-04_Python_Basics.ipynb) |
| [Lecture_01-04_Practice_Questions.ipynb](Lecture_01-04_Practice_Questions.ipynb) | 50 questions: 40 MCQs and 10 coding problems, with the answer key and solutions at the end | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Lecture_01-04_Practice_Questions.ipynb) |

**Concept notes (PDF):** [Lecture_01-04_Concept_Notes.pdf](Lecture_01-04_Concept_Notes.pdf) is a 10-page summary of every concept covered in Lectures 1-4, with examples, common mistakes and a one-page revision sheet.

## Python Basics: Lectures 5-8

Logical operators, conditional statements (`if` / `elif` / `else`), `while` loops, `print()` with `end` and `sep`, `for` loops with `range()`, and functions.

| Notebook | What's inside | Open |
|---|---|---|
| [Lecture_05-08_Conditions_Loops_Functions.ipynb](Lecture_05-08_Conditions_Loops_Functions.ipynb) | Lecture notes: `and` / `or` / `not`, `if` / `else` / `elif`, `while` loops, `for` loops and `range()`, defining functions, parameters, `print` vs `return`, default values | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Lecture_05-08_Conditions_Loops_Functions.ipynb) |
| [Lecture_05-08_Practice_Questions.ipynb](Lecture_05-08_Practice_Questions.ipynb) | 50 questions: 40 MCQs and 10 coding problems, with the answer key and solutions at the end | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Lecture_05-08_Practice_Questions.ipynb) |

**Concept notes (PDF):** [Lecture_05-08_Concept_Notes.pdf](Lecture_05-08_Concept_Notes.pdf) is a 12-page summary of Lectures 5-8, with examples, common mistakes and a revision sheet.

## Data Structures and NumPy

Lists, tuples, sets and dictionaries, followed by an introduction to NumPy arrays.

| Notebook | What's inside | Open |
|---|---|---|
| [Data_Structures_and_NumPy_Notes.ipynb](Data_Structures_and_NumPy_Notes.ipynb) | Lecture notes: list indexing, methods, looping and slicing, 2-D lists, tuples and unpacking, sets, dictionaries, and NumPy basics (`np.array`, element-wise maths, speed vs lists, `arange`, `linspace`, `shape`, `ndim`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Data_Structures_and_NumPy_Notes.ipynb) |
| [Data_Structures_and_NumPy_Practice_Questions.ipynb](Data_Structures_and_NumPy_Practice_Questions.ipynb) | 50 questions: 40 MCQs and 10 coding problems, with the answer key and solutions at the end | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Data_Structures_and_NumPy_Practice_Questions.ipynb) |

**Concept notes (PDF):** [Data_Structures_and_NumPy_Concept_Notes.pdf](Data_Structures_and_NumPy_Concept_Notes.pdf) is a 14-page summary with examples, common mistakes, a comparison of the four data structures and a revision sheet.

## Generative AI, Part 1: Foundations of Generative AI

From AI to Agentic AI, how a large language model works, the model landscape, and setting up your workbench with OpenAI and Gemini API keys.

| Notebook | What's inside | Open |
|---|---|---|
| [Part_1_Foundations_of_GenAI_Notes.ipynb](Part_1_Foundations_of_GenAI_Notes.ipynb) | Notes: the AI family tree, discriminative vs generative models, the generation loop, tokens (with `tiktoken`), embeddings and cosine similarity, attention, training stages, context window, temperature, hallucination, open vs closed and reasoning models, the GenAI stack, getting and paying for OpenAI and Gemini API keys, Colab Secrets, your first call to each provider, the Python patterns used with LLMs, and use cases (including the case studies requested by this batch) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_1_Foundations_of_GenAI_Notes.ipynb) |
| [Part_1_Practice_Questions.ipynb](Part_1_Practice_Questions.ipynb) | 50 questions: 40 MCQs and 10 coding problems (no API key needed), with the answer key and solutions at the end | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_1_Practice_Questions.ipynb) |

**Concept notes (PDF):** [Part_1_Concept_Notes.pdf](Part_1_Concept_Notes.pdf) is a 10-page summary with examples, key-and-billing steps for both providers, use cases, interview questions and a revision sheet.

**Before Part 2:** create your OpenAI and Gemini API keys (Section 4 of the notes) and add them to Colab Secrets as `OPENAI_API_KEY` and `GEMINI_API_KEY`.

## Generative AI, Part 2: Talking to LLMs through APIs

Every example runs on **both OpenAI and Gemini**. Add `OPENAI_API_KEY` and `GEMINI_API_KEY` to Colab Secrets (key icon, Notebook access on) before running. The running example is IT operations: incident tickets, alerts and logs.

| Notebook | What's inside | Open |
|---|---|---|
| [Part_2_01_First_API_Calls_OpenAI_and_Gemini.ipynb](Part_2_01_First_API_Calls_OpenAI_and_Gemini.ipynb) | Your first calls to OpenAI and Gemini side by side: the response object (text, finish reason, tokens), system / user / assistant roles, why the API has no memory and how to add it, streaming | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_01_First_API_Calls_OpenAI_and_Gemini.ipynb) |
| [Part_2_02_Settings_Temperature_Tokens_Thinking.ipynb](Part_2_02_Settings_Temperature_Tokens_Thinking.ipynb) | The settings: temperature, top_p, max output tokens and the finish reason, stop sequences, several answers at once, seed, and thinking (reasoning effort / thinking level) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_02_Settings_Temperature_Tokens_Thinking.ipynb) |
| [Part_2_03_Structured_Output_Incident_Triage.ipynb](Part_2_03_Structured_Output_Incident_Triage.ipynb) | Structured output on 20 IT incident tickets: ask vs JSON mode vs JSON Schema, validation and fallbacks, accuracy against correct labels, and automatic assignment to on-shift engineers | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_03_Structured_Output_Incident_Triage.ipynb) |
| [Part_2_04_Tokens_Cost_Limits_Errors.ipynb](Part_2_04_Tokens_Cost_Limits_Errors.ipynb) | Counting tokens, the cost formula and monthly estimates, why chat costs grow, API errors, retries with exponential backoff, and a usage and cost tracker | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_04_Tokens_Cost_Limits_Errors.ipynb) |
| [Part_2_05_Mini_Project_Incident_Log_Analyst.ipynb](Part_2_05_Mini_Project_Incident_Log_Analyst.ipynb) | Mini-project: an incident log analyst that answers only from the evidence, a guardrail test, a prompt-injection check, an investigation checklist and a structured root-cause report with a cost table | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_05_Mini_Project_Incident_Log_Analyst.ipynb) |
| [Part_2_06_Conversational_Travel_Bot.ipynb](Part_2_06_Conversational_Travel_Bot.ipynb) | The travel guide chatbot built in class: system and user prompts, the same request on OpenAI and Gemini, conversation memory with a messages list, and a live chat loop | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_06_Conversational_Travel_Bot.ipynb) |
| [Part_2_Practice_Questions.ipynb](Part_2_Practice_Questions.ipynb) | 50 questions: 40 MCQs and 10 coding problems (Q48-Q50 need your API keys), with the answer key and solutions at the end | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_2_Practice_Questions.ipynb) |

**Concept notes (PDF):** [Part_2_Concept_Notes.pdf](Part_2_Concept_Notes.pdf) is a 10-page summary of Part 2 with code for both providers, an errors table, interview questions and a revision sheet.

## Generative AI, Part 3: Conversational Bots, Image, Voice and Reasoning Models

The bots come from the case studies suggested by the batch. Add `OPENAI_API_KEY` and `GEMINI_API_KEY` to Colab Secrets before running. The live chat cells wait for your message: type `exit` to stop them. Companies and data are fictional.

| Notebook | What's inside | Open |
|---|---|---|
| [Part_3_01_Conversational_Bots.ipynb](Part_3_01_Conversational_Bots.ipynb) | How a chatbot remembers, a recipe for system prompts, and three bots: apartment booking (the model talks, Python books), IT incident helpdesk with a ticket summary, and a student tutor that adapts to feedback. Full, window and summary memory, the same bot on Gemini, and a build-your-own-bot exercise | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_3_01_Conversational_Bots.ipynb) |
| [Part_3_02_Image_Voice_Reasoning.ipynb](Part_3_02_Image_Voice_Reasoning.ipynb) | Reading a chart image, generating an image, text to speech in English and Hindi, speech to text, a voice helpdesk bot, and reasoning models: thinking tokens, effort levels and when thinking is worth the cost | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_3_02_Image_Voice_Reasoning.ipynb) |
| [Part_3_03_RAG_Chatbot.ipynb](Part_3_03_RAG_Chatbot.ipynb) | A chatbot that explains the modules of an application from its documents: ChromaDB search, rewriting follow-up questions, chat history and a retrieval test (OpenAI key only) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Part_3_03_RAG_Chatbot.ipynb) |

## Project: Machine Learning + RAG

A beginner-friendly project that joins a machine learning model with a simple RAG pipeline. It needs only an `OPENAI_API_KEY` in Colab Secrets and uses low-cost models (`gpt-6-luna` and `text-embedding-3-small`). The ticket data and documents are fictional and created inside the notebook.

| Notebook | What's inside | Open |
|---|---|---|
| [Project_ML_and_RAG_Smart_IT_Support_Assistant.ipynb](Project_ML_and_RAG_Smart_IT_Support_Assistant.ipynb) | Smart IT support assistant in 17 steps: a logistic regression model predicts whether a ticket will miss its SLA, RAG (load, chunk, embed, store in ChromaDB, retrieve, generate) finds the fix in the support documents, and the language model writes the action plan. The system prompt and the user prompt are built and printed step by step. Includes a retrieval test, a cost estimate, practice tasks and interview questions | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgenticAI-GenAI-Course/Agentic-AI-and-Gen-AI/blob/main/Project_ML_and_RAG_Smart_IT_Support_Assistant.ipynb) |

**Deploy it as an app:** the [streamlit_app](streamlit_app) folder has the same project split into one file per step, plus a [guide](streamlit_app/README.md) to run it on your laptop and deploy it on Streamlit Community Cloud.

## Career: sample resume

A one-page sample resume for a **Generative AI Engineer**, showing how to present the skills and projects from this course: [PDF](career/Sample_Resume_GenAI_Engineer.pdf) · [editable Word template](career/Sample_Resume_GenAI_Engineer.docx) · [how to adapt it](career/README.md). The candidate and all details in the sample are fictional.

More lectures will be added as the course goes on.
