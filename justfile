default: build

# Compile Tailwind CSS into assets/css/site.css
css:
    sh scripts/build-css.sh

# Build the production site into docs/ and validate it
build: css
    hugo --gc
    python3 scripts/check-site.py

# Validate the built docs/ output
check:
    python3 scripts/check-site.py

# Serve the site locally (writes generated output into docs/)
server:
    hugo -d docs server

# Remove local generated caches
clean:
    rm -rf resources .cache

# Generate A4 article PDFs via the isolated pdf/ Pandoc + Typst pipeline
pdfs:
    python3 pdf/build.py
