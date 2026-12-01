import requests
import streamlit as st

st.set_page_config(page_title="English Dictionary", page_icon="📖")
st.title("📖 English Dictionary App")
st.caption("Tra cứu định nghĩa, phiên âm qua Free Dictionary API")

word_input = st.text_input("Nhập từ tiếng Anh cần tra:", placeholder="Ví dụ: apple, orange,...").strip()

if word_input:
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word_input}"

    with st.spinner("Đang tra cứu nha..."):
        try:
            response = requests.get(url, timeout=5)
        except requests.RequestException as e:
            st.error(f"Lỗi kết nối mạng: {e}")
            st.stop()

    if response.status_code != 200:
        st.warning(f"Không tìm thấy từ {word_input} trong từ điển!")
        st.stop()

    data = response.json()
    entry = data[0]

    word = entry.get("word", word_input)
    phonetic = entry.get("phonetic", "N/A")

    st.divider()
    st.header(f"{word}  `{phonetic}`")

    for meaning in entry.get("meanings", []):
        part_of_speech = meaning.get("partOfSpeech", "unknown").upper()
        st.subheader(f"🔹 {part_of_speech}")

        for i, item in enumerate(meaning.get("definitions", []), start=1):
            definition = item.get("definition", "")
            example = item.get("example")

            st.markdown(f"**{i}.** {definition}")
            if example:
                st.markdown(f"> *Ví dụ: \"{example}\"*")