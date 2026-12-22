# The Know-How Program website
Plain HTML, CSS and one script. Upload the folder to any web host; index.html is the homepage.
- construction.html is the template for every other industry page.
- The fit check opens an email to hello@nsbm.ai with the answers filled in. To send leads to a form service or CRM instead, set ENDPOINT at the top of site.js.
- Photos are from Unsplash (free for commercial use, no credit required), converted to black and white.
- The source folder rebuilds everything: edit pages.py (the program name is on the first lines), then run `python3 build.py`.
- Before going live, rebuild with the public address: `BASE=https://your-address python3 build.py`. That adds the sitemap, robots file and link previews.
