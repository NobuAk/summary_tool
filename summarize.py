from transformers import pipeline

summarizer = pipeline(
    "text-generation",
    model="tsmatz/mt5_summarize_japanese"
)

def summarize(text):

    prompt = f"次の文章を3行で要約してください:\n{text}"

    result = summarizer(
        prompt,
        max_new_tokens=80,
        do_sample=False
    )

    return result[0]["generated_text"]


if __name__ == "__main__":
    text = """
今日はとても長い文章を書いています。
これは要約テスト用です。
日本語の要約モデルがうまく動くか確認しています。
"""

    print("=== 要約結果 ===")
    print(summarize(text))
