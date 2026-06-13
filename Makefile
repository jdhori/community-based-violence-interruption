PY := python3
SCRIPTS := scripts
DOC := document

.PHONY: export md html pdf verify clean

export: md html pdf

md:
	$(PY) $(SCRIPTS)/build_md.py

html:
	$(PY) $(SCRIPTS)/build_html.py

pdf:
	$(PY) $(SCRIPTS)/build_pdf.py

verify: pdf
	$(PY) $(SCRIPTS)/verify_pdf.py

clean:
	rm -f $(DOC)/community-based-violence-interruption.md \
	      $(DOC)/community-based-violence-interruption.html \
	      $(DOC)/community-based-violence-interruption.pdf
