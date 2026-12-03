#simply loading an image
from PIL import Image
img = Image.open("sample.jpg")
img.show()
print("done")     #if this statement gets executed then there is no issue in the code

#checking characterstics of img
'''print("format of the image is:",img.format)   #JPEG
print("size of the image is:",img._size)    #(640, 427)
print("mode of the image is:",img.mode)     #RGB'''
#mode -- colour channels


#resizing an image
'''resized_image = img.resize((200,200))   #(500,200) should be entered as a tuple
resized_image.show()
print("done")'''
#resize returns a new image

#now just changing the original image itself
img.thumbnail((427,640))
img.show()
print("done")

