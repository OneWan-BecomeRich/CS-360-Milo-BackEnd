FROM python:3.12.6

# Set the working directory inside the container
WORKDIR /milo-backend-docker

# Copy the project files into the container
COPY requirements.txt /milo-backend-docker

# Install dependencies
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY . /milo-backend-docker
# Expose the port FastAPI will run on
EXPOSE 8000

# Command to run FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000","--reload"]
