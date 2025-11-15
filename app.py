import streamlit as st
from serpapi import GoogleSearch
import pandas as pd
import matplotlib.pyplot as plt

def compare(med_name):
    params = {
        "engine": "google",
        "q": med_name,
        "location": "India",
        "google_domain": "google.co.in",
        "hl": "en",
        "gl": "in",
        "tbm": "shop",
        "api_key": "6633229a6dac6b0a57bddc48e0337916a2574cef6685b547409fe90fc9afea11"

    }
    search = GoogleSearch(params)
    results = search.get_dict()
    shopping_results = results.get("shopping_results", [])
    return shopping_results


cl1, cl2 = st.columns(2)
with cl1:
    st.image("images/e_pharmacy.png", width=200)

with cl2:
    st.header("E-Pharmacy Price Comparison System")

# """-----------------------------------------------"""

st.sidebar.title("Enter the name of Medicine:")
med_name = st.sidebar.text_input("Enter name here:")
number = st.sidebar.text_input("Enter number of options here:")
medicine_comp = []
med_price = []

if med_name is not None:
    if st.sidebar.button("Price Compare"):
        shopping_results = compare(med_name)
        lowest_price = float((shopping_results[0].get('price'))[1:])
        print(lowest_price)
        lowest_price_index = 0
        st.sidebar.image(shopping_results[0].get('thumbnail'))
        for i in range(int(number)):
            current_price = float((shopping_results[i].get('price'))[1:])
            medicine_comp.append(shopping_results[i].get('source'))
            med_price.append(float((shopping_results[i].get('price'))[1:]))
            #------------------------------------------------------
            st.title(f"Option{i+1}")

            cl1, cl2 = st.columns(2)
            cl1.write("Company Name:")
            cl2.write(shopping_results[i].get('source'))

            cl1.write("Title:")
            cl2.write(shopping_results[i].get('title'))

            cl1.write("Price:")
            cl2.write(shopping_results[i].get('price'))

            url = shopping_results[i].get("product_link")
            cl1.write("Buy Link:")
            cl2.write(f'<a href="{url}" target="_blank">Open Link</a>', unsafe_allow_html=True)
            """____________________________________________________________________"""
            if current_price < lowest_price:
                lowest_price = current_price
                lowest_price_index = i
        #This is best option
        st.title(f"Best Option")

        cl1, cl2 = st.columns(2)
        cl1.write("Company Name:")
        cl2.write(shopping_results[lowest_price_index].get('source'))

        cl1.write("Title:")
        cl2.write(shopping_results[lowest_price_index].get('title'))

        cl1.write("Price:")
        cl2.write(shopping_results[lowest_price_index].get('price'))

        url = shopping_results[lowest_price_index].get("product_link")
        cl1.write("Buy Link:")
        cl2.write(f'<a href="{url}" target="_blank">Open Link</a>', unsafe_allow_html=True)

        # -------------
        # graphs comparision
        df = pd.DataFrame(med_price,medicine_comp)
        st.title("Chart Comparison")
        st.bar_chart(df)

        fig,ax = plt.subplots()
        ax.pie(med_price,labels = medicine_comp, shadow = True)
        ax.axis("Equal")
        st.pyplot(fig)




