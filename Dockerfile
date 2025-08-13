# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
# This should be copied before the app code to leverage Docker caching
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy your app directory into the container
COPY app .

# Make port 8501 available to the world outside this container
EXPOSE 8501

# Define the command to run your app using streamlit
# Note: The path to the script is now just "app.py" because our WORKDIR is /app
# and we copied the contents of the local "app" folder into it.
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.enableCORS=false"]
