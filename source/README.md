# The Know-How Program website
Plain HTML, CSS and one script. Upload the folder to any web host; index.html is the homepage.
- To add an industry page, copy an entry in `industries.py` and add its slug to a group at the bottom of that file.
- The fit check opens an email to hello@nsbm.ai with the answers filled in. To send leads to a form service or CRM instead, set ENDPOINT at the top of site.js.
- Photos are from Unsplash (free for commercial use, no credit required), converted to black and white.
- The source folder rebuilds everything: edit `pages.py` and `industries.py` (the program name is on the first lines), then run `python3 build.py`.
- Before going live, rebuild with the public address: `BASE=https://your-address python3 build.py`. That adds the sitemap, robots file and link previews.
