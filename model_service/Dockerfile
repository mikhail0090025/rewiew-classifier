FROM python:3.11-bullseye

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
git curl wget libgomp1 libstdc++6 \
&& rm -rf /var/lib/apt/lists/*

# Numpy first
RUN pip install --no-cache-dir numpy==1.24.1

# torch + torchvision
RUN pip install --no-cache-dir \
torch==2.2.0+cpu \
torchvision==0.17.0+cpu \
-f https://download.pytorch.org/whl/torch_stable.html

# Other dependencies (without numpy)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download model
RUN mkdir -p /models

ENV TRANSFORMERS_CACHE=/models
ENV HF_HOME=/models

RUN python - <<EOF
from transformers import AlbertTokenizer, AlbertModel
AlbertTokenizer.from_pretrained("albert-base-v2")
AlbertModel.from_pretrained("albert-base-v2")
EOF

# Copy project
COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]