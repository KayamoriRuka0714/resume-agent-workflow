# agents/hr.py
import json


class HRAgent:
    def __init__(self, client):
        self.client = client

    def evaluate(self, resume: str, jd: str) -> dict:
        system_prompt = (
            "你是一位技术 HR。请对比用户的简历和岗位描述（JD），分析匹配度。\n"
            "请严格按照以下 JSON 格式返回结果，不要包含任何多余的口水话：\n"
            "{\n"
            '  "score": 匹配度打分(填0-100的整数),\n'
            '  "advantages": ["优势1", "优势2"],\n'
            '  "disadvantages": ["缺点1", "缺点2"],\n'
            '  "suggestions": ["修改建议1", "修改建议2"]\n'
            "}"
        )

        user_content = f"岗位描述：\n{jd}\n\n用户简历：\n{resume}"

        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            response_format={"type": "json_object"}
        )

        return json.loads(response.choices[0].message.content)
