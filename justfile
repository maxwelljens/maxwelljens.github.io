default: build

# Compile Tailwind CSS into assets/css/site.css
css:
    sh scripts/build-css.sh

# Build the production site into docs/ and validate it
build: css doc-thumbs
    hugo --gc
    python3 scripts/check-site.py

# Generate WebP page thumbnails for PDFs used by the documents shortcode
doc-thumbs:
    python3 scripts/build-doc-thumbs.py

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
