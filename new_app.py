import streamlit as st
from newapi_calling import issue_r,Solution
from PIL import Image
st.title("Code Debugger")
st.markdown("Upload the image of your code error")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader("Uploaded images",
                             type = ['jpg','jpeg','png'],
                              accept_multiple_files = True)
    
    images = [Image.open(x)for x in images]

    if images :
        if len(images) > 5:
            st.error("Can't upload more than 5")
        else:
            col = st.columns(len(images))
            for i, per_image in enumerate(images):
              with col[i]:
                 st.image(per_image)
    
    options = st.selectbox("select your option",
                 ("Hints","solution with code"),index=None)
    
    press = st.button("Click",type = "primary")

if press:
    if not images:
        st.error("Please upload atlist one")
    if not options:
        st.error("Please Select an option")   
    if images and options:


        with st.container(border = True):
           st.subheader("The Issue:")
           with st.spinner("searching"):
               issue = issue_r(images)

        st.markdown(issue)


        with st.container(border = True):
           st.subheader("The Solution:")
           with st.spinner("creating"):
               soli = Solution(images,options)

        st.markdown(soli)
