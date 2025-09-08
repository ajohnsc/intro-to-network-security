# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Install any needed packages specified in requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app files into the container at /app
COPY app.py .

# Expose port 5000
EXPOSE 5000

# Run the app
CMD ["flask", "run", "--host=0.0.0.0"]
