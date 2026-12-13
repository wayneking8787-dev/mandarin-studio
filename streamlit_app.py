import re
from collections import Counter
import streamlit as st

st.set_page_config(page_title="華語智備通｜課文分析", page_icon="📚", layout="centered")
st.title("課文難度分析器")
st.caption("華語智備通｜輔助教師檢查教材，不宣稱官方程度判定")
level=st.selectbox("學習者程度", ["A1","A2","B1","B2","C1"])
text=st.text_area("貼上課文", "我明天要跟朋友一起去夜市。我們打算先吃牛肉麵，再去買禮物。", height=180)
if text.strip():
    han=re.findall(r"[\u3400-\u9fff\U00020000-\U000323af]",text)
    sentences=[s.strip() for s in re.split(r"[。！？!?；\n]+",text) if s.strip()]
    lens=[len(re.findall(r"[\u3400-\u9fff\U00020000-\U000323af]",s)) for s in sentences]
    a,b,c=st.columns(3)
    a.metric("漢字總數",len(han)); b.metric("不同漢字",len(set(han))); c.metric("平均句長",round(sum(lens)/max(1,len(lens)),1))
    limit=16 if level.startswith("A") else 25
    rows=[{"句子":s,"漢字數":n,"檢查建議":"考慮拆句" if n>limit else "人工檢查"} for s,n in zip(sentences,lens)]
    st.dataframe(rows,use_container_width=True)
    st.write("高頻漢字", "、".join(f"{k}（{v}）" for k,v in Counter(han).most_common(12)))
    prompt=f"請將以下課文改寫為 {level} 程度的繁體中文教材，保留原意，列出需預教詞彙及語法點，並提醒教師依官方詞表核查。\n{text}"
    st.code(prompt,language=None)
    st.download_button("下載改寫提示詞",prompt,"rewrite.txt")
    st.caption("句長門檻是本工具的啟發式設定，不能代表正式華語能力分級。")
    st.link_button("官方華語文能力基準資源","https://coct.naer.edu.tw/")
