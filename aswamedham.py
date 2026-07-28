import streamlit as st

# പേജ് സെറ്റപ്പ്
st.set_page_config(page_title="അശ്വമേധം ഗെയിം", page_icon="🎮", layout="centered")

# ആപ്പിന്റെ തലക്കെട്ട്
st.title("🌟 അശ്വമേധം - ചോദ്യോത്തരേതര കളി 🌟")
st.write("നിങ്ങൾ മനസ്സിൽ വിചാരിച്ച കാര്യം ചോദ്യങ്ങളിലൂടെ ഞാൻ കണ്ടുപിടിക്കാം!")

# ഗെയിം സ്റ്റേറ്റ് സെറ്റപ്പ് ചെയ്യുക
if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.person = ""

# ഗെയിം ലോജിക്
if st.session_state.step == 1:
    st.subheader("ചോദ്യം 1:")
    st.write("ഇതൊരു **വ്യക്തിയുടെ പേരാണോ** നിങ്ങൾ മനസ്സിൽ വിചാരിച്ചിരിക്കുന്നത്?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("അതെ (Yes)", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("അല്ല (No)", use_container_width=True):
            st.warning("ഈ ഗെയിം വ്യക്തികളെ കണ്ടെത്താൻ മാത്രമുള്ളതാണ്!")

elif st.session_state.step == 2:
    st.subheader("ചോദ്യം 2:")
    st.write("ഈ വ്യക്തി **ജീവിച്ചിരിപ്പുണ്ടോ?**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("അതെ", use_container_width=True):
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("അല്ല", use_container_width=True):
            st.session_state.step = 3  # ഉദാഹരണത്തിന് മാത്രം
            st.rerun()

elif st.session_state.step == 3:
    st.subheader("ചോദ്യം 3:")
    st.write("ഈ വ്യക്തി **കായിക രംഗത്ത് (Sports)** നിന്നുള്ള ഒരാളാണോ?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("അതെ", use_container_width=True):
            st.session_state.step = 4
            st.rerun()
    with col2:
        if st.button("അല്ല", use_container_width=True):
            st.warning("മറ്റ് മേഖലകളിലെ വ്യക്തികളെ കണ്ടെത്താനുള്ള കോഡ് പിന്നീട് ചേർക്കാം.")

elif st.session_state.step == 4:
    st.subheader("ചോദ്യം 4:")
    st.write("ഇദ്ദേഹം **ടെന്നീസ് (Tennis)** രംഗത്തു നിന്നുള്ള ഒരാളാണോ?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("അതെ", use_container_width=True):
            st.session_state.step = 5  # വിജയത്തിലേക്ക്
            st.rerun()
    with col2:
        if st.button("അല്ല", use_container_width=True):
            st.warning("മറ്റ് സ്പോർട്സ് താരങ്ങൾ...")

elif st.session_state.step == 5:
    st.success("🎉 വിജയം! നിങ്ങൾ മനസ്സിൽ വിചാരിച്ചത് ടെന്നീസ് ഇതിഹാസം **റോജർ ഫെഡറർ (Roger Federer)** ആണോ?")
    
    # ഫോട്ടോ കാണിക്കാനുള്ള കോഡ്
    st.image("https://upload.wikimedia.org/wikipedia/commons/4/4b/Roger_Federer_%282009_Wimbledon%29.jpg", 
             caption="റോജർ ഫെഡറർ (Roger Federer)", use_column_width=True)
    
    if st.button("വീണ്ടും കളിക്കാം (Restart)", use_container_width=True):
        st.session_state.step = 1
        st.rerun()