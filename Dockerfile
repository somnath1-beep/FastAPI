FROM python:3.11-slim

# Set the working directory
WORKDIR /usr/src/app

COPY requirements.txt ./ 
#COPY requirements.txt in the working directory

RUN pip install --no-cache-dir -r requirements.txt 
# Install dependencies in working directory

COPY . . 
# Copy the rest of the application code to the working directorycopy first . means copy the current directory (where the Dockerfile is located) to the working directory in the container. The second dot (.) represents the destination directory inside the container, which is set to `usr/src/app` by the WORKDIR command.
CMD ["uvicorn","app.main:app", "--host", "0.0.0.0","--port", "8000"] 
# Set the command to run the application when the container starts
