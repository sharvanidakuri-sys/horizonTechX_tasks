import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import pandas as pd
from PIL import Image

st.set_page_config(
    page_title="AI Object Detection & Tracking",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Object Detection & Tracking System")

st.write(
    "Upload an image or video and detect/track objects using YOLOv8."
)

st.markdown("---")

@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")

model = load_model()

file = st.file_uploader(
    "Upload Image or Video",
    type=["jpg", "jpeg", "png", "mp4", "avi", "mov","webp"]
)

if file is not None:

    file_type = file.type

    # IMAGE DETECTION
    if "image" in file_type:

        image = Image.open(file)

        st.subheader("Original Image")
        st.image(image, use_container_width=True)

        if st.button("🚀 Detect Objects"):

            results = model(image)

            annotated = results[0].plot()

            st.success("Detection Complete!")

            st.subheader("Detected Objects")
            st.image(
                annotated,
                channels="BGR",
                use_container_width=True
            )

            objects = []

            for box in results[0].boxes:

                cls = int(box.cls[0])
                name = model.names[cls]

                conf = float(box.conf[0])

                objects.append(
                    {
                        "Object": name,
                        "Confidence": round(conf, 2)
                    }
                )

            if len(objects) > 0:

                df = pd.DataFrame(objects)

                st.subheader("Detected Objects")
                st.dataframe(df)

                st.subheader("Object Count")

                count_df = (
                    df["Object"]
                    .value_counts()
                    .reset_index()
                )

                count_df.columns = [
                    "Object",
                    "Count"
                ]

                st.dataframe(count_df)

                st.download_button(
                    "📥 Download Result",
                    df.to_csv(index=False),
                    "detection_result.csv",
                    "text/csv"
                )

            else:
                st.warning("No objects detected.")

    # VIDEO TRACKING
    else:

        temp_video = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp4"
        )

        temp_video.write(file.read())

        st.video(temp_video.name)

        if st.button("🎥 Start Tracking"):

            cap = cv2.VideoCapture(
                temp_video.name
            )

            width = int(
                cap.get(
                    cv2.CAP_PROP_FRAME_WIDTH
                )
            )

            height = int(
                cap.get(
                    cv2.CAP_PROP_FRAME_HEIGHT
                )
            )

            fps = int(
                cap.get(
                    cv2.CAP_PROP_FPS
                )
            )

            output_path = "tracked_output.mp4"

            writer = cv2.VideoWriter(
                output_path,
                cv2.VideoWriter_fourcc(
                    *"mp4v"
                ),
                fps,
                (width, height)
            )

            object_data = []

            while cap.isOpened():

                success, frame = cap.read()

                if not success:
                    break

                results = model.track(
                    frame,
                    persist=True
                )

                annotated_frame = (
                    results[0].plot()
                )

                writer.write(
                    annotated_frame
                )

                boxes = results[0].boxes

                if boxes.id is not None:

                    for box, track_id in zip(
                        boxes,
                        boxes.id
                    ):

                        cls = int(
                            box.cls[0]
                        )

                        name = model.names[
                            cls
                        ]

                        conf = float(
                            box.conf[0]
                        )

                        object_data.append(
                            {
                                "Object": name,
                                "Track ID": int(
                                    track_id
                                ),
                                "Confidence": round(
                                    conf,
                                    2
                                )
                            }
                        )

            cap.release()
            writer.release()

            st.success(
                "Tracking Complete!"
            )

            st.subheader(
                "Tracked Video"
            )

            st.video(
                output_path
            )

            if len(object_data) > 0:

                df = pd.DataFrame(
                    object_data
                )

                st.subheader(
                    "Tracking Details"
                )

                st.dataframe(df)

                st.download_button(
                    "📥 Download Tracking Report",
                    df.to_csv(
                        index=False
                    ),
                    "tracking_report.csv",
                    "text/csv"
                )

st.markdown("---")

st.markdown("""
### Features

✅ Image Detection

✅ Video Object Tracking

✅ Bounding Boxes

✅ Confidence Scores

✅ Object Count

✅ Tracking IDs

✅ Download Results

✅ YOLOv8 Powered
""")