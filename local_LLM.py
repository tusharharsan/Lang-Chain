import streamlit as st
import cv2
import tempfile
import os
import ollama
import time  # For simulating progress

# Streamlit UI
st.title("🎥 Key Moment Extractor using Gemma 3B")

# Upload video file
video_file = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])

# Function to extract all frames from video
def extract_all_frames(video_path):
    cap = cv2.VideoCapture(video_path)
    frame_rate = cap.get(cv2.CAP_PROP_FPS)  # Get video frame rate
    frames = []
    timestamps = []
    
    frame_count = 0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))  # Get total frames
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frames.append(frame)
        timestamps.append(frame_count / frame_rate)  # Convert frame index to seconds
        
        frame_count += 1

    cap.release()
    return frames, timestamps, total_frames

# Function to analyze a frame using Gemma 3B
def analyze_frame(frame):
    temp_img_path = "temp_frame.jpg"
    cv2.imwrite(temp_img_path, frame)  # Save frame temporarily
    
    # Send frame description request to Gemma
    response = ollama.chat(model="gemma3:1b", messages=[
        {"role": "user", "content": "Describe the key moment in this video frame in one sentence."}
    ])
    
    os.remove(temp_img_path)  # Cleanup
    return response["message"]["content"]

# Process video if uploaded
if video_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp_file:
        temp_file.write(video_file.read())
        temp_video_path = temp_file.name

    st.video(temp_video_path)

    if st.button("Extract Key Moments"):
        frames, timestamps, total_frames = extract_all_frames(temp_video_path)
        key_moments = []
        
        progress_bar = st.progress(0)  # Initialize progress bar
        status_text = st.empty()  # Placeholder for status updates
        
        st.write("🔍 **Analyzing frames...**")

        for i, frame in enumerate(frames):
            status_text.text(f"Processing frame {i+1} / {total_frames}...")
            moment = analyze_frame(frame)
            key_moments.append((timestamps[i], moment))

            # Update progress bar
            progress_bar.progress((i + 1) / total_frames)

            time.sleep(0.1)  # Small delay to visualize progress

        # Display key moments
        st.write("✅ **Key Moments Identified:**")
        for timestamp, description in key_moments:
            st.markdown(f"⏳ **{timestamp:.2f} sec:** {description}")

        os.remove(temp_video_path)  # Cleanup after processing
        status_text.text("Processing completed ✅")
        progress_bar.empty()  # Remove progress bar after completion
