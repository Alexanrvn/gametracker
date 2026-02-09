FROM python:3.11-slim

# Installation des outils système nécessaires
RUN apt-get update && apt-get install -y \
    bash \
    default-mysql-client \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copie et installation des dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du reste du projet
COPY . .

# Donne les droits d'exécution aux scripts
RUN chmod +x scripts/*.sh || true

CMD ["bash"]
