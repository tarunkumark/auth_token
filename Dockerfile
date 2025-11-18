# Use an official Python runtime as base image
FROM python:3.11

# Set the working directory
WORKDIR /app

# Copy only requirements first for caching
COPY requirements.txt requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose the port Flask runs on
EXPOSE 5000

# Run the application
CMD ["python","get_token.py"]
