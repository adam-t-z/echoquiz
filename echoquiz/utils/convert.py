import html


def json_to_anki_txt(data, output_file="anki_cards.txt"):
    lines = []

    for q in data["questions"]:
        question = html.escape(q["question"])

        correct_letter = q["correct"]
        correct_answer = html.escape(q[correct_letter])

        front = f"""
<div style="
font-family: Inter, Arial;
padding: 24px;
background: linear-gradient(135deg,#111827,#1f2937);
border-radius: 18px;
color: white;
max-width: 750px;
">

<div style="
font-size: 30px;
font-weight: 800;
margin-bottom: 24px;
line-height: 1.4;
">
🧠 {question}
</div>

<div style="display:flex;flex-direction:column;gap:14px;">

<div style="
padding:16px;
background:#374151;
border-radius:12px;
font-size:20px;
">
<b>A.</b> {html.escape(q["A"])}
</div>

<div style="
padding:16px;
background:#374151;
border-radius:12px;
font-size:20px;
">
<b>B.</b> {html.escape(q["B"])}
</div>

<div style="
padding:16px;
background:#374151;
border-radius:12px;
font-size:20px;
">
<b>C.</b> {html.escape(q["C"])}
</div>

<div style="
padding:16px;
background:#374151;
border-radius:12px;
font-size:20px;
">
<b>D.</b> {html.escape(q["D"])}
</div>

</div>
</div>
"""

        back = f"""
<div style="
font-family: Inter, Arial;
padding: 24px;
background: linear-gradient(135deg,#052e16,#14532d);
border-radius: 18px;
color: white;
max-width: 750px;
">

<div style="
font-size: 28px;
font-weight: 800;
margin-bottom: 22px;
line-height: 1.4;
">
✅ Correct Answer
</div>

<div style="
padding:20px;
background:#22c55e;
color:#052e16;
border-radius:14px;
font-size:28px;
font-weight:900;
margin-bottom:20px;
">
{correct_letter}
</div>

<div style="
padding:20px;
background:white;
color:#111827;
border-radius:14px;
font-size:24px;
line-height:1.5;
">
{correct_answer}
</div>

</div>
"""

        lines.append(front.replace("\n", "") + "\t" + back.replace("\n", ""))

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
