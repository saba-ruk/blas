from PIL import Image, ImageFilter
import matplotlib.pyplot as plt

# Load image
img = Image.open("image.jpg")

# Convert versions
gray = img.convert("L")
edges = gray.filter(ImageFilter.FIND_EDGES)
blur = gray.filter(ImageFilter.GaussianBlur(2))

# Create 2x2 layout
plt.figure(figsize=(10, 8))

# 1. Original
plt.subplot(2, 2, 1)
plt.imshow(img)
plt.title("Original Image")
plt.axis("off")

# 2. Grayscale
plt.subplot(2, 2, 2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

# 3. Edges
plt.subplot(2, 2, 3)
plt.imshow(edges, cmap="gray")
plt.title("Edge Detection")
plt.axis("off")

# 4. Blur
plt.subplot(2, 2, 4)
plt.imshow(blur, cmap="gray")
plt.title("Blur Image")
plt.axis("off")

plt.tight_layout()
plt.show()