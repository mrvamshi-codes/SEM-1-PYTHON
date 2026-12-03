from PIL import Image

img = Image.open("cat_sample.jpg")
img.show()

#changing colour of the image    -- .convert()
#RGB - color(3 channels)
#RGBA - color + transperancy
#CMYK - printing format
#L - grey scale(8-bit)
#1 - black and white(1-bit)
gray_img = img.convert("L")
gray_img.show()
gray_img.save("cat_output.jpg")

#rotating the image   --  .rotate(degrees)
rotated_img = img.rotate(45)
rotated_img.show()

#cropping - .crop(left,upper,right,lower)
cropped_img = img.crop()