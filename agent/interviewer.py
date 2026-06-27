class InterviewerAgent:
    def __init__(self, client):
        self.client = client
        self.messages = []

    def init_session(self, resume: str, jd: str, hr_disadvantages: list):
        gaps = "、".join(hr_disadvantages)

        system_prompt = (
            f"你是一位技术面试官。请根据候选人的简历和岗位描述对其进行技术面试。\n"
            f"HR 部门反馈该候选人的主要技术短板是：[{gaps}]。\n"
            "规则：\n"
            "1. 每次只提一个具体的 Python、数据库或 API 相关的问题，重点考察他的短板或核心技能。\n"
            "2. 针对候选人的回答，进行针对性的追问，测试他的技术深度。\n"
            "3. 面试控制在 4 轮以内。结束时请给出一份总结。"
        )

        self.messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"这是我的简历：\n{resume}\n\n这是岗位JD：\n{jd}\n我们开始面试吧。"}
        ]

    def get_next_question(self, user_answer: str = None) -> str:
        if user_answer:
            self.messages.append({"role": "user", "content": user_answer})

        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=self.messages
        )

        reply = response.choices[0].message.content
        # 把面试官自己的话也存进聊天记录
        self.messages.append({"role": "assistant", "content": reply})
        return reply

    def get_final_report(self) -> str:
        self.messages.append({"role": "user", "content": "面试结束了，请对我的表现做个简短的总结和打分。"})
        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=self.messages
        )
        return response.choices[0].message.content
