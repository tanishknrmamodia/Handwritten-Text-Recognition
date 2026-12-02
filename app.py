import streamlit as st
from PIL import Image
from recognition import recognize
from correction import correct
st.set_page_config(page_title='Handwriting Recognition',page_icon='📝',layout='wide')
st.title('Handwritten Text Recognition & Correction')
st.caption('English handwriting | TrOCR + dictionary-based NLP')
upload=st.file_uploader('Upload an image of handwriting',type=['png','jpg','jpeg'])
single=st.checkbox('Image contains a single text line',value=True)
protected=st.text_input('Words to protect (names, technical terms, comma-separated)')
if upload:
    try:
        image=Image.open(upload).convert('RGB')
        st.image(image,caption='Input image',width=650)
        if st.button('Recognise handwriting',type='primary'):
            with st.spinner('Recognising text; first run downloads model weights...'):
                st.session_state['raw_text']=recognize(image,single)
                st.session_state['image_id']=upload.file_id
        if st.session_state.get('image_id')==upload.file_id:
            raw=st.text_area('Recognised text (editable)',st.session_state['raw_text'],key='raw_'+upload.file_id,height=140)
            fixed,changes=correct(raw,protected.split(',') if not protected else [w.strip() for w in protected.split(',')])
            st.subheader('Corrected text');st.text(fixed)
            st.write('Spelling changes:',len(changes))
            if changes: st.table([{'Original':a,'Correction':b} for a,b in changes])
            st.download_button('Download corrected text',fixed,'corrected.txt')
    except Exception as e:
        st.error(f'Unable to process image: {e}')
