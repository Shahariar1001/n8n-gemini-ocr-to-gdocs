FROM python:3.12-slim

RUN apt-get update && \
    apt-get install -y poppler-utils && \
    pip install pdf2image pillow

WORKDIR /app

COPY scripts/pdf_to_images.py .

CMD ["python3"]
