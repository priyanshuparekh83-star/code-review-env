# Use lightweight Python 3.10 base image
FROM python:3.10-slim

# Set working directory inside the container
WORKDIR /app

# Upgrade pip and install dependencies efficiently
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy all project files into the container
COPY . .

# Expose FastAPI environment execution port
EXPOSE 7860

# Run the OpenEnv server precisely matching the openenv.yaml definitions
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "7860"]
