FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt /app/requirements.txt
COPY . /app
RUN python -m venv /opt/venv \
  && . /opt/venv/bin/activate \
  && python -m pip install --upgrade pip setuptools wheel \
  && pip install -r requirements.txt
ENV PATH="/opt/venv/bin:$PATH"
CMD ["pytest", "-q"]
