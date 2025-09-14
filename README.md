# img_generator
Generate imges
# AI Image Generator with Amazon Bedrock

A simple web app to generate AI images from text prompts using **Amazon Bedrock (Stable Diffusion XL)**, built with **Streamlit**, **Python**, and **AWS S3**.

---

## 🚀 Features
- Generate high-quality AI images from text prompts.
- Store generated images securely in **AWS S3**.
- Clean and simple **Streamlit UI**.
- Easy to extend with **Amazon Q** for prompt refinement.

---

## 📸 Demo Flow
1. Enter a prompt like:  
   *"A cabin in the mountains at sunset."*
2. The app sends the prompt to **Amazon Bedrock**.
3. The generated image appears instantly in the UI.
4. The image is uploaded to **S3**, and a public URL is shared.

---


# 1. Clone the repository & cd
cd image-generator

# 2. Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate    # On Mac/Linux
venv\Scripts\activate       # On Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure AWS credentials
aws configure

# 5. Create an S3 bucket
aws s3 mb s3://your-s3-bucket-name

# 6. Run the app
streamlit run app.py