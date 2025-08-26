# import cv2
# import numpy as np

# cap = cv2.VideoCapture(0)
# cap.set(cv2.CAP_PROP_FPS, 30) # set the fps of the video stream

# # Load object classes from file
# classes = []
# with open("models/obj.names") as file_object:
#     for class_name in file_object.readlines():
#         class_name = class_name.strip()
#         classes.append(class_name)
# print("Object list")
# print(classes)

# # Load YOLOv4-tiny model
# net = cv2.dnn.readNetFromDarknet("models/custom-yolov4-tiny-detector.cfg", "models/custom-yolov4-tiny-detector_last.weights")

# # Set input and output layers of the model
# model = cv2.dnn_DetectionModel(net)
# model.setInputParams(size=(416, 416), scale=1/255)

# while True:
#     # Read a batch of frames from the video stream
#     frames = []
#     for i in range(8):
#         success, frame = cap.read()
#         if not success:
#             break
#         frames.append(frame)

#     # Preprocess the input frames
#     preprocessed_frames = []
#     for frame in frames:
#         preprocessed_frame = cv2.resize(frame, (416, 416), interpolation=cv2.INTER_AREA)
#         preprocessed_frame = cv2.cvtColor(preprocessed_frame, cv2.COLOR_BGR2RGB)
#         preprocessed_frames.append(preprocessed_frame)

#     # Convert the preprocessed frames to a tensor
#     tensor = np.array(preprocessed_frames)
#     tensor = tensor.transpose((0, 3, 1, 2))

#     # Set the input tensor for the model
#     model.setInput(tensor)

#     # Perform object detection on the preprocessed frames
#     classIds, confidences, boxes = model.detect()

#     # Apply non-maximum suppression to the detected boxes
#     indices = cv2.dnn.NMSBoxes(boxes, confidences, score_threshold=0.5, nms_threshold=0.5)
#     boxes = boxes[indices.flatten()]
#     classIds = classIds[indices.flatten()]
#     confidences = confidences[indices.flatten()]

#     # Draw bounding boxes and labels for detected objects
#     for classId, confidence, box in zip(classIds.flatten(), confidences.flatten(), boxes):
#             x, y, w, h = box
#             className = classes[classId-1]
#             cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
#             cv2.putText(frame, f"{className.upper()} {confidence:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

#     # Display the resulting frame
#     fps = int(cap.get(cv2.CAP_PROP_FPS))
#     cv2.putText(frame, f"FPS: {fps}", (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#     cv2.imshow("Image", frame)

#     # Exit on 'q' key
#     if cv2.waitKey(1) == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()
# import cv2
# import numpy as np

# cap = cv2.VideoCapture(0)
# cap.set(cv2.CAP_PROP_FPS, 30) # set the fps of the video stream

# # Load object classes from file
# classes = []
# with open("models/obj.names") as file_object:
#     for class_name in file_object.readlines():
#         class_name = class_name.strip()
#         classes.append(class_name)
# print("Object list")
# print(classes)

# # Load YOLOv4-tiny model
# net = cv2.dnn.readNetFromDarknet("models/custom-yolov4-tiny-detector.cfg", "models/custom-yolov4-tiny-detector_last.weights")

# # Set input and output layers of the model
# model = cv2.dnn_DetectionModel(net)
# model.setInputParams(size=(416, 416), scale=1/255)

# while True:
#     # Read a batch of frames from the video stream
#     frames = []
#     for i in range(8):
#         success, frame = cap.read()
#         if not success:
#             break
#         frames.append(frame)

#     # Preprocess the input frames
#     preprocessed_frames = []
#     for frame in frames:
#         preprocessed_frame = cv2.resize(frame, (416, 416), interpolation=cv2.INTER_AREA)
#         preprocessed_frame = cv2.cvtColor(preprocessed_frame, cv2.COLOR_BGR2RGB)
#         preprocessed_frames.append(preprocessed_frame)

#     # Convert the preprocessed frames to a tensor
#     tensor = np.array(preprocessed_frames)
#     tensor = tensor.transpose((0, 3, 1, 2))

#     # Set the input tensor for the model
#     model.setInput(tensor)

#     # Perform object detection on the preprocessed frames
#     classIds, confidences, boxes = model.detect()

#     # Apply non-maximum suppression to the detected boxes
#     indices = cv2.dnn.NMSBoxes(boxes, confidences, score_threshold=0.5, nms_threshold=0.5)
#     boxes = boxes[indices.flatten()]
#     classIds = classIds[indices.flatten()]
#     confidences = confidences[indices.flatten()]

#     # Draw bounding boxes and labels for detected objects
#     for classId, confidence, box in zip(classIds.flatten(), confidences.flatten(), boxes):
#             x, y, w, h = box
#             className = classes[classId-1]
#             cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
#             cv2.putText(frame, f"{className.upper()} {confidence:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

#     # Display the resulting frame
#     fps = int(cap.get(cv2.CAP_PROP_FPS))
#     cv2.putText(frame, f"FPS: {fps}", (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#     cv2.imshow("Image", frame)

#     # Exit on 'q' key
#     if cv2.waitKey(1) == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()
import cv2
import numpy as np

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FPS, 30) # set the fps of the video stream

# Load object classes from file
classes = []
with open("models/obj.names") as file_object:
    for class_name in file_object.readlines():
        class_name = class_name.strip()
        classes.append(class_name)
print("Object list")
print(classes)

# Load YOLOv4-tiny model
net = cv2.dnn.readNetFromDarknet("models/custom-yolov4-tiny-detector.cfg", "models/custom-yolov4-tiny-detector_last.weights")

# Set input and output layers of the model
model = cv2.dnn_DetectionModel(net)
model.setInputParams(size=(416, 416), scale=1/255)

while True:
    # Read a frame from the video stream
    success, frame = cap.read()
    if not success:
        break

    # Preprocess the input frame
    input_frame = cv2.resize(frame, (416, 416), interpolation=cv2.INTER_AREA)
    input_frame = cv2.cvtColor(input_frame, cv2.COLOR_BGR2RGB)

    # Perform object detection on the preprocessed frame
    classIds, confidences, boxes = model.detect(frame, confThreshold=0.5, nmsThreshold=0.5)

    # Apply non-maximum suppression to the detected boxes
    if len(classIds) != 0:
        indices = cv2.dnn.NMSBoxes(boxes, confidences, score_threshold=0.5, nms_threshold=0.5)
        if len(indices) > 0:
            boxes = [boxes[i[0]] if isinstance(i, (list, np.ndarray)) else boxes[i] for i in indices]
            classIds = [classIds[i[0]] if isinstance(i, (list, np.ndarray)) else classIds[i] for i in indices]
            confidences = [confidences[i[0]] if isinstance(i, (list, np.ndarray)) else confidences[i] for i in indices]

            # Draw bounding boxes and labels for detected objects
            for classId, confidence, box in zip(classIds, confidences, boxes):
                x, y, w, h = box
                className = classes[classId-1]
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, f"{className.upper()} {confidence:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Display the resulting frame (save to disk instead of showing)
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    cv2.putText(frame, f"FPS: {fps}", (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    # Save each frame as an image file (overwrites each time)
    cv2.imwrite("output_frame.jpg", frame)
    print("Frame saved as output_frame.jpg")
    # Optionally, break after saving a frame, or keep running
    # To save all frames, you could use a counter for unique filenames
    # For now, press Ctrl+C to stop the script

cap.release()
cv2.destroyAllWindows()
