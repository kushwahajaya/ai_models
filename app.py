import base64
import streamlit as st
import joblib

model = joblib.load('mobile_price_model.pkl')

st.title('Mobile Price Prediction')
st.write('Enter the mobile features to predict the price.')

# uploaded_image = st.file_uploader('Upload a mobile photo', type=['png', 'jpg', 'jpeg'])
default_image = 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=800&q=80'
image_width = 400
image_height = 300

# if uploaded_image:
#     image_bytes = uploaded_image.read()
#     encoded_image = base64.b64encode(image_bytes).decode()
#     image_type = uploaded_image.type.split('/')[-1]
#     st.markdown(
#         f"<img src='data:image/{image_type};base64,{encoded_image}' alt='Uploaded mobile photo' width='{image_width}' height='{image_height}' style='object-fit: contain;' />",
#         unsafe_allow_html=True,
#     )
# else:
st.markdown(
    f"<img src='{default_image}' alt='Sample mobile photo' width='{image_width}' height='{image_height}' style='object-fit: contain;' />",
    unsafe_allow_html=True,
)

# Sale is not requested as an input field, but the model still requires the feature.
# We use a fixed default value internally so the UI stays clean.
sale = 0
weight = st.number_input('Weight (grams)', min_value=0.0)
resoloution = st.number_input('Screen Resolution (inches)', min_value=0.0)
ppi = st.number_input('Pixels Per Inch (ppi)', min_value=0)
cpu_core = st.number_input('CPU Cores', min_value=1)
cpu_freq = st.number_input('CPU Frequency (GHz)', min_value=0.0)
internal_mem = st.number_input('Internal Memory (GB)', min_value=0.0)
ram = st.number_input('RAM (GB)', min_value=0.0)
rear_cam = st.number_input('Rear Camera (MP)', min_value=0.0)
front_cam = st.number_input('Front Camera (MP)', min_value=0.0)
battery = st.number_input('Battery Capacity (mAh)', min_value=0)
thickness = st.number_input('Thickness (mm)', min_value=0.0)

if st.button('Predict Price'):
    features = [[
        sale,
        weight,
        resoloution,
        ppi,
        cpu_core,
        cpu_freq,
        internal_mem,
        ram,
        rear_cam,
        front_cam,
        battery,
        thickness,
    ]]
    prediction = model.predict(features)
    st.write(f'Predicted Price: {prediction[0]:.2f}')


    