# 🚀 n8n Gemini PDF OCR to Google Docs

An automated AI-powered OCR pipeline built with **n8n**, **Docker**, and **Google Gemini Vision API**.

This workflow converts scanned PDF pages into images, extracts Bengali/multilingual text using Gemini OCR, handles API rate-limit fallback, combines extracted content, and exports the final document automatically to Google Docs.

---

# ✨ Features

## 📄 PDF Processing
- Convert PDF pages into high-resolution PNG images
- Dockerized PDF processing environment
- Uses `pdf2image` + `poppler-utils`

## 🤖 AI OCR Extraction
- Gemini Vision powered OCR
- Supports Bengali and multilingual documents
- Extracts text from scanned images

## 🔄 Automation Workflow
- n8n webhook-based trigger
- Batch page processing
- Automatic text aggregation
- Google Docs export

## 🛡️ Reliability
- Handles Gemini API rate limits (`429`)
- Secondary API fallback route
- Persistent Docker volumes

---

# 🏗️ Architecture

             PDF Upload
                 |
                 ↓
          n8n Webhook
                 |
                 ↓
    PDF → PNG Conversion (Docker)
                 |
                 ↓
      page_01.png ... page_N.png
                 |
                 ↓
          Read Files Node
                 |
                 ↓
        Batch Processing Loop
                 |
                 ↓
        Gemini Vision OCR API
                 |
                 ↓
        Rate Limit Check (IF)
                 |
                 ↓
         Text Aggregation
                 |
                 ↓
         Google Docs Export


---

# ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation |
| Docker | Containerization |
| Python | PDF processing |
| Poppler | PDF rendering |
| Gemini Vision API | OCR extraction |
| Google Docs API | Document export |

---


---

# 🛠️ Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/n8n-gemini-ocr-to-gdocs.git

cd n8n-gemini-ocr-to-gdocs

2. Build PDF Converter Container

Create folders:

mkdir -p input output

Build Docker image:

docker build -t pdf-ocr .

3. Convert PDF Pages

Place your PDF:

input/book.pdf

Run

docker run --rm \
-v ./input:/input \
-v ./output:/output \
pdf-ocr \
python3 pdf_to_images.py /input/book.pdf /output

Output:



page_01.png
page_02.png
page_03.png
...


4. Start n8n Container

docker run -d \
--name n8n \
-p 5678:5678 \
-v ~/.n8n:/home/node/.n8n \
-v ./output:/home/node/.n8n-files/pages \
n8nio/n8n


Open

http://localhost:5678

5. Import n8n Workflow

Import:

workflow/n8n-workflow.json

Configure:

Gemini API Key
Google Docs OAuth
Webhook path
6. Trigger Workflow

Example:

curl -X POST \
"http://localhost:5678/webhook-test/upload-pdf" \
-F "pdf=@input/book.pdf"


🔄 n8n Workflow Nodes

Webhook

↓

Read Files from Disk

↓

Loop Over Items

↓

Extract Binary Data

↓

Gemini OCR Request

↓

IF Node
(429 fallback)

↓

Code Node
(Combine Text)

↓

Google Docs Create

↓

Google Docs Update


