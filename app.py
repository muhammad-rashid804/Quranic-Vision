import gradio as gr
from backend.engine import recognize, fetch_quran_database

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Noto+Naskh+Arabic:wght@400;500;600;700&display=swap');
.gradio-container {max-width:1180px!important;background:#f5f7f8!important}
#hero {background:linear-gradient(125deg,#092d25,#145b45);color:white;border-radius:22px;padding:30px 34px;margin-bottom:18px}
#hero h1 {font-family:Georgia,serif;font-size:34px;margin:0 0 8px}
#hero p {opacity:.88;margin:0;font-size:15px}
.panel {background:white;border:1px solid #e3eae6;border-radius:16px;padding:18px}
.result-rtl {direction:rtl;text-align:right;font-family:'Noto Naskh Arabic','Amiri',serif;line-height:2;color:#20352e}
.ayah {font-size:29px;text-align:center;background:#f5faf7;border:1px solid #dcebe2;border-radius:13px;padding:22px;margin:10px 0}
.translation {font-size:21px;background:#f4f8ff;border-right:4px solid #4776a8;padding:15px;border-radius:10px}
.tafsir {font-size:17px;background:#fbfaf6;border-right:4px solid #b49a55;padding:15px;border-radius:10px;max-height:360px;overflow:auto;white-space:pre-wrap}
.meta {color:#557267;font-size:14px}
footer {display:none!important}
"""

def render_result(image, threshold):
    if image is None:
        return None, "<div class='result-rtl'>براہِ کرم پہلے آیت کی تصویر اپ لوڈ کریں۔</div>", ""
    try:
        r = recognize(image, threshold)
    except Exception as e:
        return None, f"<div class='result-rtl'>پروسیسنگ میں مسئلہ پیش آیا: {str(e)}</div>", ""
    if r["error"]:
        return r["processed"], f"<div class='result-rtl'>{r['error']}</div>", r["ocr"]
    if not r["match"]:
        return r["processed"], (f"<div class='result-rtl'><h2>آیت کی شناخت نہیں ہو سکی</h2>"
          f"<p>مماثلت کا اسکور: {r['score']:.1f}% (مطلوبہ حد: {threshold:.0f}%)</p>"
          f"<p>OCR متن: {r['ocr']}</p><p>بہتر روشنی، سیدھی تصویر اور واضح فونٹ کے ساتھ دوبارہ کوشش کریں۔</p></div>"), r["ocr"]
    m = r["match"]
    # API text is escaped before being embedded in HTML.
    esc = lambda x: __import__('html').escape(str(x or ''))
    body = f"""<div class='result-rtl'>
      <h2>آیت کی شناخت مکمل</h2><div class='meta'>سورۃ {esc(m['surah_name'])} · {esc(m['surah_english'])} · آیت {m['ayah_num']} · اعتماد {r['score']:.1f}%</div>
      <div class='ayah'>{esc(m['original_text'])}</div>
      <h3>اردو ترجمہ — فتح محمد جالندھری</h3><div class='translation'>{esc(r['translation'] or 'ترجمہ دستیاب نہیں۔')}</div>
      <h3>اردو تفسیر ابن کثیر</h3><div class='tafsir'>{esc(r['tafsir'] or 'تفسیر دستیاب نہیں۔')}</div>
      <p class='meta'>نوٹ: OCR اور مماثلت خودکار ہیں۔ قرآن کے متن/حوالے کو اصل مصحف سے ضرور ملا لیں۔</p>
      </div>"""
    return r["processed"], body, r["ocr"]

with gr.Blocks(css=CSS, theme=gr.themes.Soft(primary_hue="emerald", secondary_hue="amber"), title="Quranic Vision | آیت شناسی") as demo:
    gr.HTML("<div id='hero'><h1>Quranic Vision</h1><p>قرآنی آیت کی تصویر سے شناخت، اردو ترجمہ اور تفسیر</p><p style='margin-top:12px'>An academic AI-powered Quran Ayah Recognition project</p></div>")
    with gr.Row():
        with gr.Column(scale=5):
            gr.Markdown("### 01 · تصویر اپ لوڈ کریں")
            image = gr.Image(type="numpy", label="آیت کی واضح تصویر", sources=["upload"], height=320)
            threshold = gr.Slider(60, 95, value=70, step=1, label="Minimum matching threshold (%)")
            run = gr.Button("آیت شناخت کریں  ←", variant="primary", size="lg")
            gr.Markdown("**بہتر نتائج کے لیے:** تصویر سیدھی، روشن اور واضح ہو؛ ایک وقت میں ایک آیت یا مختصر عبارت اپ لوڈ کریں۔")
        with gr.Column(scale=6):
            gr.Markdown("### 02 · تصویر کی تیاری")
            processed = gr.Image(label="Preprocessed image", height=220, interactive=False)
            ocr = gr.Textbox(label="OCR سے حاصل شدہ متن", lines=3, rtl=True, interactive=False)
    gr.Markdown("### 03 · شناخت اور علمی مواد")
    output = gr.HTML("<div class='panel result-rtl'>آپ کی شناخت کا نتیجہ یہاں ظاہر ہوگا۔</div>")
    run.click(render_result, [image, threshold], [processed, output, ocr])
    gr.Markdown("---\n**Quranic Vision · Semester Project**  |  OCR: EasyOCR + Tesseract · Matching: RapidFuzz · UI/API: Gradio")

if __name__ == "__main__":
    demo.queue(max_size=8).launch(server_name="0.0.0.0", server_port=7860)
