import streamlit as st 


from google import genai

client = genai.Client(api_key = 'AIzaSyAhmYky1UMnx4l64gBP0p8IkdmVc6KC8GE')

st.title('JackGPT')
def answers(doc):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f'''You are an expert in summarising ,
        Summarise this content and provide me a detailed report.
        Give me a catchy title
        Content :{doc}''',
    )

    return response.text

# question= st.text_input('Enter your question: ')



# # Opening file and reading contents
# with open('example.txt','r') as f:
#     content= f.read()

# # st.write(content)

content = st.file_uploader('Upload your file',type=['txt'])




# Generating answers
if st.button('Generate '):
    if content:
        with st.spinner('Summarising your document...'):
            result = answers(content)
            st.write('Answer: ',result)
            st.snow()
    else:
        st.warning('⚠️ Please enter the question first')