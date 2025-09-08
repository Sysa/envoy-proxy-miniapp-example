FROM python:3.11-slim
WORKDIR /app
COPY multiport_app.py /app
CMD ["python", "multiport_app.py"]