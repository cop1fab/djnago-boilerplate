.PHONY: build up down test lint format clean

build:
	docker-compose build

up:
	docker-compose up

down:
	docker-compose down

test:
	docker-compose run --rm web python manage.py test

lint:
	docker-compose run --rm web flake8 .
	docker-compose run --rm web black --check .
	docker-compose run --rm web isort --check-only .

format:
	docker-compose run --rm web black .
	docker-compose run --rm web isort .

clean:
	find . -name "*.pyc" -exec rm -f {} +
	find . -name "__pycache__" -exec rm -rf {} +
