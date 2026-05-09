FROM python:3.9-slim
WORKDIR /app
RUN pip install flask
COPY . .
# Ensure the log file exists and is writable
RUN touch interactions.log && chmod 666 interactions.log
EXPOSE 5000
CMD ["python", "app.py"]