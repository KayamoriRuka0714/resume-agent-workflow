import os
from openai import OpenAI
from agent.hr import HRAgent
from agent.interviewer import InterviewerAgent


def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    client = OpenAI(
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com"
    )

    resume = read_file("resume.txt")
    jd = read_file("jd.txt")

    print("[系统提示] 流程启动，正在进行 HR 简历筛选...")
    hr_agent = HRAgent(client)
    hr_report = hr_agent.evaluate(resume, jd)

    print(f"\n--- HR 初筛分数: {hr_report['score']} ---")
    print(f"识别到的技术短板: {hr_report['disadvantages']}")

    interviewer = InterviewerAgent(client)
    interviewer.init_session(resume, jd, hr_report['disadvantages'])

    question = interviewer.get_next_question()
    print(f"\n[面试官]: {question}")

    turn = 1
    max_turns = 4
    while turn <= max_turns:
        print("\n" + "=" * 40)
        user_input = input(f"[第 {turn}/{max_turns} 轮] 你的回答 (输入 'exit' 退出): ").strip()

        if not user_input:
            continue
        if user_input.lower() == 'exit':
            break

        print("[系统提示] 正在提交回答...")
        question = interviewer.get_next_question(user_input)
        print(f"\n[面试官]: {question}")
        turn += 1

    # 4. 生成最后的面试报告
    print("\n[系统提示] 正在生成面试复盘报告...")
    report = interviewer.get_final_report()
    print(f"\n=== 最终面试表现评估 ===\n{report}")


if __name__ == "__main__":
    main()
