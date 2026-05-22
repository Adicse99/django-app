FROM python

WORKDIR /app
RUN freeze > requirements.txt
COPY ./requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8443

CMD [ "gunicorn", "--bind 0.0.0.0:8443", "invoice_app.wsgi:application" ]

