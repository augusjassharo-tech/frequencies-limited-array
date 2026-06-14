import streamlit as st

def frequencyCount(arr):
    n = len(arr)
    temp = arr.copy()

    for i in range(n):
        temp[i] -= 1
    for i in range(n):
        temp[temp[i] % n] += n
    for i in range(n):
        temp[i] = temp[i] // n
    return temp

st.title("Frequencies in a Limited Array")
st.write("Array elements are from 1 to n. Count frequency of each number 1 to n.")

input_str = st.text_input("Enter array elements separated by space", "2 3 2 3 5")

if st.button("Calculate Frequency"):
    try:
        arr = list(map(int, input_str.split()))
        n = len(arr)

        if any(x < 1 or x > n for x in arr):
            st.error(f"All elements must be between 1 and {n}")
        else:
            result = frequencyCount(arr.copy())
            st.success("Result:")

            # Display as table
            for i in range(n):
                st.write(f"Number {i+1}: {result[i]} times")

            st.code(f"Input: {arr}\nOutput: {result}")
    except:
        st.error("Enter valid integers separated by space")

# Run with: streamlit run app.py