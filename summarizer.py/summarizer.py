import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def summarize(text):
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"以下の文章を三行以内で要約してください。\n\n{text}"
        }]
    )
    return message.content[0].text

# テスト用の文章
sample = """
人工知能(AI)は、コンピュータが人間のような知的作業を行う技術です。
機械学習や深層学習を使って、画像認識・翻訳・文章生成などを実現しています。
近年はChatGPTやClaudeのような大規模言語モデルが登場し、日常生活やビジネスに
急速に普及しています。一方で、倫理的な問題やセキュリティリスクも議論されています。
"""

result = summarize(sample)
print(result)