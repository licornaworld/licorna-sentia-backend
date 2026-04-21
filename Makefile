.PHONY: install migrate run test seed

install:
	pip install -r requirements.txt

migrate:
	python manage.py migrate

run:
	python manage.py runserver 0.0.0.0:8000

test:
	pytest

seed:
	python manage.py seed_initial_data
