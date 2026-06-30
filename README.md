#  Multimodal Mental Healthcare Chatbot

An AI-powered Mental Healthcare Chatbot built using **FLAN-T5-Base** to generate empathetic and context-aware responses. The project focuses on providing conversational mental health support through Natural Language Processing (NLP) and is designed for future expansion into a multimodal AI assistant supporting text, images, voice, and video.

---

##  Features

*  Fine-tuned **FLAN-T5-Base** model
*  Context-aware mental health conversations
*  Cleaned and preprocessed custom dataset
*  End-to-end NLP training pipeline
*  Model saved using Hugging Face (`model.safetensors`)
*  Ready for deployment with Streamlit or FastAPI
*  Designed for future multimodal support

---

##  Tech Stack

* Python
* PyTorch
* Hugging Face Transformers
* FLAN-T5-Base
* Pandas
* NumPy
* Scikit-learn
* SentencePiece

---

##  Project Structure

```text
Mental-Healthcare-Chatbot/
│
├── dataset/
│   └── mental_health_chatbot_dataset.csv
│
├── mental_health_model/
│   ├── config.json
│   ├── generation_config.json
│   ├── model.safetensors
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   ├── special_tokens_map.json
│   └── spiece.model
│
├── train.py
├── inference.py
├── requirements.txt
├── README.md
└── app.py
```

---

##  Dataset

The dataset was prepared by:

* Removing missing values
* Removing duplicate records
* Removing empty inputs and outputs
* Standardizing the dataset into **input-output** pairs
* Preparing the data for transformer fine-tuning

Final dataset contains over **11,000** cleaned conversational examples.

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/your-username/mental-healthcare-chatbot.git
cd mental-healthcare-chatbot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

##  Training

Run:

```bash
python train.py
```

The trained model will be saved in:

```text
mental_health_model/
```

---

##  Inference

```python
from transformers import T5Tokenizer, T5ForConditionalGeneration

tokenizer = T5Tokenizer.from_pretrained("./mental_health_model")
model = T5ForConditionalGeneration.from_pretrained("./mental_health_model")

text = "I feel lonely and hopeless."

inputs = tokenizer(text, return_tensors="pt", truncation=True)

outputs = model.generate(**inputs, max_length=100)

print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

---

##  Future Enhancements

*  Image understanding using Qwen2.5-VL
*  Voice support using Whisper
*  Video understanding using LLaVA-OneVision
*  Conversation memory
*  Retrieval-Augmented Generation (RAG)
*  Streamlit/FastAPI web application
*  Enhanced safety and crisis-response mechanisms

---

##  Model

* Base Model: **google/flan-t5-base**
* Framework: Hugging Face Transformers
* Task: Mental Health Response Generation

---

##  Disclaimer

This project is intended for **educational and research purposes only**. It is **not a replacement for professional mental health care**. Users experiencing severe emotional distress or a mental health crisis should seek support from qualified mental health professionals or local emergency services.

---

##  Author

datchana moorthi B

AI & Machine Learning Enthusiast

Final Year Project | Multimodal Mental Healthcare Chatbot
