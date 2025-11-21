import streamlit as st
from CustomerDAO import CustomerDAO

def main():
    st.set_page_config(layout="wide")
    st.write('# Bonjour tout le monde')
    name = st.text_input("Name", "")
    if st.button("Say hello"):
        st.write('Bonjour',name)

    dao = CustomerDAO('customers.db')
    data = dao.find_all()
    st.table(data)
if __name__=='__main__':
    main()
