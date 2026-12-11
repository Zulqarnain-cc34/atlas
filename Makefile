EDITOR ?= vi

.PHONY: new index check recent

new:
	@f=$$(python3 scripts/new.py $(t) $(n)) && $(EDITOR) "$$f" && python3 scripts/index.py

index:
	@python3 scripts/index.py

check:
	@python3 scripts/index.py --check

recent:
	@python3 scripts/index.py --recent
