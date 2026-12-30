import cv2

image = cv2.imread('KEGSPIC.webp')

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Loaded Image', 100, 100)

cv2.imshow('Loaded Image', image)

cv2.waitKey(0)

cv2.destroyAllWindows()

print(f'Image Dimensions: {image.shape}')