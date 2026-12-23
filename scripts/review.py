"""Build one offline review document from the static website."""
import base64,re
from pathlib import Path
d=Path(__file__).resolve().parents[1]/'dist'
def uri(path,mime):
    return 'data:'+mime+';base64,'+base64.b64encode((d/path).read_bytes()).decode()
s=(d/'index.html').read_text()
archive=(d/'publications.html').read_text().split('<main id="main">')[1].split('</main>')[0]
archive=archive.replace('<div class="shell archive">','<div class="shell archive" id="bibliography">')
s=s.replace('</main>',archive+'</main>').replace('./publications.html','#bibliography')
s=s.replace('<link rel="stylesheet" href="./styles.css">','<style>'+(d/'styles.css').read_text()+'</style>')
s=s.replace('./images/rom-photo.webp',uri('images/rom-photo.webp','image/webp'))
s=s.replace('./favicon.svg',uri('favicon.svg','image/svg+xml'))
s=s.replace('href="./Rom-Gutman-CV.pdf"','download="Rom-Gutman-CV.pdf" href="'+uri('Rom-Gutman-CV.pdf','application/pdf')+'"')
assert 'href="./' not in s and 'src="./' not in s and 'id="bibliography"' in s
(d.parent/'Rom-Gutman-preview.html').write_text(s)
