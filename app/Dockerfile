FROM python:3.13-slim
WORKDIR /app
COPY server.py .
# run as a regular user, not as root
USER 10001
EXPOSE 5000
CMD ["python", "server.py"]
