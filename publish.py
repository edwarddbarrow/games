#!/usr/bin/env python3
"""Publish a game build to this site.

    python3 publish.py <folder> <path/to/game.html>

    folder: windward | broadside | toybox (or a new folder name for a new game)

Copies the build to <folder>/index.html and makes it work as an iPad home-screen app:
  * pulls an embedded apple-touch-icon (data: URI) out into <folder>/icon.png,
    or adds a link to an existing <folder>/icon.png when the build has none
  * adds the home-screen web app tap fix (iOS 26 can misplace taps in
    "Open as Web App" mode unless the page stays pinned at the top)
Running it twice is safe. Commit and push afterwards:
    git add -A && git commit -m "Update <game>" && git push
A new game also needs a card on the home page (index.html).
"""
import base64, os, re, sys

FIX_MARK = 'home-screen web app fix'
FIX = '''<!-- home-screen web app fix: keep the page pinned so taps land where the buttons are -->
<style>html,body{overflow:hidden;overscroll-behavior:none}</style>
<script>(function(){var sa=navigator.standalone||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches);if(!sa)return;function fix(){if(window.scrollX||window.scrollY)window.scrollTo(0,0);}['load','pageshow','resize','orientationchange','focusout','visibilitychange'].forEach(function(e){addEventListener(e,function(){fix();setTimeout(fix,250);setTimeout(fix,1000);});});if(window.visualViewport){visualViewport.addEventListener('resize',fix);visualViewport.addEventListener('scroll',fix);}})();</script>
'''


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    folder, src = sys.argv[1].strip('/'), sys.argv[2]
    root = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(root, folder)
    os.makedirs(out_dir, exist_ok=True)
    s = open(src, encoding='utf8').read()
    if '</head>' not in s:
        sys.exit('No </head> in the build; is this the right file?')

    m = re.search(r'<link rel="apple-touch-icon" href="data:image/png;base64,([^"]*)">', s)
    if m:
        open(os.path.join(out_dir, 'icon.png'), 'wb').write(base64.b64decode(m.group(1)))
        s = s.replace(m.group(0), '<link rel="apple-touch-icon" href="icon.png">', 1)
    elif 'apple-touch-icon' not in s and os.path.exists(os.path.join(out_dir, 'icon.png')):
        s = s.replace('</head>', '<link rel="apple-touch-icon" href="icon.png">\n</head>', 1)

    if FIX_MARK not in s:
        s = s.replace('</head>', FIX + '</head>', 1)

    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf8').write(s)
    print(f'Published {src} -> {folder}/index.html')


if __name__ == '__main__':
    main()
