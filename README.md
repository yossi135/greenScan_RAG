---
# plant-disease-rag
A computer vision and Retrieval-Augmented Generation (RAG) system for multi-class plant disease classification and treatment report generation.
### *Name Classes* 
  -      Apple__healthy
  -      Apple__black_rot
  -      Apple__rust
  -      Coffee__healthy
  -      Coffee__rust
  -      Corn__healthy
  -      Corn__common_rust
  -      Gauva__diseased
  -      Gauva__healthy
  -      Apple__scab
  -      Corn__gray_leaf_spot
  -      Coffee__cercospora_leaf_spot
  -      Corn_(maize)___Northern_Leaf_Blight
  -      Corn_(maize)___healthy
      
## Requirements
   - python 3.8.11 or less 
   - classification model such as model_name.keras
       - training on iamges data such as (New Plant Diseases Dataset)
   - API key from OpenAI and but this in .env file and store in variable called OPENAI_API_KEY

## Setup & Usage
   - Setup the environment variables

      ```bash
          $ cp .env.example .env
      ```
        Set your environment varibles in the `.env` file. Like `OPEN_AI_KEY` value.
   - Install the required packages
      ```bash
          $ pip install -r requirements.txt
      ```
   - Launch the App (Optional)
     ```bash
        streamlit run APP.py
     ```

## Sample Output
   - Predicted Class: Apple__rust

   - **Treatment Report (`Apple__rust`):**
       1. **Disease Description:** Fungal disease affecting leaves and fruit that thrives in wet spring weather when nearby juniper or cedar hosts are present.
       2. **Symptoms:** Infection affecting leaves and fruit under wet    spring conditions (expand with detailed leaf/fruit symptom specifics from your retrieved context).
       3. **Recommended Treatment and Control Measures:**
          - Prune and destroy heavily infected leaves and twigs, and   sanitize tools.
          - Apply recommended fungicides according to local agricultural extension guidelines, and remove nearby alternate hosts (juniper/cedar) where feasible.
          