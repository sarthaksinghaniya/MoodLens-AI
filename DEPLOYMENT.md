# Deployment Guide: Flask Sentiment Analysis App

This guide explains how to deploy your Flask app to Render or Railway.

---

## 1. Project Requirements

- `requirements.txt` must list all dependencies:
  - Flask
  - TextBlob

- `app.py` must have this run block:
  ```python
  if __name__ == '__main__':
      import os
      port = int(os.environ.get('PORT', 5000))
      host = '0.0.0.0' if os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT') else '127.0.0.1'
      debug = not (os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT'))
      app.run(debug=debug, host=host, port=port)
  ```

---

## 2. Deploy on Render

1. **Push your code to GitHub.**
2. Go to [https://render.com/](https://render.com/) and sign in.
3. Click **New +** → **Web Service**.
4. Connect your GitHub repo.
5. Set **Build Command**: `pip install -r requirements.txt`
6. Set **Start Command**: `python app.py`
7. Render will auto-detect the port from the `PORT` environment variable.
8. Click **Create Web Service**. Wait for build and deploy.

---

## 3. Deploy on Railway

1. **Push your code to GitHub.**
2. Go to [https://railway.app/](https://railway.app/) and sign in.
3. Click **New Project** → **Deploy from GitHub repo**.
4. Select your repo and deploy.
5. Railway will auto-detect Python and install dependencies.
6. Set **Start Command**: `python app.py`
7. Railway sets the `PORT` environment variable automatically.
8. Wait for deployment to finish. Visit your app at the generated URL.

---

## 4. Notes
- No need for Procfile or special config files.
- Make sure `requirements.txt` and `app.py` are in the root directory.
- For static files, Flask will serve from the `static/` folder automatically.
- For custom domains, follow Render/Railway docs.

---

## 5. Troubleshooting
- If you see a port error, make sure you use `os.environ.get('PORT', 5000)` in `app.run()`.
- If you see a 404 for CSS, check that `static/style.css` exists and is referenced correctly in your template.
- For other issues, check the Render or Railway build logs.

---

Happy deploying! 🚀
