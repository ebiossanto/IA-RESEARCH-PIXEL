.PHONY: test prove manifest all

all: test prove manifest

test:
	python3 -m unittest -v

prove:
	python3 pixel_cli.py prove --vertices 4 > evidence/ric-proof.json

manifest:
	python3 pixel_cli.py manifest --root . --output evidence/MANIFEST.json
