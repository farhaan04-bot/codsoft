import cv2
from services.detector import FaceDetector

detector = FaceDetector()

image = cv2.imread("test.jpg")

faces, result = detector.detect_faces(image)

print(f"Faces Found: {len(faces)}")

cv2.imshow("Result", result)

cv2.waitKey(0)

cv2.destroyAllWindows()