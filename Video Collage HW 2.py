import cv2
import numpy as np
import os

imageFolder = 'Homework\Images\Stop Motion Images'
imageNames = []

for filename in os.listdir(imageFolder):
    if filename.endswith('.jpg') or filename.endswith('.png'):
        imageNames.append(filename)

if len(imageNames) == 0:
    print('NO FILE AVAILABLE')

else:
    images = []
    width, height = 420, 578

    for image in imageNames:
        imagePath = os.path.join(imageFolder, image)
        image = cv2.imread(imagePath)
        image = cv2.resize(image, (width, height))
        images.append(image)

    videoFile = cv2.VideoWriter('Homework\Images\Stop Motion Images\Video Collage HW 2.mp4', cv2.VideoWriter_fourcc(*'XVID'), 24 , (width, height))

    for i in images:
        videoFile.write(i)

    videoFile.release()

    for i in images:
        cv2.imshow('Video', i)
        cv2.waitKey(1000)


cv2.destroyAllWindows()
