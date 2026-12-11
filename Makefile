EDITOR ?= vi

.PHONY: new index check

new:
	@f=$$(python3 scripts/new.py "$(k)" "$(n)") && $(EDITOR) "$$f" && python3 scripts/index.py

index:
	@python3 scripts/index.py

check:
	@python3 scripts/index.py --check
