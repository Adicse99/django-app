FROM python:3.12

WORKDIR /app

RUN cd /app
COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY . /app
RUN python manage.py makemigrations && python manage.py migrate && python manage.py collectstatic --noinput

EXPOSE 8443

CMD [ "gunicorn", "--bind 0.0.0.0:8443", "invoice_app.wsgi:application" ]

