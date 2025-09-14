import streamlit as st
import boto3
import base64
from io import BytesIO
from PIL import Image
import os
from dotenv import load_dotenv
import uuid

# Load environment variables
load_dotenv()

# Initialize AWS Clients
bedrock = boto3.client("bedrock-runtime", region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"))
s3 = boto3.client("s3")

BUCKET_NAME = "your-s3-bucket-name"  # Replace with your S3 bucket name

# Function to generate an image using Bedrock
def generate_image(prompt):
    """Generate an image using Amazon Bedrock Stable Diffusion model."""
    body = {
        "text_prompts": [{"text": prompt}],
        "cfg_scale": 7.5,
        "steps": 40
    }

    response = bedrock.invoke_model(
        modelId="stability.stable-diffusion-xl-v1",
        body=str(body)
    )

    # Decode the base64 image
    result = response["body"].read()
    image_data = base64.b64decode(result)
    return Image.open(BytesIO(image_data))

# Function to upload image to S3
def upload_to_s3(image, file_name):
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    s3.put_object(Bucket=BUCKET_NAME, Key=file_name, Body=buffer, ContentType="image/png")
    return f"https://{BUCKET_NAME}.s3.amazonaws.com/{file_name}"

# Streamlit UI
st.title("AI Image Generator using Amazon Bedrock")
st.write("Type a prompt, and get a generated image!")

user_prompt = st.text_input("Enter your prompt:")
if st.button("Generate"):
    if not user_prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        st.write("Generating image... ⏳")
        try:
            image = generate_image(user_prompt)

            # Show image in UI
            st.image(image, caption="Generated Image", use_column_width=True)

            # Save to S3
            file_name = f"generated/{uuid.uuid4().hex}.png"
            s3_url = upload_to_s3(image, file_name)
            st.success(f"Image saved to S3: [View Image]({s3_url})")

        except Exception as e:
            st.error(f"Error: {e}")