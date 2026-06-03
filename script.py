import cv2
def nothing(x):
    pass
img = cv2.imread('input.jpg')

if img is None:
    print("Error: Could not open input.jpg")
    exit()

window_name = 'Interactive Tuning'
cv2.namedWindow(window_name)
cv2.createTrackbar('Blur (Kernel)', window_name, 1, 15, nothing)
cv2.createTrackbar('Canny Thresh1', window_name, 50, 255, nothing)
cv2.createTrackbar('Canny Thresh2', window_name, 150, 255, nothing)

print("Opening window... Adjust sliders. Press 's' to save images, or 'q' to quit.")

while True:
    blur_val = cv2.getTrackbarPos('Blur (Kernel)', window_name)
    thresh1 = cv2.getTrackbarPos('Canny Thresh1', window_name)
    thresh2 = cv2.getTrackbarPos('Canny Thresh2', window_name)
    
    if blur_val % 2 == 0:
        blur_val += 1
    if blur_val < 1:
        blur_val = 1
    
    blurred_img = cv2.GaussianBlur(img, (blur_val, blur_val), 0)
    edges_img = cv2.Canny(blurred_img, thresh1, thresh2)
    
    cv2.imshow(window_name, edges_img)
    cv2.imshow('Blurred View', blurred_img)
    
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('s'):
        cv2.imwrite('output_blurred.jpg', blurred_img)
        cv2.imwrite('output_edges.jpg', edges_img)
        print("Saved current frame to 'output_blurred.jpg' and 'output_edges.jpg'!")
        
    if key == ord('q'):
        break

cv2.destroyAllWindows()