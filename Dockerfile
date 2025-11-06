FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
EXPOSE 5000
# Ensure entrypoint is executable inside the image
RUN chmod +x /app/entrypoint.sh || true
ENV APP_UID=1000
ENV APP_GID=1000
USER root
ENTRYPOINT ["/bin/sh", "-c", "/app/entrypoint.sh \"$@\"", "--"]
CMD ["python", "app.py"]
