#!/usr/bin/env python3
"""Build Ryan's Training Log from one source.

  python3 build.py   -> index.html (the website, and the downloadable file) + version.json

src/head.html    the <head>
src/app.html     the whole app (markup, styles, script) with /*@VERSION@*/ and <!--@VENDOR@--> slots
src/vendor/      jsPDF and jsPDF-AutoTable (MIT), built in so PDFs work offline
"""
import json, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
VERSION = datetime.datetime.now().strftime('%Y.%m.%d.%H%M')


def main():
    src = ROOT / 'src'
    app = (src / 'app.html').read_text()
    assert app.count('/*@VERSION@*/') == 1 and app.count('<!--@VENDOR@-->') == 1
    libs = '\n'.join((src / 'vendor' / f).read_text() for f in ('jspdf.umd.min.js', 'jspdf.plugin.autotable.min.js'))
    libs = libs.replace('</script', '<\\/script')
    vendor = '<script>/* jsPDF 2.5.1 (MIT) and jsPDF-AutoTable 3.8.2 (MIT) */\n' + libs + '\n</script>'
    app = app.replace('<!--@VENDOR@-->', vendor).replace('/*@VERSION@*/', VERSION)
    (ROOT / 'index.html').write_text((src / 'head.html').read_text() + app)
    (ROOT / 'version.json').write_text(json.dumps({'version': VERSION}) + '\n')
    print('index.html + version.json', VERSION)


if __name__ == '__main__':
    main()
