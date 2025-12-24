import streamlit as st
import random
st.title('Memory matching game')
st.write("Please find the pairs")

if st.button("initialize list"):
    # make a list
    words = ['apple','bee','car','deer','eagle','flower']
    ## double list
    words2 = words*2

    # shuffle list
    random.shuffle(words2)


if st.button("check"):
    st.write(words2)


