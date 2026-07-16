import streamlit as st
import requests
import random

st.title("AI Builder")

st.sidebar.header("Settings")

art_style = st.sidebar.selectbox("Choose Art Style",["Photorealistic","Anime","Vintage Victorian","Sketch","3D Render"])

width=st.sidebar.slider("Image Width",256,1024,768)
height=st.sidebar.slider("Image Height",256,1024,768)
magic_enhance=st.sidebar.checkbox("✨ Enable Magic Enhance")

user_prompt=st.text_input("Describe the image you want to generate")

surprise_prompts=[
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A dragon drinking coffee",
    "A floating castle above the clouds",
    "A robot playing cricket with dinosaurs"
]

if st.button("Generate Image"):
    if user_prompt:
        with st.spinner("Generating Image..."):
            prompt=f"{user_prompt}, make the art style: {art_style}"
            if magic_enhance:
                prompt+=", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

            url=f"https://image.pollinations.ai/prompt/{prompt}?width={width}&height={height}"
            st.write(url)
            response=requests.get(url)

            if response.status_code==200:
                image=response.content
                st.success("Image Generated")
                st.image(image,caption=user_prompt)
                st.download_button(
                    label="Download Image",
                    data=image,
                    file_name=f"{art_style}_image.png",
                    mime="image/png"
                )
            else:
                st.error("Something went wrong. Please try again.")
    else:
        st.warning("Please enter an image description.")

if st.button("🎲 Surprise Me!"):
    with st.spinner("Generating Surprise Image..."):
        prompt=random.choice(surprise_prompts)
        prompt=f"{prompt}, make the art style: {art_style}"

        if magic_enhance:
            prompt+=", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

        url=f"https://image.pollinations.ai/prompt/{prompt}?width={width}&height={height}"
        response=requests.get(url)

        if response.status_code==200:
            image=response.content
            st.success("Surprise Image Generated!")
            st.image(image,caption=prompt)
            st.download_button(
                label="Download Image",
                data=image,
                file_name=f"{art_style}_surprise.png",
                mime="image/png"
            )
        else:
            st.error("Something went wrong. Please try again.")