from tkinter import *
from PIL import Image, ImageTk
import requests
import random

# --- Constants ---
GRAYISH = '#F7F7F7'
API_ENDPOINT = 'https://zenquotes.io/api/quotes'


def update_quote_text(quote, author):
    """
    Updates the text inside the speech bubble with a quote and author.
    Dynamically shrinks the font size if the text doesn't fit.
    """
    text = f'{quote}\n\n— {author}'
    max_width = 250
    font_size = 20

    # Shrink font size if the text is too tall for the bubble
    while True:
        test_id = canvas.create_text(
            300, 207, text=text, width=max_width,
            font=('Arial', font_size, 'bold'), fill='white'
        )
        bbox = canvas.bbox(test_id) # bounding box of text
        canvas.delete(test_id)

        if bbox and bbox[3] - bbox[1] <= 200:  # 200 = bubble height
            break
        font_size -= 1
        if font_size < 10:  # Prevent font from becoming unreadable
            break

    canvas.itemconfig(quote_text, text=text, font=('Arial', font_size, 'bold'))


def get_rand_quote():
    """
    Selects a random quote from the data and updates the canvas.
    """
    if not data:  # In case API call fails
        canvas.itemconfig(quote_text, text='No quotes available :(')
        return

    number = random.randint(0, num_quotes-1)
    author = data[number].get('a', 'Unknown')
    quote = data[number].get('q', 'No quote available')
    update_quote_text(quote, author)


# --- Tkinter Setup ---
root = Tk()
root.title('Snippets of Wisdom')

canvas = Canvas(root, width=631, height=943, bg=GRAYISH, highlightthickness=0)
canvas.grid(row=0, column=0)

# --- Load Images ---
try:
    einstein_img = PhotoImage(file='cart_einst.png')
    canvas.create_image(315, 472, image=einstein_img)

    bubble_img = PhotoImage(file='background.png')
    canvas.create_image(300, 250, image=bubble_img)
except Exception as e:
    print('Error loading images:', e)

# Text field for quotes
quote_text = canvas.create_text(
    300, 207, text='', width=250,
    font=('Arial', 20, 'bold'), fill='white'
)

# Lamp button
try:
    lamp_img_original = Image.open('lamp.png')
    lamp_img_resized = lamp_img_original.resize((100, 100))
    lamp_img = ImageTk.PhotoImage(lamp_img_resized)

    lamp_button = Button(
        image=lamp_img,
        borderwidth=0,
        highlightthickness=0,
        relief='flat',
        activebackground=GRAYISH,
        bg=GRAYISH,
        command=get_rand_quote
    )
    canvas.create_window(520, 400, window=lamp_button)
except Exception as e:
    print('Error loading lamp button:', e)

# --- Fetch Quotes from API ---
data = []
num_quotes = 0
try:
    response = requests.get(url=API_ENDPOINT, timeout=5)
    if response.status_code == 200:
        data = response.json()
        num_quotes = len(data)
    else:
        print('Failed to fetch quotes, status code:', response.status_code)
except Exception as e:
    print('Error fetching quotes:', e)

# Show first random quote
get_rand_quote()

# --- Run Tkinter main loop ---
root.mainloop()