import tkinter as tk
from PIL import Image,ImageEnhance,ImageOps,ImageFilter,ImageTk
from tkinter import filedialog,colorchooser,messagebox,simpledialog


# screen setup
screen=tk.Tk()
screen.title("Mini photo editor")
screen.geometry("1000x750")
screen.config(bg="gray")



# canvas to display image
canvas = tk.Canvas(screen, width=500, height=400, background='white')
canvas.pack(pady=20,anchor="center")

# frame for buttons and sliders
toolbar=tk.Frame(screen, bg="skyblue")
toolbar.pack(pady=10,anchor="w",padx=20)

orignal_image=None
edit_base_image=None
current_image=None
display=None

# mutable
undo_stack=[]
redo_stack=[]

def apply_adjustments():
    global current_image,brightness_var,contrast_var,Saturation_var,tint_var
    if edit_base_image is None:
        return
    image=edit_base_image.copy()
    b=max(0.25, min(2.0,brightness_var.get()))
    c=max(0.25, min(2.0,contrast_var.get()))
    s=max(0.25, min(2.0,Saturation_var.get()))
    t=max(0.25, min(1.0,tint_var.get()))
    image=ImageEnhance.Brightness(image).enhance(b)
    image=ImageEnhance.Contrast(image).enhance(c)
    image=ImageEnhance.Color(image).enhance(s)
   
    if t>0:
        tint_new_image=Image.new("RGB", image.size,tint_color)
        final_image=Image.blend(image,tint_new_image,t)
    current_image=final_image
    show_image(current_image)


def adjust_brightness(): 
    global edit_base_image
    if edit_base_image is None: return
    edit_base_image=edit_base_image.filter(ImageFilter.GaussianBlur())
    apply_adjustments()

def adjust_contrast():
    global edit_base_image
    if edit_base_image is None: return
    edit_base_image=ImageOps.autocontrast(edit_base_image)
    apply_adjustments()

def show_image(pil_image):
    global display
    if pil_image is None:
        print("No image selected")
        return
    image_copy=pil_image.copy()
    print(image_copy)
    
    
    w,h=image_copy.size


    display=ImageTk.PhotoImage(image_copy)
    canvas.delete("all")
    canvas.create_image(200, 200, anchor="center", image=display)
    print(image_copy)

def open_image():
    global edit_base_image
    path = filedialog.askopenfilename(
    title="Select an image",
    filetypes=[
        ("Images", "*.png *.jpg *.jpeg *.gif *.bmp *.tiff *.heic"),
    ],
)
    
    
    print(path)
    if not path:
        return
    orignal_image=Image.open(path).convert("RGB")
    edit_base_image=orignal_image
    undo_stack.clear()
    redo_stack.clear()
    apply_adjustments()

# for loop
for text,cmd in [("Open",open_image),("Save",1),("Undo",1),("Redo",1),("Zoom in",1),("Zoom out",1),("Rotate",1),("Flip x",1),("Flip y",1),("Reset",1)]:
    tk.Button(toolbar,text=text,bg="green",fg="black",bd=2, command=cmd).pack(side="left",padx=5)

sliders=tk.Frame(screen, bg="pink")
sliders.pack(pady=10, anchor="w",padx=20)

brightness_var=tk.DoubleVar(value=1.0)
contrast_var=tk.DoubleVar(value=1.0)
Saturation_var=tk.DoubleVar(value=1.0)
tint_var=tk.DoubleVar(value=1.0)
tint_color="blue"
# range for brightness
slider_list=[
    ("Brightness", brightness_var,0,2,apply_adjustments),
    ("Contrast", contrast_var,0,2,apply_adjustments),
    ("Saturation", Saturation_var,0,2,""),
    ("Tint", tint_var,0,1,"")
    ]

for row, (name, var, low, high,cmd) in enumerate(slider_list):
    tk.Label(sliders, text=name, bg="skyblue", width=12, anchor="w",
             font=("Arial", 10, "bold")).grid(row=row, column=0, padx=10, pady=2, sticky="w")
    tk.Scale(sliders, orient="horizontal", length=300, from_=low, to=high,
             resolution=0.05, variable=var, bg="skyblue",
             highlightthickness=0, command=cmd).grid(row=row, column=1, padx=10)

# contrast
# staturation
# tint color






# screen run
screen.mainloop()