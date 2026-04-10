# Use an official Python runtime as a parent image
FROM python:3.10

# Set the working directory in the container
WORKDIR /code

# Copy the requirements file into the container
COPY ./requirements.txt /code/requirements.txt

# Install the necessary libraries
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy all your project files into the container
COPY . .

# Hugging Face uses port 7860, so we tell Uvicorn to run on that port
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "7860"]