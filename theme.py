"""
Visual theme for Savita's Birthday App: a warm, handwritten "scrapbook" look
— cream paper background, deep berry + gold accents, tilted polaroid photos.
"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Nunito:wght@400;600;700;800&display=swap');

:root {
  --ink: #2b2230;
  --berry: #b23a5c;
  --berry-dark: #8f2d49;
  --gold: #cf9a3e;
  --muted: #8a7d84;
}

.stApp {
  background: linear-gradient(180deg, #fbf6ec 0%, #f3e8d7 100%);
}

html, body, [class*="css"] {
  font-family: 'Nunito', sans-serif;
  color: var(--ink);
}

h1, h2, h3 {
  font-family: 'Caveat', cursive !important;
  color: var(--berry) !important;
  font-weight: 700 !important;
  letter-spacing: 0.5px;
}
h1 { font-size: 3.2rem !important; margin-bottom: 0 !important; }
h3 { font-size: 2rem !important; }

p, li, label, .stMarkdown, .stCaption {
  color: var(--ink);
}

hr { border-color: rgba(178, 58, 92, 0.25) !important; }

/* Buttons */
.stButton > button {
  background: var(--berry);
  color: white;
  border-radius: 999px;
  border: none;
  padding: 0.5em 1.4em;
  font-weight: 700;
  font-family: 'Nunito', sans-serif;
  box-shadow: 0 3px 8px rgba(178, 58, 92, 0.25);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
  transform: translateY(-2px);
  background: var(--berry-dark);
  box-shadow: 0 6px 14px rgba(178, 58, 92, 0.32);
  color: white;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
  font-family: 'Nunito', sans-serif;
  font-weight: 700;
  color: var(--muted);
}
.stTabs [aria-selected="true"] {
  color: var(--berry) !important;
}

/* Text inputs */
.stTextInput input, .stTextArea textarea {
  border-radius: 10px !important;
  border: 1.5px solid rgba(178, 58, 92, 0.25) !important;
}

/* Wish + essay cards */
.wish-card, .essay-line {
  background: #fffdf8;
  border-left: 4px solid var(--gold);
  padding: 12px 18px;
  border-radius: 10px;
  margin-bottom: 10px;
  box-shadow: 0 2px 8px rgba(43, 34, 48, 0.08);
  font-size: 1.05rem;
}
.essay-line .author {
  color: var(--muted);
  font-style: italic;
  font-size: 0.92rem;
}

/* Polaroid photo cards */
.polaroid-wrap {
  text-align: center;
  padding: 10px 0 24px 0;
}
.polaroid {
  background: white;
  padding: 10px 10px 30px 10px;
  box-shadow: 0 8px 18px rgba(43, 34, 48, 0.22);
  border-radius: 3px;
  display: inline-block;
  max-width: 100%;
}
.polaroid img {
  width: 100%;
  border-radius: 1px;
  display: block;
}
.polaroid.rot-l { transform: rotate(-4deg); }
.polaroid.rot-r { transform: rotate(3deg); }
.polaroid:hover { transform: rotate(0deg) scale(1.03); transition: transform 0.2s ease; }
</style>
"""