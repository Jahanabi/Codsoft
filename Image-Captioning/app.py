import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from transformers import BlipProcessor, BlipForConditionalGeneration

# Load model
processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

# Generate Caption
def generate_caption():

    file_path = filedialog.askopenfilename(
        filetypes=[("Images", "*.jpg *.jpeg *.png")]
    )

    if not file_path:
        return

    image = Image.open(file_path).convert("RGB")

    display = image.resize((350,250))
    photo = ImageTk.PhotoImage(display)

    image_label.config(image=photo)
    image_label.image = photo

    inputs = processor(image, return_tensors="pt")

    output = model.generate(**inputs)

    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    caption_label.config(
        text="Caption:\n\n"+caption
    )


root = tk.Tk()

root.title("AI Image Caption Generator")

root.geometry("700x650")

title = tk.Label(
    root,
    text="AI Image Caption Generator",
    font=("Arial",20,"bold")
)

title.pack(pady=15)

btn = tk.Button(
    root,
    text="Upload Image",
    command=generate_caption,
    bg="green",
    fg="white",
    font=("Arial",12),
    width=20
)

btn.pack()

image_label = tk.Label(root)
image_label.pack(pady=20)

caption_label = tk.Label(
    root,
    text="Upload an image...",
    font=("Arial",14),
    wraplength=600,
    justify="center"
)

caption_label.pack(pady=20)

root.mainloop()