#!/usr/bin/env python3
"""Rebuild nationbuilder-template.html from index.html.

Same page, but every image, font and video loads from GitHub Pages, so it can be pasted
into the /together page's custom template in NationBuilder ("Ignore THEME layout template" ticked).
Run:  python3 make-nationbuilder-template.py
"""
BASE = "https://bxjx.github.io/join-newcastlegreens/"
PAGE = "https://www.newcastlegreens.org.au/together"

s = open("index.html", encoding="utf-8").read()
s = s.replace('url("assets/', 'url("' + BASE + "assets/").replace('"assets/', '"' + BASE + "assets/")
s = s.replace('href="https://join.newcastlegreens.org.au/"', 'href="' + PAGE + '"')
s = s.replace('content="https://join.newcastlegreens.org.au/"', 'content="' + PAGE + '"')
s = s.replace('content="https://join.newcastlegreens.org.au/assets/', 'content="' + BASE + "assets/")
s = s.replace("e.g. join.newcastlegreens.org.au/?utm_source", "e.g. www.newcastlegreens.org.au/together?utm_source")
s = s.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n<!-- NationBuilder custom template for /together. Built from index.html in "
              "github.com/bxjx/join-newcastlegreens by make-nationbuilder-template.py. Assets load from GitHub Pages. -->", 1)
for bad in ("{{", "{%"):
    assert bad not in s, "Liquid tag found: NationBuilder would try to run it"
assert "url(" not in s, "url(...) in the page: NationBuilder rewrites these. Put it in assets/css/site.css instead"
assert '"assets/' not in s and "url(\"assets/" not in s, "a relative asset path is left"
open("nationbuilder-template.html", "w", encoding="utf-8").write(s)
print("Wrote nationbuilder-template.html")
