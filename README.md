# Coffee Shop QR Menu

This workspace contains a simple QR code generator for your coffee shop menu.

## How it works

- `menu.txt` contains your menu text.
- `generate_qr.py` creates a QR code image from that text.
- Customers scan `qr_menu.png` with their phone and see the menu.

## Setup

1. Install Python if you don't already have it.
2. Open a terminal in this folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Generate the QR code

```bash
python generate_qr.py
```

This creates `qr_menu.png`.

## Use a website URL instead

If you host your menu online, generate a QR code for the URL:

```bash
python generate_qr.py --url https://example.com/menu
```

## Use the local web menu page

You can serve a simple menu page from this folder using:

```bash
python serve_menu.py
```

Then open the page in your browser or on a phone on the same Wi-Fi at:

```text
http://localhost:8000/menu.html
http://<your-local-ip>:8000/menu.html
```

Generate a QR code that points to this menu page:

```bash
python generate_qr.py --url http://<your-local-ip>:8000/menu.html
```

Replace `<your-local-ip>` with the address shown by `serve_menu.py`.

## Customize the menu

Edit `menu.txt` or `menu.html` with your own items and prices, then run the script again.

## Publish publicly with GitHub Pages

1. Create a new GitHub repository and push this folder to `main`.
2. Enable Pages in your repo settings (the workflow will publish to the `gh-pages` branch automatically).
3. After the workflow runs, your site will be available at:

```text
https://<your-github-username>.github.io/<your-repo>/
```

Replace `<your-github-username>` and `<your-repo>` with your details.

Generate a public QR code for that URL:

```bash
python generate_qr.py --url https://<your-github-username>.github.io/<your-repo>/ --output qr_public.png
```

Once the page is public, scanning `qr_public.png` opens the live menu on any phone.
