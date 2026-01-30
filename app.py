import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="Flavor-Logic v1.4.1", layout="wide")

# 2. HTML/CSS/JS 코드 (돼지고기 데이터 수정)
html_code = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flavor-Logic: 데이터 교정 버전</title>
    <style>
        :root { --main-color: #00ff41; --bg-color: #0a0a0a; }
        body { background-color: var(--bg-color); color: var(--main-color); font-family: 'Malgun Gothic', sans-serif; line-height: 1.6; display: flex; justify-content: center; padding: 20px; margin: 0; }
        .wrapper { width: 100%; max-width: 1100px; border: 1px solid #333; padding: 25px; border-radius: 8px; background: #0a0a0a; }
        h1 { text-align: center; letter-spacing: 3px; text-shadow: 0 0 10px var(--main-color); margin-bottom: 5px; }
        .subtitle { text-align: center; color: #888; font-size: 0.85rem; margin-bottom: 25px; }
        
        .control-panel { background: #111; padding: 20px; border: 1px solid #333; border-radius: 5px; margin-bottom: 25px; }
        .category-title { color: #fff; font-weight: bold; margin: 15px 0 10px 0; border-bottom: 1px solid #222; padding-bottom: 5px; font-size: 0.9rem; }
        .selection-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 12px; }
        
        .checkbox-item { display: flex; align-items: center; gap: 8px; font-size: 0.85rem; cursor: pointer; color: #ccc; }
        .checkbox-item input { accent-color: var(--main-color); width: 16px; height: 16px; }
        
        button { background: #000; color: var(--main-color); border: 1px solid var(--main-color); padding: 18px; font-size: 1.1rem; cursor: pointer; width: 100%; font-weight: bold; margin-top: 25px; }
        button:hover { background: var(--main-color); color: #000; box-shadow: 0 0 20px rgba(0,255,65,0.4); }
        
        .display-grid { display: grid; grid-template-columns: 350px 1fr; gap: 20px; margin-top: 10px; }
        .log-screen { background: #000; border: 1px solid #222; height: 500px; padding: 15px; overflow-y: auto; font-size: 0.8rem; color: #666; font-family: 'Courier New'; }
        
        .result-box { display: none; }
        .result-card { background: #161616; border: 1px solid #333; padding: 15px; margin-bottom: 15px; border-radius: 4px; border-left: 5px solid #ff3333; }
        .target-name { font-size: 1rem; color: #ff3333; font-weight: bold; margin-bottom: 10px; }
        
        .sub-list { display: grid; grid-template-columns: 1fr; gap: 8px; }
        .sub-item { background: #000; padding: 10px 15px; border-radius: 3px; display: flex; justify-content: space-between; align-items: center; border: 1px solid #222; }
        .sub-text { color: #fff; font-size: 0.9rem; }
        .sub-en { color: #666; font-size: 0.75rem; margin-left: 5px; }
        .similarity-tag { font-size: 0.7rem; color: var(--main-color); background: rgba(0,255,65,0.1); padding: 2px 6px; border-radius: 10px; }
    </style>
</head>
<body>

<div class="wrapper">
    <h1>FLAVOR-LOGIC v1.4.1</h1>
    <p class="subtitle">Data Corrected: 돼지고기 대체재 교정 완료 (흰쌀 → 흰살생선)</p>

    <div class="control-panel">
        <p style="margin:0; color: #00ff41; font-weight: bold;">🚫 보유 알레르기/기피 재료:</p>
        
        <div class="category-title">■ 동물성 단백질</div>
        <div class="selection-grid">
            <label class="checkbox-item"><input type="checkbox" value="egg"> 알류 (Eggs)</label>
            <label class="checkbox-item"><input type="checkbox" value="beef"> 쇠고기 (Beef)</label>
            <label class="checkbox-item"><input type="checkbox" value="pork"> 돼지고기 (Pork)</label>
            <label class="checkbox-item"><input type="checkbox" value="chicken"> 닭고기 (Chicken)</label>
            <label class="checkbox-item"><input type="checkbox" value="fish"> 생선 (Fish)</label>
            <label class="checkbox-item"><input type="checkbox" value="mackerel"> 고등어 (Mackerel)</label>
            <label class="checkbox-item"><input type="checkbox" value="crab"> 게 (Crab)</label>
            <label class="checkbox-item"><input type="checkbox" value="squid"> 오징어 (Squid)</label>
            <label class="checkbox-item"><input type="checkbox" value="shellfish"> 조개류 (Shellfish)</label>
        </div>

        <div class="category-title">■ 유제품 및 곡류</div>
        <div class="selection-grid">
            <label class="checkbox-item"><input type="checkbox" value="milk"> 우유 (Milk)</label>
            <label class="checkbox-item"><input type="checkbox" value="soy"> 대두 (Soybean)</label>
            <label class="checkbox-item"><input type="checkbox" value="wheat"> 밀 (Wheat)</label>
            <label class="checkbox-item"><input type="checkbox" value="buckwheat"> 메밀 (Buckwheat)</label>
        </div>

        <div class="category-title">■ 견과류 및 기타</div>
        <div class="selection-grid">
            <label class="checkbox-item"><input type="checkbox" value="nuts"> 견과류 (Nuts)</label>
            <label class="checkbox-item"><input type="checkbox" value="peanut"> 땅콩 (Peanut)</label>
            <label class="checkbox-item"><input type="checkbox" value="walnut"> 호두 (Walnut)</label>
            <label class="checkbox-item"><input type="checkbox" value="pine_nut"> 잣 (Pine Nut)</label>
            <label class="checkbox-item"><input type="checkbox" value="peach"> 복숭아 (Peach)</label>
            <label class="checkbox-item"><input type="checkbox" value="sulfite"> 아황산류 (Sulfites)</label>
        </div>

        <button onclick="runEngine()">분석 및 안전 대체재 탐색 START</button>
    </div>

    <div class="display-grid">
        <div class="log-screen" id="logScreen">> SYSTEM UPDATED.</div>
        <div id="resultBox" class="result-box">
            <div id="resultList"></div>
        </div>
    </div>
</div>

<script>
    const RecommendationData = {
        "egg": [{ko: "육고기", en: "Meat"}, {ko: "콩류", en: "Beans"}, {ko: "생선", en: "Fish"}, {ko: "사과 퓌레", en: "Apple Puree"}],
        "milk": [{ko: "두유", en: "Soy Milk"}, {ko: "아몬드 우유", en: "Almond Milk"}, {ko: "귀리 우유", en: "Oat Milk"}],
        "buckwheat": [{ko: "쌀", en: "Rice"}, {ko: "옥수수", en: "Corn"}, {ko: "감자", en: "Potato"}],
        "peanut": [{ko: "병아리콩", en: "Chickpeas"}, {ko: "완두콩", en: "Peas"}],
        "wheat": [{ko: "감자", en: "Potato"}, {ko: "쌀", en: "Rice"}, {ko: "옥수수", en: "Corn"}],
        "pine_nut": [{ko: "올리브 오일", en: "Olive Oil"}, {ko: "아보카도", en: "Avocado"}],
        "walnut": [{ko: "올리브", en: "Olive"}, {ko: "아보카도", en: "Avocado"}],
        "nuts": [{ko: "달걀", en: "Egg"}, {ko: "콩류", en: "Beans"}, {ko: "올리브", en: "Olive"}],
        "crab": [{ko: "육고기", en: "Meat"}, {ko: "닭고기", en: "Chicken"}],
        "squid": [{ko: "생선", en: "Fish"}, {ko: "육고기", en: "Meat"}],
        "mackerel": [{ko: "유제품", en: "Dairy"}, {ko: "육고기", en: "Meat"}],
        "fish": [{ko: "유제품", en: "Dairy"}, {ko: "육고기", en: "Meat"}, {ko: "가금류", en: "Poultry"}],
        "shellfish": [{ko: "생선", en: "Fish"}, {ko: "육고기", en: "Meat"}],
        "peach": [{ko: "사과", en: "Apple"}, {ko: "배", en: "Pear"}],
        "chicken": [{ko: "쇠고기", en: "Beef"}, {ko: "생선", en: "Fish"}],
        "pork": [{ko: "쇠고기", en: "Beef"}, {ko: "흰살생선", en: "White Fish"}], // 수정 완료!
        "beef": [{ko: "닭고기", en: "Chicken"}, {ko: "생선", en: "Fish"}],
        "soy": [{ko: "퀴노아", en: "Quinoa"}, {ko: "렌틸콩", en: "Lentils"}],
        "sulfite": [{ko: "신선 식품", en: "Fresh Whole Foods"}]
    };

    const TagMap = { "쇠고기": "beef", "닭고기": "chicken", "생선": "fish", "흰살생선": "fish", "달걀": "egg", "유제품": "milk" };

    function log(msg) {
        const screen = document.getElementById('logScreen');
        screen.innerHTML += `<div>> ${msg}</div>`;
        screen.scrollTop = screen.scrollHeight;
    }

    async function runEngine() {
        const selected = Array.from(document.querySelectorAll('input[type="checkbox"]:checked')).map(cb => cb.value);
        const resultList = document.getElementById('resultList');
        const resultBox = document.getElementById('resultBox');
        
        if (selected.length === 0) return alert("항목을 선택해주세요!");

        document.getElementById('logScreen').innerHTML = "";
        resultList.innerHTML = "";
        resultBox.style.display = "block";
        
        selected.forEach(targetKey => {
            const candidates = RecommendationData[targetKey] || [];
            const safeCandidates = candidates.filter(item => !selected.includes(TagMap[item.ko]));

            const card = document.createElement('div');
            card.className = 'result-card';
            const label = document.querySelector(`input[value="${targetKey}"]`).parentElement.innerText;
            
            let html = `<div class="target-name">🚫 ${label} 대체</div>`;
            if (safeCandidates.length > 0) {
                html += `<div class="sub-list">`;
                safeCandidates.forEach(item => {
                    html += `<div class="sub-item"><span class="sub-text">${item.ko}<span class="sub-en">(${item.en})</span></span><span class="similarity-tag">SAFE</span></div>`;
                });
                html += `</div>`;
            } else {
                html += `<div style="color:#666; font-size:0.8rem;">! 안전한 대체재 없음</div>`;
            }
            card.innerHTML = html;
            resultList.appendChild(card);
            log(`Processed ${targetKey}... OK.`);
        });
    }
</script>
</body>
</html>
"""

# 3. Streamlit 실행
st.components.v1.html(html_code, height=1100, scrolling=True)