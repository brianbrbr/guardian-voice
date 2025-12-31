import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
from elevenlabs import ElevenLabs
from PIL import Image
import io
import base64

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Guardian Voice",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS Styling
st.markdown("""
    <style>
        /* Main Theme - Digital Trust */
        .main {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        }
        
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        /* Title Styling */
        h1 {
            color: #1e3c72;
            text-align: center;
            font-size: 3rem;
            font-weight: bold;
            margin-bottom: 2rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Button Styling */
        .stButton > button {
            width: 100%;
            height: 60px;
            font-size: 1.5rem;
            font-weight: bold;
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
            color: white;
            border: none;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(255, 107, 107, 0.6);
        }
        
        /* Image Display */
        .stImage {
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }
        
        /* Result Display */
        .result-safe {
            background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%);
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            color: white;
            font-size: 1.8rem;
            font-weight: bold;
            margin: 2rem 0;
            box-shadow: 0 4px 15px rgba(86, 171, 47, 0.3);
        }
        
        .result-scam {
            background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%);
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            color: white;
            font-size: 1.8rem;
            font-weight: bold;
            margin: 2rem 0;
            animation: pulse 2s infinite;
            box-shadow: 0 4px 15px rgba(255, 65, 108, 0.4);
        }
        
        @keyframes pulse {
            0%, 100% {
                transform: scale(1);
            }
            50% {
                transform: scale(1.02);
            }
        }
        
        /* Typography for Elderly Accessibility */
        .warning-text {
            font-size: 1.5rem;
            line-height: 1.8;
            color: #2c3e50;
            font-weight: 500;
        }
        
        /* Sidebar Styling */
        .css-1d391kg {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            padding: 1rem;
        }
        
        /* Footer Badge */
        .footer-badge {
            text-align: center;
            margin-top: 3rem;
            padding: 1rem;
            background: rgba(255, 255, 255, 0.8);
            border-radius: 10px;
        }
        
        .badge-text {
            color: #4285f4;
            font-weight: bold;
            font-size: 1rem;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'api_keys_set' not in st.session_state:
    st.session_state.api_keys_set = False
if 'gemini_model' not in st.session_state:
    st.session_state.gemini_model = None
if 'elevenlabs_client' not in st.session_state:
    st.session_state.elevenlabs_client = None

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Settings")
    
    # API Keys Configuration
    st.subheader("API Configuration")
    
    # Google API Key
    google_api_key = st.text_input(
        "Google API Key",
        value=os.getenv("GOOGLE_API_KEY", ""),
        type="password",
        help="Enter your Google Gemini API key"
    )
    
    # ElevenLabs API Key
    eleven_api_key = st.text_input(
        "ElevenLabs API Key",
        value=os.getenv("ELEVEN_API_KEY", ""),
        type="password",
        help="Enter your ElevenLabs API key"
    )
    
    # Voice Selection
    st.subheader("Voice Selection")
    voice_options = {
        "Rachel (Default)": "21m00Tcm4TlvDq8ikWAM",
        "Josh (Male)": "TxGEqnHWrfWFTfGW9XjX",
        "Antoni (Male)": "ErXwobaYiN019PkySvjV",
        "Bella (Female)": "EXAVITQu4vr4xnSDxMaL",
        "Elli (Female)": "MF3mGyEYCl7XYWbV9V6O"
    }
    
    selected_voice = st.selectbox(
        "Choose Warning Voice",
        options=list(voice_options.keys()),
        index=0
    )
    voice_id = voice_options[selected_voice]
    
    # Configure APIs
    if st.button("🔑 Configure APIs"):
        if google_api_key and eleven_api_key:
            try:
                # Configure Gemini
                genai.configure(api_key=google_api_key)
                st.session_state.gemini_model = genai.GenerativeModel('gemini-1.5-flash')
                
                # Configure ElevenLabs
                st.session_state.elevenlabs_client = ElevenLabs(api_key=eleven_api_key)
                st.session_state.api_keys_set = True
                
                st.success("✅ APIs configured successfully!")
            except Exception as e:
                st.error(f"❌ Configuration error: {str(e)}")
        else:
            st.warning("⚠️ Please enter both API keys")
    
    # Status Check
    st.subheader("Status")
    if st.session_state.api_keys_set:
        st.success("✅ APIs Ready")
    else:
        st.warning("⚠️ Configure APIs first")

# Main Application
st.title("🛡️ Guardian Voice")
st.markdown("### Protect Your Loved Ones from Scams with AI-Powered Voice Warnings")

# Check if APIs are configured
if not st.session_state.api_keys_set:
    st.info("👈 Please configure your API keys in the sidebar to get started.")
    st.stop()

# File Uploader
uploaded_file = st.file_uploader(
    "Upload a screenshot of a suspicious message (SMS/Line/Web)",
    type=['png', 'jpg', 'jpeg'],
    help="Upload an image of a message you suspect might be a scam"
)

if uploaded_file is not None:
    # Read file bytes and capture MIME type
    uploaded_file.seek(0)
    img_bytes = uploaded_file.read()
    img_mime_type = uploaded_file.type
    
    # Display uploaded image
    image = Image.open(io.BytesIO(img_bytes))
    st.image(image, caption="Uploaded Image", use_container_width=True)
    
    # Analyze Button
    if st.button("🔍 Analyze Risk", use_container_width=True):
        with st.spinner("🔍 Analyzing image for potential scams..."):
            try:
                # Step 1: Gemini Analysis
                system_prompt = """You are an expert fraud detector protecting an elderly person. 
                Analyze the text and content in this image carefully. 
                
                If it's a scam or high-risk fraud, output your response starting with '⚠️ SCAM: ' 
                followed by a short, urgent verbal warning (maximum 40 words) suitable for speech synthesis. 
                The warning should be compassionate but urgent, as if a family member is warning them.
                
                If it's safe, output '✅ SAFE: This message appears to be legitimate.'"""
                
                # Prepare image for Gemini (already have img_bytes)
                
                # Analyze with Gemini
                response = st.session_state.gemini_model.generate_content([
                    system_prompt,
                    {
                        "mime_type": img_mime_type,
                        "data": img_bytes
                    }
                ])
                
                analysis_result = response.text.strip()
                
                # Check if scam detected
                if "⚠️ SCAM:" in analysis_result or "SCAM" in analysis_result.upper():
                    # Extract warning text
                    if "⚠️ SCAM:" in analysis_result:
                        warning_text = analysis_result.split("⚠️ SCAM:")[-1].strip()
                    else:
                        warning_text = analysis_result.split("SCAM")[-1].strip()
                    
                    # Clean up warning text
                    warning_text = warning_text.replace("⚠️", "").strip()
                    
                    # Display scam alert
                    st.markdown(f"""
                        <div class="result-scam">
                            ⚠️ SCAM DETECTED ⚠️
                        </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f'<div class="warning-text">{warning_text}</div>', unsafe_allow_html=True)
                    
                    # Step 2: Generate voice warning with ElevenLabs
                    with st.spinner("🔊 Generating urgent voice warning..."):
                        try:
                            # Use new ElevenLabs API
                            response = st.session_state.elevenlabs_client.text_to_speech.convert(
                                voice_id=voice_id,
                                output_format="mp3_44100_128",
                                text=warning_text,
                                model_id="eleven_multilingual_v2"
                            )
                            
                            # Get audio bytes from response
                            audio_bytes = b''.join(response)
                            
                            # Create BytesIO object for Streamlit
                            audio_io = io.BytesIO(audio_bytes)
                            
                            # Play audio
                            st.audio(audio_io, format='audio/mp3', autoplay=True)
                            st.success("🔊 Voice warning generated! Please listen carefully.")
                            
                        except Exception as e:
                            st.error(f"❌ Error generating voice: {str(e)}")
                            st.info("⚠️ Please check your ElevenLabs API key and quota.")
                
                elif "✅ SAFE" in analysis_result or "SAFE" in analysis_result.upper():
                    # Display safe result
                    st.markdown("""
                        <div class="result-safe">
                            ✅ SAFE - No Scam Detected
                        </div>
                    """, unsafe_allow_html=True)
                    st.success("This message appears to be legitimate. Stay vigilant!")
                
                else:
                    # Ambiguous result
                    st.warning("⚠️ Unable to determine with certainty. Please review carefully.")
                    st.info(analysis_result)
                
            except Exception as e:
                st.error(f"❌ Error during analysis: {str(e)}")
                st.info("Please check your Google API key and ensure the image is valid.")

# Footer Badge
st.markdown("""
    <div class="footer-badge">
        <p class="badge-text">🛡️ Verified by Google Cloud | Powered by Gemini 1.5 Flash & ElevenLabs</p>
    </div>
""", unsafe_allow_html=True)

