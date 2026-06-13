import streamlit as st
import streamlit.components.v1 as components

st.title("بهم میمی میدییییییی؟")

components.html("""
<!DOCTYPE html>
<html>
<body style="height:400px; position:relative;">

<button
    onclick="alert('مبارکههههههه 🎉❤️')"
    style="position:absolute; left:100px; top:150px; padding:10px 20px;">
    Yes ❤️
</button>

<button
    id="noBtn"
    style="position:absolute; left:250px; top:150px; padding:10px 20px;">
    No 😅
</button>

<script>
const noBtn = document.getElementById("noBtn");

noBtn.addEventListener("mouseover", function() {
    const x = Math.random() * 400;
    const y = Math.random() * 300;

    noBtn.style.left = x + "px";
    noBtn.style.top = y + "px";
});
</script>

</body>
</html>
""", height=450)