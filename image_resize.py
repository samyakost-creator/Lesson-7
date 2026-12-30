import cv2

image = cv2.imread('KEGSPIC.webp')

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)


cv2.resizeWindow('Loaded Image', 200, 200)
cv2.imshow('input_image_small.webp', image)

cv2.waitKey(0)

cv2.resizeWindow('Loaded Image', 400, 400)
cv2.imshow('input_image_medium.webp', image)

cv2.waitKey(1)

cv2.resizeWindow('Loaded Image', 600, 600)
cv2.imshow('input_image_large.webp', image)


cv2.waitKey(2)

cv2.destroyAllWindows()

print(f'Image Dimensions: {image.shape}')