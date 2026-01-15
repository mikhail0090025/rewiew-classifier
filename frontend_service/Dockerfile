FROM python:3.11-bullseye

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
git curl wget libgomp1 libstdc++6 \
&& rm -rf /var/lib/apt/lists/*

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]