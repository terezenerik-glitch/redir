# Usa un'immagine base di Python super leggera
FROM python:3.9-alpine

# Imposta la cartella di lavoro nel container
WORKDIR /app

# Copia i requisiti e installali
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia il codice dell'app
COPY app.py .

# Esponi la porta 8080 (usata da BunnyCDN di default)
EXPOSE 8080

# Avvia l'applicazione Flask
CMD ["python", "app.py"]