.PHONY: run dev test lint

dev:
	uvicorn src.app:build_app --host 0.0.0.0 --port $${APP_PORT:-8081} --reload


run:
	uvicorn src.app:build_app --host 0.0.0.0 --port $${APP_PORT:-8080}


test:
	pytest -q


# hooks:
# 	pre-commit install