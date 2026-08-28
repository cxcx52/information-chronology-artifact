.PHONY: verify quick clean

verify:
	python3 run_all.py

quick:
	python3 run_all.py --quick

clean:
	rm -rf outputs build __pycache__ experiments/__pycache__
