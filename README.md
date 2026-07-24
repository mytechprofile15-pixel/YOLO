# 🎉 A Birthday App for Savita

A tiny Streamlit app with a role gate (Savita vs. her friends), a
password-protected flow where Savita reveals her real birthday once (and
gets teased or celebrated accordingly), a collaborative append-only "what
makes Savita awesome" essay, and a wishes board where friends leave
messages that Savita can click open one at a time.

## How it works

- **Landing page**: pick "I'm Savita" or "I'm one of her friends".
- **Friends**: land straight on a page where they can leave a wish (private
  until Savita reveals it) and add one line to the shared essay.
- **Savita**: must enter the password `balance` (case-insensitive).
  - The *first* time she gets in, she's asked whether her birthday is the
    23rd or 24th. Answering saves it permanently — she'll never be asked
    again. Picking the 23rd shows a joking "belated birthday" message;
    picking the 24th shows a straight "happy birthday" message.
  - On every visit after that, she instead lands on her dashboard: the
    essay, and a grid of wish "cards" (one per friend) she can click to
    reveal.

## Data storage

The app uses MongoDB Atlas so that the birthday answer, wishes, and essay
lines persist across visits and across everyone using the deployed app.

If no `mongo_uri` is configured, it automatically falls back to a local
`local_data.json` file — handy for trying the app out locally without
setting up a database first, but note this won't work for a real deployed
multi-user app since each visitor needs to hit the same storage.

### Setting up MongoDB Atlas (free tier is enough)

1. Go to https://www.mongodb.com/cloud/atlas/register and create a free
   account.
2. Create a free "M0" cluster (any cloud provider/region is fine).
3. Under **Database Access**, create a database user with a username and
   password.
4. Under **Network Access**, add `0.0.0.0/0` (allow access from anywhere)
   so Streamlit Cloud can connect — or restrict it to Streamlit's IP
   ranges if you want to be stricter.
5. Click **Connect → Drivers**, copy the connection string. It looks like:
   `mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority`
6. Put that string into `.streamlit/secrets.toml` as shown in
   `secrets.toml.example`.

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

If you haven't set up `.streamlit/secrets.toml` yet, it'll just use the
local JSON fallback — good enough to click through the whole flow yourself.

## Deploying (Streamlit Community Cloud — free)

1. Push this folder to a GitHub repo.
2. Go to https://share.streamlit.io, sign in, and click "New app".
3. Point it at your repo and `app.py`.
4. In the app's **Settings → Secrets**, paste in the contents of your
   `secrets.toml` (the `mongo_uri` and `mongo_db_name` lines).
5. Deploy, then send Savita the link. 🎂

## Customizing

- Change the password in `app.py` (`PASSWORD = "balance"`).
- Edit the `coax_message()` / `wish_message()` functions for the birthday
  reveal text.
- Everything else (wishes, essay lines) is written by you and her friends
  through the app itself — no code changes needed.
