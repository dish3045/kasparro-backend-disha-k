up:
	docker compose up --build

down:
	docker compose down --volumes

test:
	docker compose run --rm app python -m unittest discover tests
