FROM python:3.12-slim@sha256:f1260cb0f45511af7894d86b62ee1599386c9eb118c7fb104868e82ef7ef39cb

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log