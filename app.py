import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

# front part 
st.title("Note summary and Quiz generator")
st.markdown("Upload upto 3 imagges into note summary and quiz genearator")
st.divider()

with st.sidebar:
    st.header("Controls")
    
    images = st.file_uploader(
        ":yellow[upload your images here]",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )
    pil_images=[]
    for img in images:
        pil_img=Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images) > 3:
            st.error("Upload max 3 images....")
        else:
            col = st.columns(len(images))
            st.subheader("Uploaded images")
            for i, image in enumerate(images):
                with col[i]:
                    st.image(image)

    # difficulty
    select = st.selectbox(
        "Enter the difficulty",
        ("Easy", "Medium", "Hard"),
        index=None
    )

    # if select:
    #     st.markdown(f"You have selected **{select}** difficulty level of quiz.")
    # else:
    #     st.error("Please select the difficulty level")
        
    press= st.button("Generate AI",type="primary")
    
if press:
    if not images:
        st.error("Please upload at least one image to generate the quiz.")
    if not select:
        st.error("You must select a option")  
    if images and select:
         
    #   text
        with st.container():
         st.markdown("""
           <style>
           .simple-box {
            background-color: #6a0dad;
            padding: 20px;
            border-radius: 10px;
            color: white;
            border: 1px solid #333;
          }
          </style>
          """, unsafe_allow_html=True)

         st.markdown('<div class="simple-box">', unsafe_allow_html=True)

        st.header("📄 Your Notes")

        with st.spinner("Generating notes..."):
          notes = note_generator(pil_images)

        st.markdown(notes)

        st.markdown('</div>', unsafe_allow_html=True) 
    # audio container
        with st.container(border=True):
              st.header("Audio of your notes")
              with st.spinner("Generating audio..."):
                #   clearing the markdown
                  notes=notes.replace("#","").replace("*","").replace("-","").replace(">","")
                  audio_transcript=audio_transcription(notes)
                  st.audio(audio_transcript)
            #gen ai
        with st.container(border=True):
                  st.header("Quiz generated from your notes") 
                  with st.spinner("Generating quiz..."):
                    quiz=quiz_generator(pil_images,select )
                    st.markdown(quiz)     
              
        
         
    
    