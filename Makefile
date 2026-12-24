TEMPLATE := day00

.PHONY: next run test check

# Create the folder after the highest existing dayNN/, copied from the day00 template.
next:
	@last=$$(ls -d day[0-9][0-9] | sed 's/day//' | sort -n | tail -1); \
	next=$$(printf '%02d' $$((10#$$last + 1))); \
	dir=day$$next; \
	if [ -e $$dir ]; then echo "$$dir already exists"; exit 1; fi; \
	mkdir $$dir; \
	sed "s/day00/$$dir/g" $(TEMPLATE)/day00.blood > $$dir/$$dir.blood; \
	touch $$dir/input; \
	echo "created $$dir/  (paste your input into $$dir/input, then: make run DAY=$$next)"

# make run DAY=01
run:
	cd day$(DAY) && blood run aoc2026.day$(DAY).main

test:
	blood test

check:
	blood check
