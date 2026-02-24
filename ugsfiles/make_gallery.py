import os
import random

def generate_hydra_gallery():
    folder_path = os.getcwd()  # we're inside /home/one/Downloads/ugsfiles

    # Collect all .html files
    entries = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.html'):
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, folder_path)
                # Skip the gallery itself
                if rel_path.lower() in ['gallery.html', './gallery.html', 'gALLERY.html']:
                    continue
                # Display name: filename without .html, cleaned up
                name = os.path.splitext(file)[0]
                name = name.replace('-', ' ').replace('_', ' ').title()
                if not name.strip():
                    name = os.path.basename(root)
                entries.append((rel_path, name))

    if not entries:
        print("No .html files found.")
        print("Quick check:  run →  find . -iname '*.html'")
        return

    def random_vibrant_color():
        # Slightly more saturated & vivid colors that pop on black
        hue = random.randint(0, 360)
        return f"hsl({hue}, 85%, 58%)"

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Hydra – Files</title>
  <style>
    * { margin:0; padding:0; box-sizing:border-box; }
    body {
      background:#000;
      color:#eee;
      font-family:Arial,Helvetica,sans-serif;
      min-height:100vh;
      padding:40px 20px 80px;
      position:relative;
      overflow-x:hidden;
    }

    /* Red atmospheric glow/fog */
    .red-glow {
      position:fixed;
      inset:0;
      pointer-events:none;
      background:
        radial-gradient(circle at 20% 30%, rgba(180,0,0,0.20) 0%, transparent 60%),
        radial-gradient(circle at 80% 70%, rgba(140,0,0,0.25) 0%, transparent 65%);
      opacity:0.75;
      animation:breathe 16s ease-in-out infinite alternate;
    }
    @keyframes breathe {
      0%   { opacity:0.60; transform:scale(1.02); }
      100% { opacity:0.90; transform:scale(1.00); }
    }

    h1 {
      text-align:center;
      font-size:5rem;
      color:#000;
      -webkit-text-stroke:3px #c00;
      text-shadow:0 0 30px #c00, 0 0 60px #800;
      margin:0 0 50px;
      letter-spacing:-3px;
      text-transform:uppercase;
    }

    .grid {
      display:grid;
      grid-template-columns:repeat(auto-fit, minmax(220px, 1fr));
      gap:2.5rem;
      max-width:1600px;
      margin:0 auto;
      padding:0 1rem;
    }

    .card {
      width:220px;
      height:220px;
      border-radius:14px;
      text-decoration:none;
      position:relative;
      overflow:hidden;
      transition:all 0.28s ease;
      box-shadow:0 8px 24px rgba(0,0,0,0.7);
      cursor:pointer;
    }

    .card:hover {
      transform:translateY(-12px) scale(1.08);
      box-shadow:0 20px 50px rgba(200,0,0,0.45);
    }

    .card::after {
      content:attr(data-name);
      position:absolute;
      inset:0;
      display:flex;
      align-items:center;
      justify-content:center;
      background:rgba(180,0,0,0.65);
      color:#fff;
      font-size:1.35rem;
      font-weight:700;
      text-align:center;
      padding:1.5rem;
      opacity:0;
      transition:opacity 0.3s ease;
      -webkit-text-stroke:0.8px #000;
      text-shadow:0 0 12px #c00;
      pointer-events:none;
    }

    .card:hover::after {
      opacity:1;
    }

    /* Subtle red drifting particles */
    .particle {
      position:absolute;
      background:rgba(200,0,0,0.5);
      border-radius:50%;
      pointer-events:none;
      animation:float linear infinite;
      box-shadow:0 0 12px rgba(200,0,0,0.6);
    }

    @keyframes float {
      0%   { transform:translateY(110vh) scale(0.4); opacity:0; }
      10%  { opacity:0.7; }
      90%  { opacity:0.7; }
      100% { transform:translateY(-30vh) scale(1.3); opacity:0; }
    }
  </style>
</head>
<body>

  <div class="red-glow"></div>

  <h1>HYDRA FILES</h1>

  <div class="grid">
'''

    for rel_path, name in sorted(entries, key=lambda x: x[1].lower()):
        color = random_vibrant_color()
        safe_name = name.replace('"', '&quot;').replace('<', '&lt;')
        html += f'    <a href="{rel_path}" class="card" target="_blank" style="background:{color};" data-name="{safe_name}"></a>\n'

    html += '''  </div>

  <script>
    function spawnParticles(n = 50) {
      for (let i = 0; i < n; i++) {
        const p = document.createElement('div');
        p.className = 'particle';
        const size = Math.random() * 5 + 2;
        p.style.width = p.style.height = size + 'px';
        p.style.left = Math.random() * 100 + 'vw';
        p.style.animationDuration = (Math.random() * 40 + 25) + 's';
        p.style.animationDelay = Math.random() * 20 + 's';
        document.body.appendChild(p);
      }
    }
    spawnParticles();
  </script>

</body>
</html>'''

    output_file = os.path.join(folder_path, 'GALLERY.html')

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"\nHydra-style gallery created → {output_file}")
    print(f"Found and linked {len(entries)} HTML files.")

if __name__ == '__main__':
    generate_hydra_gallery()
