# Newcastle Greens volunteer landing page (/together)

Standalone volunteer landing page for the Newcastle Greens. Plain HTML/CSS, no build step.

```
index.html            page and the tag pass-through script
assets/css/site.css   all styles (NationBuilder rewrites url(...) inside templates, so they live here)
assets/img/           images (exported from the Figma design)
assets/video/         looping hero video behind TOGETHER (stabilised, muted)
assets/fonts/         self-hosted Roboto, Roboto Condensed, Anton (SIL OFL / Apache 2.0)
```

## Publish on GitHub Pages

1. Create a public repo (e.g. `join-page`) and push these files to `main`.
2. Repo **Settings → Pages**: Source = *Deploy from a branch*, Branch = `main` / `(root)`.
3. The temporary URL is `https://<org-or-user>.github.io/join-page/`.

## Point join.newcastlegreens.org.au at it

1. In DNS, add a `CNAME` record: `join` → `<org-or-user>.github.io`
   (if the domain is on Cloudflare, set it to **DNS only**, grey cloud, at least until the certificate is issued).
2. Repo **Settings → Pages → Custom domain**: enter `join.newcastlegreens.org.au` and save.
   GitHub commits a `CNAME` file to the repo. Don't add one by hand before DNS is in place,
   or the github.io URL will start redirecting to a domain that doesn't resolve yet.
3. Once the check passes, tick **Enforce HTTPS**.
4. Optional, recommended: verify the domain under the org's **Settings → Pages** so nobody else can claim it.

## Tracking links

Every "Volunteer with us" / "Get involved" / "Count me in" button goes to
`https://www.newcastlegreens.org.au/volunteer`. A small script copies these tags from the
landing page URL onto those links (other query parameters are ignored):

`utm_source, utm_medium, utm_campaign, utm_term, utm_content, utm_id, utm_source_platform,
recruiter_id, gclid, gbraid, wbraid, fbclid, msclkid`

Example: `https://www.newcastlegreens.org.au/together?utm_source=flyer&utm_medium=print&recruiter_id=123`
sends people to `https://www.newcastlegreens.org.au/volunteer?utm_source=flyer&utm_medium=print&recruiter_id=123`,
so NationBuilder credits the recruiter.

The page itself loads no analytics. If the main site gets a GA4 / Tag Manager ID, add the same snippet to `<head>`.

## NationBuilder version (www.newcastlegreens.org.au/together)

`nationbuilder-template.html` is the same page with every image and font loading from GitHub Pages,
ready to paste into a NationBuilder page's custom template (with "Ignore THEME layout template" ticked).
After changing `index.html`, run `python3 make-nationbuilder-template.py` and paste the result in again.
Image-only changes don't need a re-paste: push them here and they appear on /together.
